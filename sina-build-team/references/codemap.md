# Codemap (cold-start outline)

Choice: outline = own script (`scripts/codemap.py`) on tree-sitter + tree-sitter-language-pack (MIT); references = Claude Code's native LSP tool; fallbacks = universal-ctags / ripgrep. Serena: not used.

## Behaviour
- Maps committed files at HEAD into `docs/agents/_codemap/INDEX.md` and `<area>.md`, each stamped `commit: <sha> | dirty: <n>`. Uncommitted edits are not in the map.
- Untracked (script adds it to `.git/info/exclude`): committing would conflict across worktrees and could never carry its own SHA. Each worktree generates its own.
- Incremental: symbols are cached by blob SHA, so only files that changed are re-parsed. To see what moved since an old map: `git diff --stat <old sha> HEAD -- <paths>`.
- Over-budget files are listed by name only; split an area that overflows.

## Setup (orchestration)
1. Agree area names and paths (usually one per builder remit).
2. Run, then check the summary line and open one area map:
   ```bash
   python3 <skill-dir>/scripts/codemap.py --area backend=backend --area frontend=frontend/src
   ```
3. Report which extractor ran.

## Untested: validate on first use
- **tree-sitter-language-pack path.** Never run. It needs a venv (`~/.cache/codemap/venv`) and fetches parsers from GitHub on first use. Installing and fetching need Sina's approval (check local-only rules); pin the version, pre-download parsers, compare a map against the source (including `.tsx`). The script self-tests it and otherwise falls back.
- **ctags path.** Never run. `.tsx` is parsed as TypeScript and may be partial.
- **Regex path** is what runs with neither installed: top-level and shallow definitions only.
- **LSP tool in the desktop app and subagents.** Unconfirmed. Needs a code-intelligence plugin and a language server on PATH (a config change: Sina's approval; no global installs where the project forbids them). Not available → ripgrep (`rg`, or `git grep`). Confirm "no references" with text search either way.

## Charter block (fill and insert)

```
Cold start: run `python3 <skill-dir>/scripts/codemap.py <--area flags>`; read docs/agents/_codemap/INDEX.md and <your area>.md only, not the tree.
Refresh: rerun if the map's commit differs from `git rev-parse HEAD`.
Lookups: LSP tool if it works here, else rg / git grep. Read in full only files you will edit (advisors and reviewers: files under review).
```
