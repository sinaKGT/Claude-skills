#!/usr/bin/env python3
"""Scaffold the local team dashboard into a project. Idempotent: existing files are never overwritten.

scaffold.py --project-dir DIR --name "Project" --team team.json [--port N] [--dry-run]
team.json: [{"name","role","model","branch","status","current"?}, ...] including "orchestration".
Re-running with new members appends them to an existing team-state.json.
"""
import argparse, datetime, json, re, shutil, socket, subprocess, sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets" / "dashboard"
REL = "infra/ops/dashboard"


def free_port(taken, start=8787):
    for port in range(start, start + 200):
        if port in taken:
            continue
        with socket.socket() as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                pass
    sys.exit("no free port found")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project-dir", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--team", required=True)
    ap.add_argument("--port", type=int)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    root = Path(a.project_dir).resolve()
    dash = root / REL
    team = json.loads(Path(a.team).read_text())
    log = []

    # Parse launch.json before writing anything, so a bad file leaves the project untouched.
    launch_path = root / ".claude" / "launch.json"
    launch = {"version": "0.0.1", "configurations": []}
    if launch_path.exists():
        try:
            launch = json.loads(launch_path.read_text())
        except json.JSONDecodeError as e:
            sys.exit(f"{launch_path} is not plain JSON ({e}); add the team-dashboard entry by hand")
    configs = launch.setdefault("configurations", [])
    entry = next((c for c in configs if c.get("name") == "team-dashboard"), None)

    taken = {c.get("port") for c in configs}
    port = a.port or (entry or {}).get("port")
    if not port and (dash / "serve.sh").exists():
        m = re.search(r"\$\{1:-(\d+)\}", (dash / "serve.sh").read_text())
        port = int(m.group(1)) if m else None
    port = port or free_port(taken)

    words = re.findall(r"[A-Z]?[a-z0-9]+|[A-Z]+(?![a-z])", a.name) or ["T"]
    logo = "".join(w[0] for w in words[:2]).upper()
    safe_name = a.name.replace("&", "and").replace("<", "").replace(">", "")
    subs = {"__PROJECT_NAME__": safe_name, "__LOGO__": logo, "__PORT__": str(port)}

    def write(path, text, verb):
        log.append(f"{verb} {path.relative_to(root)}")
        if not a.dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)

    for f in ("index.html", "serve.sh", "README.md"):
        dst = dash / f
        if dst.exists():
            log.append(f"keep {REL}/{f}")
            continue
        text = (ASSETS / f).read_text()
        for k, v in subs.items():
            text = text.replace(k, v)
        write(dst, text, "create")
        if f == "serve.sh" and not a.dry_run:
            dst.chmod(0o755)

    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    state_path = dash / "team-state.json"
    if state_path.exists():
        state = json.loads(state_path.read_text())
        have = {m["name"] for m in state.get("team", [])}
        new = [m for m in team if m["name"] not in have]
        if new:
            state.setdefault("team", []).extend(new)
            state["updated"] = now
            write(state_path, json.dumps(state, indent=2) + "\n", "add " + ",".join(m["name"] for m in new) + " to")
        else:
            log.append(f"keep {REL}/team-state.json")
    else:
        write(state_path, json.dumps({"updated": now, "team": team, "tasks": []}, indent=2) + "\n", "create")

    if entry:
        log.append("keep .claude/launch.json (team-dashboard present)")
    else:
        configs.append({"name": "team-dashboard", "runtimeExecutable": "python3",
                        "runtimeArgs": ["-m", "http.server", str(port), "--bind", "127.0.0.1", "--directory", REL],
                        "port": port})
        write(launch_path, json.dumps(launch, indent=2) + "\n", "update" if launch_path.exists() else "create")

    # Per-worktree identity and runtime state: ignore repo-wide without touching tracked files.
    # team-state.json changes on every assignment; tracked, it would keep trunk dirty.
    r = subprocess.run(["git", "-C", str(root), "rev-parse", "--git-common-dir"], capture_output=True, text=True)
    if r.returncode == 0:
        common = Path(r.stdout.strip())
        common = common if common.is_absolute() else root / common
        ex = common / "info" / "exclude"
        cur = ex.read_text() if ex.exists() else ""
        add = [x for x in ("AGENT.md", f"{REL}/team-state.json") if x not in cur.splitlines()]
        if add:
            log.append("ignore " + ", ".join(add) + " via .git/info/exclude")
            if not a.dry_run:
                ex.parent.mkdir(parents=True, exist_ok=True)
                ex.write_text(cur + ("" if not cur or cur.endswith("\n") else "\n") + "".join(x + "\n" for x in add))
    else:
        log.append("WARNING not a git repository: AGENT.md and team-state.json not ignored")

    print("\n".join(log))
    print(f"port={port} url=http://localhost:{port}" + (" (dry run)" if a.dry_run else ""))


if __name__ == "__main__":
    main()
