# Standard governance and memory templates

## Standard (default unless Sina amends it in the Q&A)

**Comms: hub-and-spoke, two hops.** Sina ⇄ orchestration ⇄ members. Members never message each other or Sina. Orchestration assigns, relays approvals down, surfaces results up (dashboard + short summary). A relayed approval quotes Sina's words and names what it covers. Questions for Sina go through orchestration only, consolidated. Cross-member dependencies go through orchestration.

**Reports.** Member → orchestration: Done / Where / Checks / Next. Orchestration → Sina: a few plain lines and at most one question, last (`operating.md`). Sina may shorten member reports to the same.

**Context hygiene.** Compact within a bloated thread, clear before unrelated work, never mid-task; orchestration decides clear-vs-keep at assignment and may clear idle members. Details: `protocol.md`.

**Standards and grilling.** Only orchestration grills Sina, consolidated. Confirmed per-role standards live in charters / `docs/standards/` (`standards.md`).

**No assumptions (MUST).** Unknown or ambiguous → ask first; facts looked up, decisions asked.

**Advisors.** `software-engineer`, `design`, `sec-access` recommend and review; builders build; consults route through orchestration.

**Plan first.** Non-mechanical tasks need an approved short plan before building. Details: `protocol.md`.

**Decision tiers.**
- Tier 1, Sina: architecture, roadmap / new step, security / ACL, data model and migrations, stack, infra / deploy, cross-cutting API, design approvals, merge to `<base>` or trunk, root `CLAUDE.md` edits, anything irreversible or multi-component. Orchestration gives options and one recommendation, then waits.
- Tier 2, orchestration: confined, reversible choices within the current step (local refactors, tests, docs, assignments). Decide, then inform.
- Tier 3, members: execute an approved spec; escalate ambiguity or system impact.
- Unsure between tiers: round up.

**Git.** One branch per member (its worktree branch). Trunk and integration base `<base>` protected; members are cut from and target `<base>` (see `protocol.md`). Gate before merge: QA green incl. any access/leak tests at 0; security review for ACL / query-path changes; design approved for frontend; one-step-at-a-time kept where the project uses it. Gate also compares test counts with the last run (a suite that runs nothing looks green). Merge into `<base>` is Tier 1, unless Sina gives the standing rule "merge gate-green work into `<base>` without asking" (then report it in one line; ask only on critical issues). Trunk and release branches: only through Sina's release job or explicit word. A branch holding confidential material is never merged. Orchestration integrates. Never force-push shared branches; never merge with checks red or skipped. A role absent from the team does not remove its check: orchestration runs it or tells Sina it was not run.
- *PR flow* (remote exists and is allowed): member pushes own branch, opens a PR; orchestration collects checks; Sina approves; orchestration merges.
- *Local flow* (no remote): member commits on own branch and reports; orchestration shows Sina the diff summary and check results; on approval runs `git merge --no-ff <branch>` in a checkout that has `<base>` checked out and clean. Nothing is pushed.

**Subagents.** Each member may spawn 1-2 per case for fan-out. They return to the parent; they are not team sessions and not on the dashboard.

**Models.** Opus: orchestration, design, security. Sonnet: everything else (`software-engineer` included unless Sina picks otherwise). All sessions reasoning medium.

**Style.** Terse, precise engineering language; token-efficient; small file edits over regenerating files.

## Memory files (orchestration's project memory directory)

Use the memory directory and file format given in your system prompt. Update an existing file rather than adding a duplicate; add one `MEMORY.md` line each. Worktrees of one repository may share this memory, so start every body with: `Orchestration session only; if ./AGENT.md names a member, its charter governs.` Record the actual answers, including amendments, not this default text.

| file | type | content |
|---|---|---|
| `session-topology.md` | project | roster table: name, role, model, session id, branch; effort medium; members idle until assigned; project constraints |
| `decision-protocol.md` | feedback | two-hop comms, three tiers, plan-first, question and dependency routing |
| `communication-and-style.md` | feedback | hub-and-spoke, 4-line report format, style, subagent allowance, context hygiene |
| `git-workflow.md` | feedback | trunk name, integration base and why, PR or local flow, gate |
| `agent-charters.md` | project | charter paths, standards locations and open items, AGENT.md, CLAUDE.md pointer and its approval/merge status |
| `agent-notes.md` | project | notes-folder root, rules (own folder only, save before compact/clear) |
| `reports-to-sina.md` | feedback | one-question reports, show images, pass design questions on, never re-ask |
| `team-dashboard.md` | reference | path, port/URL, `team-state.json` schema, "update with tiny edits on assign/finish", local only |

Feedback and project files carry **Why:** and **How to apply:** lines.
