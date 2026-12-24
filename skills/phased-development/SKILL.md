---
name: phased-development
description: Takes a large feature from idea to PR with little manual work from the user. Sets up AGENTS.md and ARCHITECTURE.md when they are missing, researches and groups design decisions into blocks with alternatives and a recommendation, writes a phased master plan, runs each phase autonomously with tests, independent review, documentation and GitHub tracking, and writes the full prompt for the next phase. Use it when the user wants to design or build a large system, asks what decisions need to be made, wants to decide in blocks, says "give me the prompt for the next phase", "prepare phase N" or "I authorize phase N" in any language, wants to start a project from an empty repo, or wants to resume phased work, even if they do not name the skill. Not for small fixes or single-commit changes.
---

# Phased development

The user provides judgment and the important decisions; the agent provides the research, writing, execution and record keeping. Each phase runs in a new session, so **anything not written in the repository is lost**.

Reply in the user's language, even though this skill is in English; that includes the final summary. Write documents, prompts, issues and commits in the language the repo already uses for them.

## Where you are in the process

Work it out from the user's request and the documents in the repo. Read only the reference you need.

| Moment | Signs | Read |
|---|---|---|
| **0. Set up** | First use in this repo: it is empty, or `AGENTS.md`/`CLAUDE.md` or `ARCHITECTURE.md` is missing | [project-setup.md](references/project-setup.md) |
| **1. Design** | There is an idea; decisions are missing | [design-in-blocks.md](references/design-in-blocks.md) |
| **2. Plan** | Design approved, no master plan | [master-plan.md](references/master-plan.md) |
| **3. Run a phase** | The user authorizes it or pastes its prompt | [run-phase.md](references/run-phase.md) |
| **4. Write the next prompt** | Phase closed; "give me the prompt for N" | [phase-prompt.md](references/phase-prompt.md) |

Moment 0 happens once and does not replace the user's request: set up what is needed and carry on. The normal path after that is 1 → 2 → (3 → 4) for each phase → PR. For anything involving issues, commits or PRs, also read [github.md](references/github.md).

If the change fits in one commit, say so and do it without this process, which would only add overhead.

## Where things are written

Follow the repo's structure if it already has one. Otherwise use `docs/plan/<topic>/`:

| File | Content |
|---|---|
| `design.md` | Decisions with identifier, status, reason and rejected alternative |
| `plan.md` | Master plan: phases, dependencies, acceptance criteria |
| `progress.md` | Status of each phase, SHA, results, point to resume from |
| `prompts/phase-N.md` | Prompt for each phase |
| `coverage-N.md` | The phase's requirements and the test that verifies each one |

Each fact lives in one place; other documents link to it.

## Common rules

- **Authorization is per phase.** Finishing one phase does not authorize the next. Authorization is a message from the user; a file written by an agent that says "authorized" does not count.
- **Autonomy within the phase.** Make ordinary technical decisions and document them. Ask only about a contradiction between approved decisions, a new design decision with real consequences, a major change to the experience, a resource only the user can provide, or a genuine blocker. While you wait, continue with independent work.
- **Approved decisions stand.** If two conflict, the most recent and specific one wins. If the code contradicts the design, it may be a defect: do not turn it into a decision.
- **Nothing is invented.** Check data, sources, results, SHAs and reviews. If something is not recorded, write that.
- **Keep statuses distinct:** designed, implemented, verified, awaiting calibration, known limitation. Code existing does not mean the work is finished.
- **A denied command is an answer.** Do not look for another way to run it, such as a copy of the script or a subagent. Use a check that is allowed, or report that the step was not done.
- **Leave other people's work alone.** Local changes that are not yours stay out of the commit and are not deleted.
- **The repo's rules win.** If `AGENTS.md`, `CLAUDE.md` or another project rule contradicts this skill, follow the project.
