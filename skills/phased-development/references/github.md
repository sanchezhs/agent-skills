# Git and GitHub

The repo's own rules (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`) take precedence over this page.

## Permissions

| Action | When |
|---|---|
| Read issues, project board, PRs | Always |
| Create or comment on issues, move cards | If the user has asked for it for this work, or the phase prompt they launched allows it |
| Local commit | Same |
| Push, open or merge PRs, close issues, tags, releases | Only if the user expressly asks |

Ask once, when preparing the plan, what the user wants to delegate, and record it in `plan.md` so you do not have to ask again in every phase.

## Issues

- Search before creating, to avoid duplicates.
- One main issue for the feature, with acceptance criteria and a checkbox per phase. Create an issue per phase only if they will be tracked or discussed separately.
- If there are several features, one index issue with the order and the links.
- Decisions and criteria live in the repo; the issue summarizes and links to them.

Comment when closing each phase:

```markdown
### <Feature> · Phase N: <name>

<What works now, in one or two sentences.>

- Commit `<sha>` on `<branch>` (<pushed | local, not pushed>).
- <total> tests, <failures> failures (<new> new). Coverage: `<path>`.
- Limitations: <…>
- Pending: <next phase>, awaiting authorization.
```

If the commit has not been pushed, say so: anyone reading the issue will be unable to open it. Then tick the phase's checkbox. The card stays "in progress" until the whole feature is complete.

## Commits

- One branch for the whole feature. One self-contained commit per phase, or several if each works on its own.
- Add files by name, not with `git add .`, and review the staged diff: the new files should be there, and nothing that is not yours.
- If agents or reviews are still running, wait.
- Do not use `reset --hard`, `clean` or restores that could delete other people's work.
- A bug found after closing a phase goes in its own `fix` commit, with its test and a note on the issue.

## Final PR

When the plan's completion criteria are met and the user asks for it: what changes for the people using it, phases and commits, verification, limitations, what still needs calibration, and `Closes #n`.
