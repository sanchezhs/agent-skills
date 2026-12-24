#!/usr/bin/env python3
"""Check a coverage matrix against the requirements of a phase prompt.

Reports requirements without a row, rows that cite no test, and cited tests or
files that do not exist. Read-only; Python standard library only.

    check_coverage.py --prompt prompts/phase-2.md coverage-2.md
    check_coverage.py --expect 1-40 coverage-2.md coverage-2-annex.md

It proves that a cited test exists, not that it verifies the requirement.
Exit code: 0 no problems, 1 problems found, 2 the check could not run.
"""
import argparse
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

CODE_EXT = "gd|py|js|jsx|ts|tsx|mjs|cjs|go|rs|java|kt|cs|rb|php|swift|c|cc|cpp|h|hpp|lua|ex|exs|scala|dart|sh"
FILE_RE = re.compile(rf"[\w./@-]*\w\.(?:{CODE_EXT})\b")
TEST_RE = r"\b(?:test_\w+|Test[A-Z]\w*|test[A-Z]\w*|\w+_test)\b"
TEST_DEF = re.compile(r"^\s*(?:async\s+)?(?:def|func|function|fn)\s+test_\w+\s*\(", re.M)
ID_HEADER = re.compile(r"^(n|nº|n°|no|num|number|número|#|id|req\w*|enunciado)\b|^#$", re.I)
RESULT_HEADER = re.compile(r"^(result|resultado|status|estado)", re.I)
REQ_WORD = re.compile(r"requirement|requisito", re.I)
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".godot", "target", "dist", "build"}


def plain(cell):
    return re.sub(r"[*`]", "", cell).strip()


def split_row(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def parse_ids(cell):
    """'7', '7 Name', '7. Text', '1-3 and 8' -> list of numbers."""
    text = plain(cell)
    if re.fullmatch(r"\d+(?:\s*(?:[-–—,;]|and|to|y|a)\s*\d+)*", text):
        ids = []
        for first, last in re.findall(r"(\d+)(?:\s*(?:[-–—]|to\b|a\b)\s*(\d+))?", text):
            ids += range(int(first), int(last or first) + 1)
        return ids
    m = re.match(r"(\d+)(?=[.)\s·:-])", text)
    return [int(m[1])] if m else []


def collect(lines, level=0):
    """Increasing numbered items until the section ends (level 0: untitled)."""
    ids = []
    for line in lines:
        head = re.match(r"(#+)\s", line)
        if (level and head and len(head[1]) <= level) or (not level and ids and re.match(r"={4,}\s*$", line)):
            break
        m = re.match(r"\s{0,3}(\d+)[.)]\s+\S", line)
        if m and int(m[1]) > (ids[-1] if ids else 0):
            ids.append(int(m[1]))
    return ids


def requirements(text):
    """Find the requirements list: (ids, missing numbers, note or None).

    Tries a Markdown heading, then a plain numbered title in capitals, then the
    longest consecutive list in the document.
    """
    lines, note = text.splitlines(), None
    heads = [(i, len(re.match(r"#+", x)[0])) for i, x in enumerate(lines) if re.match(r"#+\s", x) and REQ_WORD.search(x)]
    best = max((collect(lines[i + 1:], level) for i, level in heads), key=len, default=[])
    if not best:
        titles = [i for i, x in enumerate(lines) if re.match(r"\d+\.?\s", x) and REQ_WORD.search(x) and x == x.upper()]
        best = max((collect(lines[i + 1:]) for i in titles), key=len, default=[])
    if not best:
        run = []
        for line in lines + ["1. end"]:
            m = re.match(r"\s{0,3}(\d+)[.)]\s+\S", line)
            if m and int(m[1]) == len(run) + 1:
                run.append(int(m[1]))
            elif m and int(m[1]) == 1:
                best, run = max(best, run, key=len), [1]
        note = f"no requirements heading in the prompt; used its longest numbered list (1-{len(best)}). Check that it is the right one"
        if len(best) < 5:
            best = []
    gaps = sorted(set(range(1, best[-1] + 1)) - set(best)) if best else []
    return best, gaps, note


def project_files(root):
    try:
        out = subprocess.run(["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z"],
                             capture_output=True, check=True).stdout.decode()
        files = [root / f for f in out.split("\0") if f]
    except (OSError, subprocess.CalledProcessError):
        files = [Path(d) / f for d, subs, names in os.walk(root)
                 if not subs.__setitem__(slice(None), [s for s in subs if s not in SKIP_DIRS]) for f in names]
    return [f.resolve() for f in files if FILE_RE.fullmatch(f.name) and f.is_file()]


class Code:
    def __init__(self, root):
        self.root, self.files, self.cache = root.resolve(), project_files(root), {}
        # Some projects name test files differently (check_*.py), so their content counts too.
        self.tests = [f for f in self.files if re.search("test|spec", str(f.relative_to(self.root)), re.I)
                      or TEST_DEF.search(self.read(f))]

    def read(self, path):
        if path not in self.cache:
            self.cache[path] = path.read_text(encoding="utf-8", errors="replace")
        return self.cache[path]

    def find_file(self, cited, doc):
        for base in (doc.parent, self.root):
            p = (base / cited).resolve()
            if p.is_file():
                return [p]
        tail = "/" + cited.lstrip("./")
        return [f for f in self.files if str(f).endswith(tail)]

    def defines(self, path, name):
        n = re.escape(name)
        return re.search(rf"^(?!\s*(?:#|//))[^\n]*(?:\b(?:func|def|function|fn|fun|void|class|sub)\s+(?:\([^)]*\)\s*)?{n}\b"
                         rf"|[\"']{n}[\"']|\b{n}\s*(?:\(\)\s*\{{|=\s*(?:async\s*)?\())", self.read(path), re.M)


def aliases(text):
    """File keys such as 'P = [test_x.gd](path)' or '| P | test_x.gd |'."""
    found = {}
    pat = rf"(?<![\w`])[*`]*([A-Z][A-Za-z0-9]{{0,2}})[*`]*\s*[=:|]\s*\[?`?({FILE_RE.pattern})"
    for key, path in re.findall(pat, text):
        found.setdefault(key, path)
    return found


def rows(text):
    """Rows of tables whose first column identifies a requirement."""
    header = None
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if not line.lstrip().startswith("|"):
            header = None
            continue
        if i + 1 < len(lines) and re.fullmatch(r"\s*\|[\s:|-]+\|?\s*", lines[i + 1]):
            cells = [plain(c) for c in split_row(line)]
            header = cells if ID_HEADER.match(cells[0].replace(".", "")) else None
        elif header and not re.fullmatch(r"\s*\|[\s:|-]+\|?\s*", line):
            cells = split_row(line)
            ids = parse_ids(cells[0])
            if ids:
                yield i + 1, ids, header, cells


def compact(ids):
    out, ids = [], sorted(ids)
    for n in ids:
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in out)


def check(expected, docs, code, test_re):
    problems, notes = [], []
    seen, cited, results = defaultdict(list), set(), Counter()
    result_of = {}
    checked = set()
    for doc in docs:
        text = doc.read_text(encoding="utf-8")
        keys = aliases(text)
        for line, ids, header, cells in rows(text):
            where = f"{doc.name}:{line}"
            for n in ids:
                seen[n].append(where)
            for h, c in zip(header, cells):
                if RESULT_HEADER.match(h):
                    for n in ids:
                        result_of.setdefault(n, plain(c)[:40] or "(empty)")
            body = " | ".join(cells)
            names = [f for f in FILE_RE.findall(body)]
            for key, path in keys.items():
                if key in map(plain, cells[1:]) or re.search(rf"(?<!\w){key}[`:·\s]{{1,5}}(?={test_re})|`{key}::?\w", body):
                    names.append(path)
            files = []
            for name in dict.fromkeys(names):
                hit = code.find_file(name, doc)
                if hit:
                    files += hit
                elif re.search("test|spec", name, re.I):
                    problems.append(f"{where}: requirement {compact(ids)} cites missing file {name}")
            tests = [t for t in dict.fromkeys(re.findall(test_re, FILE_RE.sub(" ", body)))]
            # `KEY:name` and `file::name` cite a test whatever its name looks like.
            explicit = re.findall(rf"`(?:{FILE_RE.pattern}|[A-Z][A-Za-z0-9]{{0,2}})::?([A-Za-z_]\w*)`", body)
            tests = list(dict.fromkeys(tests + explicit))
            test_files = [f for f in files if f in code.tests]
            if tests or test_files:
                cited.update(ids)
            if test_files and not tests:
                notes.append(f"{where}: requirement {compact(ids)} cites a test file but no test name")
            for t in tests:
                checked.add(t)
                if test_files and any(code.defines(f, t) for f in test_files):
                    continue
                homes = [f for f in code.tests if code.defines(f, t)]
                if not homes:
                    problems.append(f"{where}: requirement {compact(ids)} cites missing test {t}")
                elif test_files:
                    problems.append(f"{where}: test {t} is not in {test_files[0].name}; "
                                    f"found in {', '.join(sorted({h.name for h in homes})[:3])}")
    expected = set(expected)
    missing = expected - set(seen)
    if missing:
        problems.insert(0, f"requirements without a row: {compact(missing)}")
    untested = (expected & set(seen)) - cited
    if untested:
        problems.insert(1 if missing else 0, f"requirements whose rows cite no test: {compact(untested)}")
    extra = set(seen) - expected
    if extra:
        notes.append(f"rows for numbers that are not requirements: {compact(extra)}")
    repeated = [n for n in expected if len(seen[n]) > 1]
    if repeated:
        notes.append(f"requirements with more than one row (a row in another table can hide a missing one): {compact(repeated)}")
    results.update(result_of[n] for n in expected if n in result_of)
    return problems, notes, results, checked, len(expected & cited)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--prompt", type=Path, help="phase prompt with a numbered requirements section")
    src.add_argument("--expect", help="requirement numbers, e.g. 1-40 or 1-12,15")
    ap.add_argument("--root", type=Path, default=Path("."), help="project root (default: current directory)")
    ap.add_argument("--test-pattern", default=TEST_RE, help="regular expression for test names")
    ap.add_argument("coverage", nargs="+", type=Path)
    a = ap.parse_args()
    for p in [*a.coverage, *([a.prompt] if a.prompt else [])]:
        if not p.is_file():
            ap.error(f"file not found: {p}")
    gaps, source = [], None
    if a.prompt:
        expected, gaps, source = requirements(a.prompt.read_text(encoding="utf-8"))
        if not expected:
            ap.error("no numbered requirements found in the prompt; use --expect")
    else:
        expected = parse_ids(a.expect)
        if not expected:
            ap.error("--expect must look like 1-40 or 1-12,15")
    problems, notes, results, checked, covered = check(expected, a.coverage, Code(a.root), a.test_pattern)
    if gaps:
        notes.insert(0, f"numbers skipped in the prompt's list: {compact(gaps)}")
    if source:
        notes.insert(0, source)
    print(f"{len(expected)} requirements ({compact(expected)}); {covered} cite a test; {len(checked)} test names checked")
    if results:
        print("Results: " + ", ".join(f"{k}: {v}" for k, v in results.most_common()))
    for title, items in (("PROBLEMS", problems), ("Notes", notes)):
        if items:
            print(f"\n{title} ({len(items)})")
            print("\n".join(f"- {i}" for i in items))
    if not problems:
        print("\nOK. This shows that the cited tests exist, not that they verify each requirement.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
