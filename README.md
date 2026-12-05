# Sina's Claude Code skills

User-level skills for Claude Code. Clone this repo straight into `~/.claude/skills` on any
machine and the skills load automatically (invoke with `/<skill-name>`).

```bash
git clone https://github.com/sinaKGT/Claude-skills ~/.claude/skills
```

## Skills

| Skill | What it does |
|---|---|
| `sina-build-team` | Stands up a multi-session Claude Code "team" for a project: Q&A setup gate, one worktree session per role, hub-and-spoke comms, decision tiers, gated git workflow, on-disk agent charters, a codemap cold-start step, and a local team dashboard. |
| `grill-me` | Relentlessly stress-tests a plan, decision, or idea. Delegates to `grilling`. |
| `grilling` | General round-by-round interviewer that resolves a decision tree and asks only the open decisions. |

`sina-build-team` depends on `grill-me` + `grilling` (it invokes them for its setup gate and the
per-member standards Q&A), so keep all three together.

### Runtime tools for the `codemap` step

The `codemap` cold-start orientation step uses, when present: `python3`, `ripgrep`,
`universal-ctags`, and the `tree-sitter-language-pack` (pip, project-local). None are needed to
install the skills themselves; the step falls back to a regex scan when they are absent.

## Attribution

`grill-me` and `grilling` are vendored from [github.com/mattpocock/skills](https://github.com/mattpocock/skills)
under the MIT License (see each skill's `LICENSE`/`NOTICE`). All other skills are by Sina Khoshgoftar.
