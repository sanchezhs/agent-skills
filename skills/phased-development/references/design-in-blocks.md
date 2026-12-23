# 1. Design in blocks of decisions

Goal: the user decides everything important without answering fifty separate questions or doing the research themselves.

## 1. Understand before asking

1. Read the current design and the related code. Separate what is already decided from what is pending.
2. List every pending decision and remove those you can settle yourself: the ones with a clear answer in the code, in earlier decisions or in common practice. Record them as settled by you, so the user can correct them.
3. Group the rest into blocks by topic (A, B, C…), with roughly 3 to 7 decisions each. Order them by dependency: first the ones that constrain the others.
4. Present the map of blocks and start with the first, so the user knows how much is left.

If there are only about a dozen decisions in total, present all the blocks in one message, so the user can settle everything in one answer. One block per message is for large designs, where later blocks depend on earlier answers.

## 2. Research each block

Research **before** recommending, in this order:

1. The repository: code, documents, local sources.
2. External sources, when the decision depends on facts or on how others have solved it.
3. Measurements or simulations, when you can check something instead of giving an opinion.

Separate documented fact, inference and proposal. Save the sources in the repo with their references: they will be needed during implementation. If there are independent lines of research and the user has agreed to use subagents, run them in parallel and check their results before using them.

## 3. Present the block

```markdown
## Block C. <Topic> (3 of 7)

<What this block settles and what you found out, in a few lines.>

### C1. <Specific question>?
- **A.** <option>: <main consequence>
- **B.** <option>: <main consequence>
- **C.** <option>: <main consequence>

**I recommend B** because <reason tied to this project>.

### C2. …

**Summary:** C1 B · C2 A · C3 yes
You can answer "ok" or give only the changes: "C1 A, rest ok".
```

- Options must be real alternatives, not one good option and two fillers. If only one is reasonable, propose it and ask for a yes.
- When an abstract description is not enough, use an example to show how the decision would play out in use (a screen, a turn, a request).
- Figures are provisional unless they have been measured.
- Recommend what best serves the people who will use it, then weigh the cost. "The code already works that way" is a cost argument, not a reason by itself: say what the user would gain and lose.
- Start with the decision that defines what the thing *is* (what exactly gets reserved, charged, shared). It is easy to assume it from the existing data model without noticing, and everything else hangs from it.
- Before sending, follow one ordinary case and one awkward case through all your recommendations together. If two of them clash, fix them. Check that the count of decisions you announce is right.

## 4. Take the answer

- Interpret short answers: "f1 b, f2 combine b and c, f3 ok". "Ok" or "go ahead" approves the recommendations in the block presented, not those in future blocks.
- If the user qualifies a decision, restate it with that change. If an objection reveals a general principle ("I don't want the factions to be interchangeable"), record it as a guiding principle and check whether it affects what is already approved.
- If they are unsure about one, leave it open, close the rest and come back to it with a better proposal.
- Record the block in `design.md` **before** moving to the next one.
- If the user delegates ("continue unless there is a critical decision"), carry on, mark those decisions as made by delegation and summarize them at the end.

Record format:

| ID | Decision | Status | Reason | Rejected |
|---|---|---|---|---|
| C1 | … | Approved (date) | … | A: … |

Identifiers are never reused or renumbered: the plan, prompts, tests and issues cite them.

## 5. Close the design

Before calling it closed, review it critically, as if you had to implement it tomorrow:

- Are there contradictions between blocks, or with the earlier design?
- Can each rule be checked? What data would that need, and does it exist today?
- Are there general claims that should be an item-by-item inventory? "All 110 entities reviewed" does not replace the list.
- Which edge cases would put the rules to the test? Write several complete scenarios: they will become tests later.

Fix what you find, ask only about what is the user's to decide, and request final approval. Then move on to the master plan.
