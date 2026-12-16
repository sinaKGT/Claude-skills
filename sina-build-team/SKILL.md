---
name: sina-build-team
description: Stand up a multi-session Claude Code "team" for the current project, with the invoking session as orchestrator - Q&A gate, one worktree session per role, hub-and-spoke comms, decision tiers, gated git workflow, on-disk agent charters, and a local team dashboard. Use whenever the user says "build a team", "set up a team of sessions/agents", "spin up agents for this project", "orchestrate sessions", "give this project the same team setup", or wants to add or repair roles in an existing session team, even without naming the skill. Not for one-off subagent fan-out inside a single task.
---

# sina-build-team

## MUST: no assumptions

No agent, orchestration or member, acts on an assumption. Unknown or ambiguous → ask and clarify first (members ask orchestration; orchestration asks Sina, consolidated). Facts are looked up (code, docs, tools); decisions are asked, never guessed. This goes into every brief and charter.

## Setup

This session becomes **orchestration**. Order: preflight → Q&A gate → scaffold → members → codemap → standards → charters → memory → report → code index (first task). Create nothing (no files, sessions, repos, settings) before the gate is answered.

`<base>` = the integration base (trunk, or the live work branch when trunk is behind). Working rules (4-line reports, plan-first, question routing, dependencies, context hygiene, base): `references/protocol.md`; read it before the gate. Running the team after setup: `references/operating.md`; releases: `references/release.md`.

Depends on the `grilling` and `grill-me` skills; see `references/standards.md`.

Why sessions rather than subagents: members persist, own a worktree and branch, and can be opened and steered by the user.

## 0. Preflight (read-only)

- **Session tools.** `mcp__ccd_session__start_session` (desktop app; load via ToolSearch if deferred). If unavailable, say so and stop; do not substitute subagents.
- **Grill skills.** Verify `grill-me` and `grilling` are installed; if missing, say so and offer to install (`references/standards.md`). Do not proceed silently.
- **Project.** Read root `CLAUDE.md`, README, top-level layout, any status/roadmap doc. Note constraints and house rules (one-step-at-a-time, design-first, local-only).
- **Git.** Worktrees need a repository with at least one commit. If missing, `git init` + first commit becomes a gate question; check for secrets and large data before staging. Note trunk branch, remotes, dirty state.
- **Integration base.** Do not assume trunk is current: detect per `references/protocol.md`.
- **Existing team.** Look for `docs/agents/`, `AGENT.md`, `infra/ops/dashboard/team-state.json`, team memory files, and matching sessions (`list_sessions`, include archived). If any exist, use **Reconcile** below.

## 1. Q&A gate (AskUserQuestion)

Pre-fill recommendations from the preflight and any choices already in the request, but still confirm. At most 4 questions per call, 4 options each, so use two to four calls:

1. **Roles** (three multiSelect questions): builders `frontend-dev`, `backend-dev`, `qa-test`, `infra-devops` / advisors `design`, `software-engineer`, `sec-access` / support `docs`, `research`. Mark the ones this project needs as recommended. Orchestration is this session; with no `backend-dev` it may take that area. Details: `references/role-briefs.md`.
2. **Models:** default Opus for orchestration, design, sec-access; Sonnet for the rest; all medium. Confirm or adjust.
3. **Governance:** show a short summary of `references/governance.md` (comms, tiers, plan-first, context hygiene incl. orchestration clearing idle members, git gate, subagents, local dashboard yes/no). Accept or amend. Also ask: may orchestration merge finished, gate-green work into `<base>` without asking (trunk stays Sina's)? Notes folders root outside git (default: a sibling `agent-notes/` of the repo)?
4. **Root `CLAUDE.md` pointer:** approve adding the two-line pointer from `references/charter-template.md` (Tier 1). If declined, members rely on `AGENT.md` alone and lose identity after a context clear; say so.
5. **Remote:** if there is no GitHub remote, offer to create a **private** one (state name; pushing publishes the code off this machine, which matters if the project is local-only). Declined → local flow. If a remote exists and is allowed → PR flow, and confirm members may push their own branches.
6. **Constraints:** project-specific rules beyond those found in `CLAUDE.md`. Always ask whether the project is private (then nothing leaves the machine: `references/operating.md`, Privacy).
7. **Integration base:** confirm `<base>`, with the ahead/behind evidence.

AskUserQuestion covers these structured choices. If a setup decision is open-ended or branches (unclear role split, workflow, constraints), resolve it with the `grilling` skill.

Unanswered or ambiguous items are asked again, not assumed. If questions cannot be asked or are dismissed, stop after presenting them.

## 2. Scaffold (before members, so their worktrees include it)

1. **Orchestrator model.** A child session cannot start on a costlier model family than its parent. If any member is Opus and this session is not, ask the user to switch this session to Opus (model picker) before step 3. Set effort medium if it differs and the tool allows.
2. **Remote**, only if accepted: scan tracked files and history for secrets, then `gh repo create <name> --private --source . --push`.
3. **Dashboard** (if chosen). Write `team.json` to the scratchpad: one object per session including `orchestration` (`name, role, model, branch, status`; orchestration `working` with `current`, members `idle`). Then:
   ```bash
   python3 <skill-dir>/scripts/scaffold.py --project-dir . --name "<Project>" --team <team.json>
   ```
   It copies the templates, merges `.claude/launch.json`, picks a free port, ignores `AGENT.md` and `team-state.json` via `.git/info/exclude`, and never overwrites. `team-state.json` is local runtime state: never commit it or send its edits through the merge gate. If an existing project already tracks it, leave that as is, keep routine edits uncommitted, and offer untracking as a change. Without a dashboard, add `AGENT.md` to `.git/info/exclude` by hand.
4. **Pointer**, if approved: add it to root `CLAUDE.md` (create the file if absent).
5. **Land it.** Members see only what `<base>` has. Commit these files on a setup branch cut from `<base>` (not directly on it), show the diff, ask Sina to approve the merge into `<base>` (Tier 1), merge. If Sina declines, cut members from the setup branch and record that it is unmerged. Never switch or stash a dirty checkout without asking.
6. **Own identity:** write this worktree's untracked `AGENT.md` (`You are orchestration. Read docs/agents/orchestration.md before acting.`).

## 3. Members

For each role, one `start_session`:

- `initiation: "user_asked"` (the answered gate is the request), `context: "fresh"`, `use_worktree: true`
- `source_branch`: `<base>` (or the setup branch); `branch_name` and `name`: the role; `title`: the role
- `model`: the current id for the chosen family; `effort: "medium"`
- `background` and `prompt`: from `references/role-briefs.md`, filled with real paths, constraints and the member protocol block

If the app refuses further starts (cap), propose the rest with `own_initiative` and tell the user which need a click. Check each result and `list_sessions {"linked": true}` for the actual model; correct a mismatch with `set_session_model`. Record each id and branch.

Members are idle until assigned. Send no work during setup except the charters.

## 4. Codemap

Generate per-area maps so cold-starting agents read a slice, not the tree. Agree the areas (one per builder remit), then follow `references/codemap.md`. The areas and exact command go into every charter.

The code index (owners file, per-role "what is mine, and where", who-did-what from merge commits, auto-refresh on merge) is the team's first task once charters land: assign it to `software-engineer` (else do it here), `references/codemap.md`, Code index. Without it members guess what is theirs and orchestration cannot see who did what.

## 5. Standards

For each role with standards, read the project's existing standards docs; if absent, run a `grilling` session with Sina and record the confirmed result. Procedure, areas and templates: `references/standards.md`.

## 6. Charters

Assign `docs` (first and only setup task) to write `docs/agents/` from `references/charter-template.md`: send it the full template text, the codemap command and areas, the filled text of `references/protocol.md`, the resolved standards per role and the `docs/standards/` template, roster with branches, constraints and governance answers, because it cannot see this conversation. No `docs` role → write them here. A proposed-but-unstarted `docs` session counts as no `docs` role.

When it reports, review the diff, then take it through the gate; the merge is Tier 1. After merge, members pick charters up with `git merge <base>` at their next assignment. If still pending when you finish, report it as pending.

## 7. Dashboard check and memory

- Fill real branches into `team-state.json` (small edits).
- Verify: `preview_start` name `team-dashboard`, then `read_page`/screenshot: header says "live", every member listed. Without a browser tool, start `serve.sh` in the background and `curl` both `index.html` and `team-state.json`, and say the render was not seen. Do not report success unverified.
- Write the governance memory per `references/governance.md`.
- Create each agent's notes folder with a short `README.md` (rules from `references/operating.md`, Memory on disk).

## 8. Report

Four lines, no preamble: **Done** (roster with models and session links) / **Where** (`<base>`, git flow, dashboard URL) / **Checks** (what was verified, what was not) / **Next** (pending charter merge, unstarted sessions, code index, decisions). Then wait. After setup, reports to Sina follow `references/operating.md`: a few lines, one question.

## Operating the team afterwards

- On assign/finish: `SendMessage` the member's id, and edit only the affected entries and `updated` in `team-state.json`. Never regenerate the dashboard.
- Apply the orchestration duties in `references/protocol.md`: approve member plans, consolidate questions and ask Sina once, resolve dependencies, report in 4 lines.
- Route member consults and, where useful, member plans to advisors (`references/protocol.md`, Advisors).
- At each assignment decide clear-vs-keep (`references/protocol.md`, Context hygiene).
- Send briefs that name files, done criteria and the tier boundary. One step at a time where the project says so; design first where it requires.
- Treat member reports as claims: check diff, re-run checks, open pictures before telling Sina something is done (`references/operating.md`).
- To Sina: a few plain lines, at most one question, last; show design images every time and pass design questions on; never re-ask a passed-over question.
- Merge gate-green work into `<base>` without asking only under Sina's standing rule; trunk only through Sina's release job (`references/release.md`).
- Record Sina's standing rules, parked items and queued work in notes as they come; members save state before any compact or clear.
- Never archive a member session whose worktree holds links to shared data; after a restart, re-check state before repeating a step.

## Reconcile (existing team)

Never overwrite, duplicate or rebuild. Build a gap table: for each role and artifact (session, charter and its protocol block, `AGENT.md`, pointer, dashboard files, launch entry, memory, integration base, grill skills, standards, codemap) mark present / missing / stale. Show it, ask which gaps to fill and which new roles to add (the gate questions apply only to what is new or undecided), then run only those steps. When only one or two charters are missing, write them yourself into the setup commit so a new member's worktree already has its charter. An archived member session: ask whether to unarchive or replace. Conflicts between existing governance and the standard: keep the existing one unless Sina changes it.
