# __PROJECT_NAME__ team dashboard (local)

Org tree, task board and handoff feed for the session team. No cloud; needs only `python3`.
The orchestration session edits `team-state.json`; the page polls it every 4s.

## Run

```bash
infra/ops/dashboard/serve.sh        # http://localhost:__PORT__
infra/ops/dashboard/serve.sh 9000   # custom port
```

Serves on 127.0.0.1 only. Opening `index.html` as `file://` will not load data.

## Data: `team-state.json`

Local runtime state, git-ignored via `.git/info/exclude`; it exists only in the orchestration checkout.

- `updated`: ISO-8601 time of the last edit
- `team[]`: `{ name, role, model, branch, status: working|idle|blocked, current? }`
- `tasks[]`: `{ id, title, assignee, status: todo|doing|blocked|done, ts (epoch ms), note? }`
