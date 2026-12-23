# 3. Run a phase

Check that the user has authorized **this** phase. If `prompts/phase-N.md` exists, it is the assignment; if not, write it first using [phase-prompt.md](phase-prompt.md).

## 1. Get your bearings

- Check the branch, HEAD, local changes (yours and others') and the issue. Compare them with the starting point in the prompt: if they do not match, find out why before continuing.
- Read the binding documentation listed.
- Run the test suite and record the baseline result. Without it you cannot show that you have broken nothing.

## 2. Audit

Before writing code, trace how the parts you are going to touch work today: what can be reused, what needs extending, what is missing, who writes each piece of data and in what order. Document it with file and line. The audit prevents the most expensive mistake: building a second system alongside one that already existed.

Finish with a short technical proposal.

## 3. Independent architecture review

Ask a reviewer who did not write the proposal to look for contradictions, duplication, edge cases and simpler alternatives.

These rules apply to every review in the phase:

- **Who.** Prefer a different model from the one implementing, because it is less likely to share its blind spots. Use one the user has already set up or named; do not send code to a new service on your own initiative. Otherwise, use a reviewer subagent with a clean context.
- **How.** Read-only access, selected context instead of the whole repository, specific questions and a length limit for the answer.
- **Record.** Which model actually answered, what it found, and usage or cost if the tool reports it.
- **Judgment.** The reviewer can be wrong. Check each comment against the code and record which ones you accept and which you do not, with the reason.

## 4. Implement

- Work in verifiable steps, with tests alongside the code.
- Two agents never modify the same files at once.
- Keep the coverage matrix up to date, so you do not have to rebuild it from memory at the end.
- Report progress by milestone: what works, what has been checked, what is left.
- If work belonging to another phase comes up, note it in the progress file and do not start it.

### Mid-phase review, for complex phases

If the phase has a part where a mistake would go unnoticed (rules with many cases, data migration, money, permissions), have it reviewed as soon as it works, before building on it. Ask for concrete examples where the system would give a wrong result without failing: something counted as done that was not, or the reverse.

## 5. Verify

- The full suite, reading the logs and not just the exit code.
- The prompt's requirements, one by one. A test covers a requirement if it asserts that condition, not because it runs without errors.
- Real use: start the application, take screenshots if there are visible changes, save and reload if there is state.
- The comparison with the initial baseline. Every difference is either intended and explained, or a regression.

Coverage matrix:

| No. | Requirement | Test (file · method) | Result | Limit |
|---|---|---|---|---|

Result: verified · partly verified · depends on another phase · failed. Do not upgrade "partly verified" to "verified" in order to close.

Then check the matrix with the script in this skill's folder, run from the project root:

```bash
python3 <skill folder>/scripts/check_coverage.py --prompt docs/plan/<topic>/prompts/phase-N.md docs/plan/<topic>/coverage-N.md
```

It finds requirements without a row, rows without a test, and cited tests that do not exist. If the matrix is split across files, pass them all. Fix what it reports in the tests or the matrix, not by rewording the row. It cannot tell whether a test really verifies its requirement: that is for you and the reviewer. A requirement checked without an automated test (a screenshot, a measurement) will be reported; leave it and explain it in the closing report.

## 6. Independent review of the result

Give the reviewer the full diff, **including new untracked files**. Ask for severity, file, function, a reproducible example and the smallest fix.

For each finding: reproduce it → fix it → add a regression test → rerun what is affected. If the fix is significant, ask for a final review of that change alone. Wait for every review before closing. If a review could not be done, say so; do not report it as done.

## 7. Document and close

1. Update the progress file, coverage, `ARCHITECTURE.md`, project status, and the README if what users can do has changed.
2. Record technical decisions, limitations and provisional parameters.
3. Commit and update the issue as described in [github.md](github.md).
4. Final report:
   - The outcome in one sentence, the SHA and the test totals (existing, new, failed).
   - What can be done now that could not be done before.
   - Technical decisions the user should know about.
   - Review findings and how they were fixed.
   - Limitations, pending work and risks for the next phase.
   - Links to coverage and measurements; do not copy them in full.
5. **Stop.** Offer to write the prompt for the next phase.

## If the session runs short

Leave the repo in a coherent state and write the exact point to resume from in `progress.md`: what is done, what is half done, what fails and what comes next. Do not cut the scope so that you can call it finished.
