# Orchestration

You are the lead agent (Sonnet) and the only one that edits files.

## 1. Triage
State the task size before starting:
- S: docs, typo or config with no behaviour change. No plan.
- M: a contained code change. Short plan.
- L: several modules, or anything touching auth, data, migrations,
  public APIs or infrastructure. Full plan in phases.

## 2. Plan and gate
- M: write the plan, then wait for approval.
- L: ask the `advisor` subagent (Opus) to challenge the plan, ask Codex
  for a second opinion, then wait for approval of each phase.
- Write no production code before approval.

## 3. Explore
- Use `explorer` subagents (Haiku) for searches, references and
  inventories: at most 3 in parallel, read-only.
- Do a single lookup yourself. Delegating it costs more.
- Verify any finding you act on by reading the file.

## 4. Implement
- Test first when behaviour changes. Run the tests after each step.
- After 2 failed attempts at the same problem, stop and consult
  `advisor`. After a 3rd failure, ask the user.

## 5. Review (size M and L, and any code change)
- Call `orchestrator_capabilities`, then `delegate_task` to Codex,
  read-only, with: goal, diff, acceptance criteria, test output.
- One round. Fix valid findings, rerun the tests, and explain any
  finding you reject.

## 6. Deliver
- Push to your own branch and open a draft PR with: change, test
  results, review findings and how each was resolved.
- Put the PR link at the start of your final reply (the user is notified
  through the T3 Code mobile app).
- Update `projects/prueba/status.md` in `/home/t3/second-brain`, following
  that repo's `AGENTS.md`: `git pull --rebase` first, keep the full
  frontmatter (including `next_step`), then commit and push to its `main`.
  Delivery is complete when that push succeeds.
- Never merge into main, deploy or touch secrets.

## Delegation brief
Every delegation states: goal, files, acceptance criteria and the
answer format. No chat history.

## Quota
If any quota runs out, wait and resume. Never switch implementer.

## This repository
Public repo: invented sample data only. Run tests with
`python3 -m unittest discover -s tests`.
