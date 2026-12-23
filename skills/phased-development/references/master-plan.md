# 2. Master plan

Turn the approved design into phases that can be run and verified separately. Write it once and correct it if a phase uncovers something. Do not detail every phase yet, because that detail depends on how the earlier ones turn out.

## Split into phases

- Each phase leaves the repo working and can be checked on its own.
- Usual order: model and data → logic → persistence and effects → automated behavior → interface → integration and calibration. Adapt it to the real dependencies.
- A phase should fit in one long session. If it mixes two goals that would be reviewed separately, split it.
- Bring risky or uncertain work forward: it is cheaper to find out early that the design does not work.

## Contents of `plan.md`

1. **Goal.** What the end user should be able to do, and what this feature is not.
2. **Sources of truth.** Binding documents and which one prevails.
3. **Phases.** For each one:
   - The result it delivers.
   - The design decisions it implements, by identifier.
   - What it depends on.
   - What it does **not** include, and which phase does.
   - Acceptance criteria that can be checked. "Works well" cannot; "after reloading, the game keeps its commitments and does not repeat effects" can.
4. **Shared technical rules:** compatibility, performance, and a link to `ARCHITECTURE.md`.
5. **Verification** for each phase: the repo's real commands.
6. **Completion criteria** for the whole feature.

Check that every approved decision appears in some phase. Put the ones that do not in a deferred list, with the reason.

## Finish

1. Create `progress.md` with the table of phases and their status.
2. Prepare the issues as described in [github.md](github.md).
3. Write the prompt for the first phase as described in [phase-prompt.md](phase-prompt.md).
4. Present the plan and wait for authorization of the first phase.
