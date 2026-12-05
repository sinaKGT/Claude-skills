# Grill dependency and per-member standards

## Dependency

Skills `grilling` (the interview) and `grill-me` (user-typed `/grill-me`, delegates to `grilling`) in `~/.claude/skills/`. Source: github.com/mattpocock/skills, `skills/productivity/`, MIT. `grill-me` is not model-invocable: Claude calls `grilling` directly. This comes from its upstream `disable-model-invocation: true`, which skill-creator's validator rejects as unknown; the key is intentional, do not remove it.

**Preflight:** check both `~/.claude/skills/{grill-me,grilling}/SKILL.md`. If missing, tell Sina and offer to install. On yes (a download: name files and source first): fetch `grill-me/SKILL.md`, `grill-me/agents/openai.yaml`, `grilling/SKILL.md` and the repo `LICENSE`, read them, copy unmodified, add `LICENSE` and a `NOTICE` crediting the source to each dir. On no: say grilling is unavailable and ask whether to continue with AskUserQuestion rounds instead; do not continue silently.

## When to use which

- **AskUserQuestion:** structured choices with known options (roles, models, yes/no).
- **`grilling`:** open-ended decisions with dependent branches: an unclear setup design tree, and missing standards.
- **Routing:** only orchestration grills Sina, consolidating member questions. Members never grill Sina; they may use `grilling` on their own plan, or with orchestration as stand-in (questions sent to orchestration, Tier rules apply).

## Areas

| role | `<area>` | resolve |
|---|---|---|
| `design` | design | design system, tokens, components, accessibility, approval flow |
| `frontend-dev` | frontend | code conventions, state, component use, test expectations (design tokens come from design) |
| `software-engineer`, else `backend-dev` | architecture | conventions, module boundaries, pre-write and pre-merge checks |
| `sec-access` | security | threat model, ACL rules, required leak tests |
| `qa-test` | testing | strategy, levels, coverage bars, gate commands |
| `infra-devops` | infra | deploy and runtime standards, environments, rollback |
| `docs` | docs | doc set, structure, conventions |

`research` and custom roles: only if Sina wants standards for them. An absent role's area still applies to whoever covers it.

## Procedure (orchestration)

1. Per selected role, search for existing standards (`CLAUDE.md`, `docs/`, ADRs, lint/CI config). Found → point to it; do not restate or rewrite. Partial → grill only the gaps.
2. Absent → invoke `grilling` once, covering all missing areas as one design tree, shared decisions first; recommend an answer for each. Facts come from the repo, not from Sina.
3. Sina confirms the shared understanding (grilling persists nothing; confirmation is the Tier-1 approval of these standards).
4. Record: short standards go in the charter's `## Standards`; longer than about 15 lines → `docs/standards/<area>.md` with a pointer in the charter. Only what was decided; unresolved items are listed as open.
5. Deferred by Sina → write `Not yet resolved: escalate before relying on a standard.` and report it as pending.

Records go through the same gate as charters. Later changes to a standard: orchestration resolves them with Sina (Tier 1) and edits the file.

## `docs/standards/<area>.md`

```markdown
# Standards: <area>
Owner: `<role>`. Confirmed by Sina: <date>.
## Rules
- <checkable rule>
## Pre-write / pre-merge checks
- <check or command>
## Open
- <undecided item, or none>
```
