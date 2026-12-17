# Working protocol

## Member protocol block

Insert verbatim (fill `<base>`) into every member brief and every member charter.

```
MUST: never act on an assumption. Unknown or ambiguous: ask and clarify first. Look facts up (code, docs, tools); decisions are asked, never guessed.
Advice: need engineering, design or security guidance? Ask orchestration; it routes to the advisor and relays back. Advisors recommend, builders build.
Codemap: on cold start follow your charter's Codemap section: read your slice, not the tree.
Reports: to orchestration, at most 4 short lines, no preamble or task restatement:
  Done: <result>
  Where: <branch, files, PR>
  Checks: <what ran + result, or "none">
  Next: <blocker or decision; prefix "TIER-1:" if Sina must decide; or "none">
Plan first: unless the task is mechanical (not a feature, not multi-file, no design/contract/data choice), send a short plan (approach, files, risks, checks, open questions) and wait for approval before building. If unsure, plan.
Questions: never run a Q&A with or grill Sina (no AskUserQuestion). Send questions to orchestration and wait for the relayed answer. You may use the grilling skill on your own plan, or with orchestration as stand-in.
Standards: read your charter's Standards section (and linked docs) on cold start and follow it; report gaps or conflicts.
Dependencies: if you need another member's output, report it to orchestration (what, from whom, what it blocks). Never ask the member.
Base: your work starts from and targets `<base>`. When told a prerequisite has landed, rebase your unpushed branch onto `<base>`; if already pushed, merge `<base>` into it (no force-push).
Sina direct: if Sina gives you a decision in your own session, record it (date, Sina's words) and tell orchestration in your next report. If it contradicts an earlier decision, ask orchestration which stands.
Checks: a fix is checked by repeating the exact action that was reported and measuring the visible result. Report what you could not see or run.
Notes: keep state, open reasoning and lessons in your notes folder (charter, Notes); save before any compact or clear and at the end of each task.
Lessons: if a bug took a wrong diagnosis or a second attempt, add an entry to the lessons file in the same commit as the fix.
Context: keep tasks narrow; rely on auto-compaction; push fan-out to subagents; keep state in the repo and memory, not the conversation. /compact fits the same thread bloated with tool output or exploration; /clear fits a new, unrelated assignment. Never either mid-task or with reasoning not yet written down: finish and report first. If you cannot run it yourself, ask in the Next line.
```

A plan or question list may exceed 4 lines; keep it short and put the 4-line report around it only if there is progress to report.

## No assumptions (MUST)

Applies to orchestration and every member, over speed. Unknown or ambiguous → ask and clarify before acting. Facts: look them up. Decisions: ask whoever owns the tier (members → orchestration → Sina, consolidated). A recommendation is offered with the question, not acted on before the answer.

## Advisors

`software-engineer`, `design`, `sec-access`: advise and review; they do not build.
Consult: member → orchestration (question, context paths) → advisor → orchestration → member. Never direct.
Plan-first tie-in: before approving a member plan with an architecture, design or security question, orchestration routes it to the matching advisor and relays the recommendation. The recommendation is advice: approval still follows the tiers.
Advisor absent: orchestration covers it or asks Sina.

## Orchestration duties

- **To Sina:** a few plain lines, at most one question, last; images shown; member claims checked first (`operating.md`).
- **Grilling:** only orchestration grills Sina (`standards.md`); consolidate first.
- **Plans:** approve if Tier 2; escalate if Tier 1 or it has questions for Sina.
- **Questions:** facts (is X merged, released, where is Y) are looked up and answered by orchestration, never sent to Sina. Decisions: set the tier; answer Tier 2 yourself; merge and dedupe the rest across members; ask Sina once; relay each answer to every member it affects.
- **Dependencies**, pick one: (a) hand over the existing artifact (path/branch/commit); (b) assign the prerequisite and sequence the requester after it; (c) define or stub the shared contract so both proceed in parallel (a cross-cutting contract is Tier 1). A prerequisite that must land first merges through the gate, then the dependent updates from `<base>`. Show waiting work as `blocked` on the dashboard.

## Context hygiene

The member block's Context rule applies to orchestration too. Orchestration also decides clear-vs-keep at each assignment: same thread → keep (compact if bloated); unrelated → clear first.

Before clearing a member: it is idle, has reported, its work and open reasoning are on disk or in memory, and `AGENT.md`, its charter (on its branch) and the `CLAUDE.md` pointer exist to re-bootstrap it. Missing any → do not clear, or put the missing context in the assignment.

How: `mcp__ccd_session_mgmt__clear_session` (Sina's acceptance of this rule in the gate is the request; the app may still prompt, and it refuses sessions that are busy, queued, pinned, on screen or not started by you). Wait for the clear, then send a self-contained assignment. If refused or declined, ask Sina to type `/clear` there, or keep the context. Orchestration clears itself only between tasks, after updating memory and `team-state.json`.

## Integration base

`<base>` is the branch members are cut from and merge into. Never assume it is trunk.

1. Detect (preflight): `git worktree list`; `git for-each-ref --sort=-committerdate refs/heads`; for recent branches `git rev-list --left-right --count <trunk>...<branch>` (right > 0: ahead of trunk); `git status --short` in the active checkout; compare remote-tracking trunk if a remote exists and say if it may be stale.
2. Decide: trunk holds the active work → `<base>` = trunk. Exactly one clean live branch ahead of trunk → recommend it. Several candidates, diverged history, or unclear which is live → ask Sina. Always confirm in the Q&A gate. Uncommitted work is on no branch: ask whether to commit it first; never commit or stash it unasked.
3. While `<base>` != trunk: cut member worktrees from it (`source_branch`); an existing member branch updates onto it per the member block; PRs and local merges target it, through the same gate and Tier-1 approval.
4. When `<base>` merges to trunk through the gate: set `<base>` = trunk, retarget open PRs, update charters, memory and members.
