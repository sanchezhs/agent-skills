# 4. Write the prompt for a phase

The prompt will be run by a new session that has not seen this conversation. Its value lies in passing on what you know now and it does not: the real state, the traps you found, the limits, and what will count as finished.

Write it **when closing the previous phase**, while you still have the context.

## Before writing

If the documentation is too large to read whole, start a read-only explorer subagent, if you have one; a fast, inexpensive model is enough. Without one, do the same search yourself. Ask it for a short brief in which every statement has its file and line:

> Read-only. For phase N of <topic>: scope and acceptance criteria; the approved decisions it implements, with their identifiers; what is pending or needs authorization; what other documents say about it (design, inventories, progress); limits with the next phase; where the previous prompts are; the repo's conventions and check commands. Quote exact terms and names. Point out statements that contradict each other or look out of date. Do not propose solutions.

Meanwhile, check the state of the repo and look at how the previous prompt opens and closes, to keep the format the user already accepts. The brief tells you where to look; it is not the source. Open the passages the phase depends on and read them yourself, because a summary loses exceptions and may repeat something outdated.

Then:

1. Check these in the repo rather than from memory: branch, full SHA, tests, format versions, other people's untracked files. If the progress file says something different, correct it and tell the user.
2. Reread the phase and its criteria in the plan, and the decisions it implements.
3. Go over the previous phase's report, limitations and findings. What went wrong there often shows where this one will go wrong.
4. Copy the commands from the repo's own documentation (`README.md`, `AGENTS.md`, CI) and run them. Do not replace them with the usual ones for the language: the project may not have those tools.
5. Find the real components that will be touched. The files, classes and functions named in the prompt must exist.

## Structure

Adapt the headings; the content should all be there. **Before writing, read [prompt-anatomy.md](prompt-anatomy.md)**: it explains what goes inside each part, with examples and the techniques that prevent silent mistakes.

1. **Assignment and limit.** Which phase it is, what result is wanted, and that it must stop when finished.
2. **Starting point.** Branch, SHA, tests, versions, baseline figures, other people's files to leave alone. Ask for this to be checked.
3. **Binding documentation.** Specific paths, and what prevails if they conflict.
4. **Functional goal.** How it should behave from the outside, and what is **not** wanted ("not just a list of missions").
5. **Scope and boundaries.** A list of what is in. A list of what is out, with the phase each item belongs to. This keeps work from being started early or cut.
6. **Concepts that must not be confused.** Similar pairs the code could mix up: an order and its execution, an event and the news of it.
7. **Prior audit.** Specific components, and the questions to answer before programming.
8. **System rules.** The core. One section per mechanism, with conditions, effects, exceptions and what happens in unusual cases. Cite the identifier of each decision.
9. **Main case.** One difficult example followed from start to finish, with its variants.
10. **Numbered requirements.** Checkable and grouped by topic. Include the negative ones: what must not happen. Make clear that one test can cover several. Use a heading that contains "Requirements" and one unbroken numbering (1, 2, 3…, not R-1.1), so that `scripts/check_coverage.py` can read the list.
11. **Integration scenarios.** Complete situations that involve several mechanisms.
12. **Technical quality.** Persistence and migration, determinism, performance, compatibility: only what applies.
13. **Verification.** Real commands, simulations, screenshots, comparison with the baseline.
14. **Independent reviews.** At which points, with which specific questions for this phase, and with which model or tool. Say whether it needs a mid-phase review and of which part.
15. **Documentation, Git and GitHub.** What gets updated and what is allowed: local commit, issue comment, push, PR.
16. **Autonomy.** When to ask.
17. **Acceptance, final report and stopping condition.** Observable acceptance criteria, what the report must show, what must not be started, and the intent behind the phase.

Sections 14 to 17 can refer to this skill if the session that will run the prompt has it installed; write only what differs. If you do not know, or the prompt is going to another tool, make it self-contained.

## What makes it good

- **It is specific.** "Audit persistence" says little. "Check whether the `lifted` event identifies the besieger or the beneficiary" prevents a bug.
- **Its requirements come from the design.** Do not invent rules to fill space. If you find an unmade decision while writing, ask about it now or mark it as open; do not slip it in as approved. The same goes for a decision the design leaves pending: do not choose a value yourself, not even a provisional one. State that the session must get the answer before building that part.
- **It fixes the what and leaves the how.** Behavior and limits are mandatory; the implementer chooses classes and algorithms unless there is an earlier decision.
- **It is as long as it needs to be, without filler.** A complex phase may need thousands of lines because it has many rules and cases. Length is not a goal: if a line would not change what the implementer does, remove it. Link to inventories instead of copying them.
- **It does not repeat itself.** A rule stated in three sections ends up with three versions.

## Delivery

1. Save it in `prompts/phase-N.md`, headed with `Status: proposed`, the date and the starting SHA. Once it is in the repo, the new session can read it without copy and paste, and there is a record of what was requested. If it is very long, write it to the file in parts. Leave it uncommitted unless the user or the repo's rules allow a commit at this point: asking for a prompt does not authorize one.
2. Reread it as someone receiving it without context. Do all the paths and names exist? Does each criterion in the plan have at least one requirement? Are there contradictions? Is it clear where to stop? Are paths relative to the repo?
3. Run the main case and its variants by hand through the rules you wrote, noting the full state after each step (every list, every status). Compare each step with the wording of the approved decisions. This is where rules that look right one by one turn out to contradict each other: something collected that stays in the queue, something expired that goes back to the same person.
4. In the conversation, do not paste it in full unless asked. Summarize what you emphasized and why, the open decisions, and the sentence that launches it. Put each open decision as a short question with its options and your recommendation, so the user can answer in the launch message. Otherwise the new session has to stop halfway to ask.

   > I authorize phase N. Run `docs/plan/<topic>/prompts/phase-N.md`.

Do not start the phase: the user authorizes it by launching it.
