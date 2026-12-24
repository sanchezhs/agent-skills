# agent-skills

Skills for coding agents. For now there is one: **`phased-development`**.

> **Status: experimental.** The skill is still being tested and will change. See [what has been tested](#what-has-been-tested) before you rely on it.

## Why

Building a large feature with an agent often leaves you doing the tedious part: researching options, answering dozens of separate questions, writing long prompts, and explaining everything again in each new session.

This skill comes from a way of working that went well while building a large feature for a strategy game:

- The agent researched each decision before asking about it, and gave alternatives with a recommendation.
- Decisions came grouped in blocks, so one short answer could settle several.
- The work was split into phases, each in its own session with its own tests and review.
- At the end of each phase, while it still had the context, the agent wrote the prompt for the next one.
- Everything was written down in the repo and in GitHub issues.

The skill turns that into a process you can reuse in other projects. You keep the judgment and the important decisions; the agent does the research, the writing and the record keeping.

## What it does

| Step | What happens |
|---|---|
| **0. Set up** | Creates or proposes `AGENTS.md` and `ARCHITECTURE.md` if they are missing. In an empty repo it asks what you need, researches, and proposes complete architectures to choose from |
| **1. Design** | Researches and presents the pending decisions in blocks, with alternatives and a recommendation. You can answer "ok" or "C1 A, rest ok" |
| **2. Plan** | Writes a master plan: phases, boundaries and acceptance criteria that can be checked |
| **3. Run a phase** | Audits the code, implements, tests, gets independent reviews, documents the work, and stops |
| **4. Next prompt** | Writes the prompt for the next phase and saves it in the repo, ready for a new session |

Some rules apply throughout:

- Finishing a phase never authorizes the next one. You do.
- Pushing, opening PRs and closing issues happen only when you ask.
- A review or a test that did not happen is never reported as done.
- The rules of your own repo take precedence.

It is meant for features that need several sessions. For a small fix it only adds overhead.

## Install

The skill uses the `SKILL.md` format, which Claude Code and opencode can read.

```bash
git clone https://github.com/sanchezhs/agent-skills.git
cd agent-skills
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/phased-development" ~/.claude/skills/phased-development
```

For a single project, link or copy the folder into that project's `.claude/skills/`.

## Use

In Claude Code, call it by name with `/phased-development`, or just ask. Calling it by name is more reliable, because some models do not always pick it up on their own.

- "I want to build X. What decisions do we need to make?"
- "This repo is empty. Let's start project X."
- "The design is approved. Prepare the plan."
- "I authorize phase 2."
- "Give me the prompt for phase 3."

You can write in any language. The agent answers in yours and writes documents in the one your repo uses.

## Coverage checker

A phase prompt lists numbered requirements, and each phase keeps a table showing which test covers each one. `check_coverage.py` compares the two and reports missing rows, rows without a test, and cited tests that do not exist.

```bash
python3 skills/phased-development/scripts/check_coverage.py \
  --prompt path/to/phase-2.md path/to/coverage-2.md
```

It needs only Python 3 and changes nothing. It shows that a test exists, not that it really verifies the requirement.

Run its own tests with `python3 -m unittest discover -s tests`.

## What has been tested

Small trials, judged with hidden tests where possible and by hand elsewhere. Treat the results as hints, not as a benchmark. The main round used one model (GLM), two toy projects that were not used while writing the skill, and three runs of each case with and without it.

- **Phase prompts:** better with the skill. All 6 had the right starting commit and test count and left the undecided question to the user. Without it, none gave the test count and one made the decision itself. They took about seven times longer to write (median 5 minutes against under 1).
- **Resulting code:** no measurable difference. Both groups passed 121 of 123 hidden checks. The phases took about twice as long with the skill, one never finished because its review step stalled twice, and one stopped to ask three design questions.
- **Independent reviews:** they found real money bugs in two runs, but missed bugs in two others. One of those, an approved rule that stopped working when the data was changed from another process, appeared in two of the three runs with the skill and in none without it.
- **Empty repo:** with the skill, the agent asked about needs first (2 of 2). Without it, it built an app without asking (2 of 2).
- **Design decisions:** a draw. The skill was picked up on its own in 2 of 3 runs.
- **Small changes:** the skill stayed out of the way (3 of 3).
- **A faster, weaker model (Step):** not reliable for writing phase prompts, even with the skill.

Not tested yet:

- Large features over several phases, which is what the skill is for.
- The architecture proposals that follow the first questions.
- Reviews by a different model from the one that wrote the code.

Some of the instructions were changed after these trials and have not been tested again.

Reports of what works and what does not are welcome in the [issues](https://github.com/sanchezhs/agent-skills/issues).

## License

[Apache License 2.0](LICENSE). You may use, change and share this work, including commercially. If you distribute it or something based on it, keep the credit in [NOTICE](NOTICE) and say which files you changed.
