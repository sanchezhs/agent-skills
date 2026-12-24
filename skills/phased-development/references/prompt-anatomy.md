# Anatomy of a phase prompt

What goes inside each part listed in [phase-prompt.md](phase-prompt.md), and how to write it. It comes from studying prompts that worked on a large real project. The examples here are invented: a parcel-delivery app whose phase 3 adds failed deliveries and returns.

## Contents

- [How much to write](#how-much-to-write)
- [Six techniques that do most of the work](#six-techniques-that-do-most-of-the-work)
- [Part by part](#part-by-part)
- [One mechanism, fully written](#one-mechanism-fully-written)
- [Before you deliver](#before-you-deliver)

## How much to write

Size follows the number of rules and cases, not ambition. The same author wrote one phase in about 17,000 words, with 220 requirements in one-line lists, and a later one in 2,700, in dense paragraphs that point to the approved documents by file and section. Prefer the second style when the rules are already written down: cite them, and use the space for what the documents do not say, such as distinctions, traps, tests and limits. Spell the rules out when the prompt is the first place they are written.

In the long one the space went roughly like this:

| Block | Share |
|---|---|
| Assignment, starting point, documents, goal, scope, reviews, audit | 15 % |
| System rules, main case, persistence | 40–45 % |
| Requirements and integration scenarios | 20 % |
| Regression, simulations, performance, checks | 10 % |
| Documentation, examples, acceptance, Git, autonomy, report, stop | 15 % |

A phase that touches two files may need 1,000 to 2,000 words. If the rules take up less than a third of the prompt, you are probably describing process instead of the system. Omit a part that does not apply; do not fill it.

## Six techniques that do most of the work

**1. Say what does not count.** After what satisfies a rule, list what looks like it but does not. This is where implementations go wrong without failing.

> Delivered: the recipient or an authorized person has the parcel.
> Not enough on its own: the driver marked it as done · the van reached the street · a photo without a name · the parcel was left at the depot.

**2. State the central rule in one sentence, then rule out its near misses.**

> One charge per failed attempt and customer. Not one per day, not one per notification, not one per parcel in the same stop.

**3. Use the same card for every item of a kind.** If there are five return reasons, define the fields once and fill them in for all five. The gaps show up by themselves. An item is not done because its name exists in an enum.

**4. Separate similar concepts with "X is not Y".** Use pairs the code could really mix up: *a pause is not a cancellation*; *paying for a return is not receiving the parcel*.

**5. List the events that must change nothing.** Opening a view, reloading, receiving the same notice twice, processing the close again, changing the assigned person. Each is a possible duplicate.

**6. Pair every obligation with its limit.** "Reuse the existing scheduler; do not create a second one." "Notify the customer; do not assume they have read it." The limit prevents the overreaction to the rule.

## Part by part

### 1. Assignment and limit
Authorized phase, result in two or three sentences, and what would **not** be accepted as that result: a proposal, a set of data structures, methods that only work in tests. End with the phase that must not be started.

### 2. Starting point
- Branch, full SHA, test count, format versions, other people's files.
- The last thing fixed in the previous phase and the test that protects it. It is the easiest thing to break.
- Reference figures that can be reproduced, if there are any.
- An instruction to check all this, because it may have changed, and to avoid destructive commands when preparing the workspace.

### 3. Binding documentation
Real paths, in order of authority, and what each one decides. Say that approved decisions beat the examples and names in this prompt, and that an accidental limitation of the current code is not a decision.

### 4. Functional goal
Start with the question or action that proves the phase works, in the user's words: "looking at a parcel, I want to know who has it, why it did not arrive and what happens next". Then three pieces:
- **The cycle**, as steps or arrows, from the real event to its last consequence, including saving and reloading. Say which steps are not automatic.
- **What the user will be able to do**, as concrete actions, including failing, changing their mind and recovering.
- **What the system must not do** in the process.

### 5. Scope and boundaries
A numbered list of what is in. A list of what is out, each item with its phase. For the closest boundary, explain what this phase leaves ready for the next and what it must not build "to prepare the future".

### 6. Concepts that must not be confused
One or two lines per concept, with an example. Add that they do not all need their own class or field: the distinction must exist in behavior.

### 7. Prior audit
Name the real components, grouped by area. For each, ask: what state it holds, **every path that can change it**, at what point it acts, what it already causes, how it is identified, how it is saved and restored. Add specific questions about the risky points ("where is the current fee applied, and what stops being valid?").

Ask for a result in four groups: reusable as is, reusable with a small extension, new and unavoidable, not possible yet. The session shares it and continues without waiting, unless it finds a contradiction.

### 8. System rules
One section per mechanism. See [the full example](#one-mechanism-fully-written). Across them, cover:
- **Identity:** what makes two things the same, and what does not create a new one.
- **Order:** the sequence of resolution, and which results may not depend on the order of traversal. If several items are resolved together, evaluate all, decide, then apply.
- **Knowledge:** who knows what, and when. An event and the news of it have different dates.
- **Undefined values:** a value the design leaves pending is a question for the user. A tuning value nobody has decided and that does not change the design can be provisional: record name, value, unit, reason and effect.

### 9. Main case
The most difficult realistic situation, not the simplest. Give the actors, the initial state and the steps with the full state after each. Then number the variants (10 to 40 in a complex phase): no means available, means appear, refusal, acceptance without action, action that fails, success through another route, success by a third party, late arrival, loss after success, interruption, reload halfway, the same problem reappearing.

For each variant ask what was promised, what happened, what evidence remains, which outcome applies and **why not another one**.

### 10. Requirements
One line each, stating a single observable fact that a test can refute. Group them by topic, with the range in the title.

> 14. A repeated notice does not create a second charge.
> 15. A cancelled attempt does not count as an attempt.

Avoid "handles returns correctly". Balance what must happen with what must not. Define the result labels, and when each may not be used: not "verified" because a class exists, nor because the test runs without an assertion that would fail if the behavior broke.

### 11. Integration scenarios
Each starts from one state and compares equivalent copies that take different paths. Use the real producer of each event at least once, not a direct call to the method that sets the expected result. Label prepared states as such.

When the phase is mostly about use, a table of journeys works better than a long list: one row per journey, with the minimum that must be checked. Keep the numbered requirements as well, so that coverage can be traced.

To check that hidden information does not leak, build pairs of states that differ only in what the actor cannot know: the decision must be the same. Then reveal the fact and check that it can change.

### 12. Technical quality
- **Migration:** which old versions load, and what an old file must **not** receive: retroactive debts, invented history, penalties for events already settled.
- **Reload:** saving halfway and continuing gives the same result as not saving. Corrupt data is rejected and the last valid file is kept.
- **Randomness:** queries consume none, and new draws do not shift those of other systems.
- **Performance:** which operations to measure, how many samples, compared with what.

### 13. Verification
Exact commands. For anything visual, name the resolutions and states to capture, and have a reviewer say what they understand from the image alone: what is being asked, by when, and where they would click. If they cannot tell, the design needs work.

If there is a baseline, ask when the first difference appears, what causes it, and whether it was intended. Say explicitly not to tune values to preserve the old figures.

### 14. Independent reviews
For each review: when, what it looks at (a concrete list for this phase), what context it receives, and what form the findings take. Ask for examples that give a wrong result without failing: something lost, duplicated, or counted twice. Include the bodies of the tests, not just their names.

### 15. Documentation, Git and GitHub
Files to update and the fact each one keeps. For Git, list separately what is allowed and what is not.

### 16. Autonomy
The milestones to report, what the session decides alone, and the short list of reasons to stop. Say that the length of the prompt is no reason to reduce the scope, and that a record must be kept to resume from.

### 17. Acceptance, final report and stopping condition
- **Acceptance:** observable statements, one per line, that the user could check.
- **Examples in the report:** name the situations you want to see, taken from real runs, with values before and after. An invented example presented as run is worse than none.
- **Report:** its sections, starting with what can be done now that could not be done before.
- **Stop:** what must not be started or published.
- **Intent:** close with a few sentences on the experience being sought and what would be a wrong way to meet the requirements. It guides every case the rules did not foresee.

## One mechanism, fully written

> ### 8.3. Second delivery attempt [B2, B4]
>
> After a failed attempt the parcel gets one more, on a later day.
>
> **Conditions.** The first attempt is recorded as failed. The parcel is in the depot. The customer has not cancelled.
>
> **Effect.** A new attempt is created, linked to the first. The parcel keeps its number and its original date.
>
> **Counts as a failed attempt:** the driver reached the address and nobody could receive the parcel.
>
> **Does not count:** the van did not leave · the address was skipped for lack of time · the driver cancelled before arriving · the same failure reported by two channels.
>
> **Exceptions.** Refrigerated parcels have no second attempt: they go to 8.5.
>
> **Unusual cases.**
> - The customer cancels while the parcel is on its way: the attempt is completed or fails, then 8.6 applies.
> - The depot closes before the second attempt: the deadline is extended; no attempt is consumed.
> - Reloading between the two attempts creates neither a third attempt nor another charge.
>
> **Who knows.** The customer learns of the failure when the notice is sent, not when it happens.
>
> **Limits.** Reuse the current route planner. Do not add priorities: they belong to phase 4.

The matching requirements would be: a skipped address does not consume an attempt; two reports of the same failure create one attempt; a refrigerated parcel never has a second attempt; reloading creates no attempt.

## Before you deliver

- Can you point to the line that forbids each mistake you fear most?
- Does each mechanism have at least one "does not count" and one unusual case?
- Does every item of a kind have all the fields of its card?
- Does each rule have a requirement, and does each requirement come from an approved decision?
- Do the main case and the rules give the same result, step by step?
- If you deleted this line, would the implementer do anything differently? If not, delete it.
