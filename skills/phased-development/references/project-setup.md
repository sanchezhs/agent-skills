# 0. Set up the project

Every phase starts in a new session. `AGENTS.md` tells it how to work here and `ARCHITECTURE.md` tells it how the system is built. Without them, each session works both out again, and not always the same way.

Check once, when you first use this skill in a repo:

| Repo | `AGENTS.md` | `ARCHITECTURE.md` |
|---|---|---|
| **Empty or just started** | Create it now with what is known | Create it when the technical design is approved (see below) |
| **Has code, files missing** | Propose it, based on what the repo shows | Propose it, based on the code |
| **Already has them** | Follow it; do not rewrite it | Follow it; correct it when a phase changes something |

In a repo with code, say in one line what is missing and offer to create it. Do not hold up the user's request over it. If the project keeps the same information under another name, use that file instead of adding a second one.

## AGENTS.md or CLAUDE.md

Keep a single source. `AGENTS.md` is read by several tools, so put the rules there. If Claude Code is used too, add a `CLAUDE.md` that contains only the line `@AGENTS.md`, plus anything specific to Claude. If the repo has only a `CLAUDE.md`, leave it as the source unless the user wants to use other agents.

Include only what an agent could not guess and needs in almost every session:

- What the project is, in one or two sentences.
- Commands to install, run and test. Run them before writing them down; in an empty repo, add them when they exist.
- Rules for branches, commits and what needs the user's approval.
- Languages: code, documentation, commits, user-facing text.
- Invariants: what must not be broken or edited by hand.
- Where to find the rest: architecture, design, plan, progress.

Keep it short, because it is loaded in every session. Put details in other documents and link to them. Leave out current status, which goes out of date, and general advice such as "write clean code".

Ask the user only for the preferences you cannot see in the repo, all in one block with a recommendation for each.

## ARCHITECTURE.md

**In an empty repo**, the architecture follows from what the developer needs, so ask, research and propose before writing anything:

1. **Ask about needs, not technologies.** One block of questions, only those whose answer would change the architecture and that the request does not already answer. Usually:
   - What it must do first, and what it may need to do later.
   - Who will use it, how many people, and on which devices.
   - What data it handles, how much, how sensitive it is, and whether it must work offline.
   - Where it will run, who will maintain it, and with what budget.
   - Which languages and tools the developer knows, wants to learn or wants to avoid.
   - What is fixed: deadlines, systems to integrate with, legal requirements.

   Offer a likely default for each, so "ok" is a valid answer. "I don't know" is valid too: treat it as an assumption and write it down.
2. **Research with those answers.** Look at how similar projects solve it, and check in current official documentation the facts the choice depends on: maintenance status, limits, licences, prices, compatibility. Memory goes out of date on exactly these points. If a doubt can be settled with a small throwaway test, do that. Save the sources.
3. **Propose two or three complete architectures** that differ in something important, not in one library. Include the simplest one that would meet the needs. For each: the parts and how they connect, the stack, how it answers this developer's needs, what it costs to build and maintain, what would become hard later, and when it would be the wrong choice. Compare them in a table.
4. **Recommend one**, citing the answers that decide it, and say which change in those answers would change the recommendation. The developer can combine parts of several; check that the combination still holds together.
5. **Settle the remaining details** as a normal block of [design-in-blocks.md](design-in-blocks.md): state, persistence, testing approach, repo structure.
6. **Write the file** once approved, with the reasons and the rejected alternatives. Mark what is not built yet as **planned**. Each phase changes the parts it builds from planned to current.

Size the answer to the project: a small script needs two questions and a paragraph, not a study. The same steps apply when an existing project needs a major architectural change; there, include keeping the current architecture as one of the options.

**In a repo with code**, describe what exists, checked against the code. Where the code and the intended design differ, record both; do not describe the wish as fact.

Contents:

1. Overview: what goes in, what comes out, and the main parts.
2. Components: responsibility of each one, where it lives, and what it must not do.
3. Flow: the path of one representative operation from start to finish.
4. State and data: the source of truth for each thing, formats and versions.
5. Dependency rules: who may call whom.
6. Main technical decisions, with the reason and the rejected alternative, or a link to them.
7. Where to make common changes: "to add X, touch Y".

Describe responsibilities and boundaries, not every file or function: that detail goes out of date and the code already shows it. Use a diagram if it makes the relationships clearer.

## Keeping them current

Update them in the same commit as the change that affects them. Closing a phase includes checking that both still tell the truth.
