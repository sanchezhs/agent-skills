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

So far, only small trials: a toy project, two tasks (listing design decisions and writing a phase prompt), two models, and two or three runs of each, judged by hand. Treat the results as hints, not as a benchmark.

- **Phase prompts, stronger model (GLM):** clearly better with the skill. It caught false data planted in the progress file, kept an undecided question open and found design gaps. It also took several times longer.
- **Phase prompts, faster model (Step):** not reliable, even with the skill. The prompts contained contradictory rules, and the skill was not always triggered.
- **Design decisions:** mixed. The answers were easier to reply to, but the recommendations were not consistently better.
- **Coverage checker:** has its own tests, and was also run on four real coverage tables with 74 to 220 requirements.

Not tested yet:

- Running a complete phase, including the independent reviews.
- Setting up a project and proposing architectures.
- Whether better prompts lead to better code.

Some of the instructions were changed after these trials and have not been tested again.

Reports of what works and what does not are welcome in the [issues](https://github.com/sanchezhs/agent-skills/issues).
