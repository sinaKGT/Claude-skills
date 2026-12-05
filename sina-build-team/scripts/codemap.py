#!/usr/bin/env python3
"""Per-area outline maps of the committed tree (HEAD), for agent cold start.

codemap.py [--project-dir .] [--area name=path[,path]]... [--budget 5000]
Output (untracked): docs/agents/_codemap/{INDEX,<area>}.md, stamped with the HEAD SHA.
Extractor: tree-sitter-language-pack (UNTESTED, validated by self-test) -> universal-ctags (UNTESTED) -> regex.
Parsed symbols are cached by blob SHA in ~/.cache/codemap/, so only changed files are re-parsed.
Never installs anything. A venv at ~/.cache/codemap/venv is used if present.
"""
import argparse, collections, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

VERSION = "1"
OUT = "docs/agents/_codemap"
CACHE = Path.home() / ".cache" / "codemap"
LANGS = {".py": "python", ".js": "javascript", ".jsx": "javascript", ".mjs": "javascript", ".ts": "typescript",
         ".tsx": "tsx", ".go": "go", ".rs": "rust", ".java": "java", ".rb": "ruby", ".php": "php",
         ".c": "c", ".h": "c", ".cpp": "cpp", ".hpp": "cpp", ".cs": "csharp", ".swift": "swift",
         ".kt": "kotlin", ".sh": "bash"}
DEF = re.compile(
    r"^[ \t]{0,8}(?:export\s+(?:default\s+)?)?(?:pub(?:\([a-z]+\))?\s+)?(?:public\s+|private\s+|protected\s+|static\s+|abstract\s+|async\s+)*"
    r"(?:(?:def|class|function\*?|func(?:\s*\([^)]*\))?|fn|struct|enum|trait|interface|type)\s+([A-Za-z_]\w*)"
    r"|const\s+([A-Za-z_]\w*)\s*=\s*(?:async\s*)?(?:\([^)]*\)|[A-Za-z_]\w*)\s*=>)"
    r"|^([A-Za-z_]\w*)\s*\(\)\s*\{", re.M)


def git(root, *args, binary=False):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    if r.returncode:
        sys.exit(f"git {' '.join(args)}: {r.stderr.decode(errors='replace').strip()}")
    return r.stdout if binary else r.stdout.decode(errors="replace")


def by_regex(text, suffix):
    lines = text.splitlines()
    out = []
    for m in DEF.finditer(text):
        n = text.count("\n", 0, m.start()) + 1
        out.append([n, next(g for g in m.groups() if g), lines[n - 1].strip()[:120]])
    return out


def by_ctags(text, suffix):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / ("blob" + (".ts" if suffix == ".tsx" else suffix))
        f.write_text(text)
        r = subprocess.run(["ctags", "-o", "-", "--excmd=number", "--fields=+n", str(f)],
                           capture_output=True, text=True, timeout=30, check=True)
    lines, out = text.splitlines(), []
    for row in r.stdout.splitlines():
        cols = row.split("\t")
        if row.startswith("!") or len(cols) < 3:
            continue
        n = int(cols[2].split(";")[0])
        out.append([n, cols[0], lines[n - 1].strip()[:120]])
    return sorted(out)


def by_treesitter(text, suffix):
    from tree_sitter_language_pack import ProcessConfig, process
    result = process(text, ProcessConfig(language=LANGS[suffix], structure=True))
    get = lambda o, k: o.get(k) if isinstance(o, dict) else getattr(o, k, None)
    lines, out = text.splitlines(), []

    def walk(items, depth):
        for it in items or []:
            name, span = get(it, "name"), get(it, "span")
            if name and span is not None:
                n = get(span, "start_line") + 1
                out.append([n, name, ("  " * depth) + lines[n - 1].strip()[:120]])
            if depth < 2:
                walk(get(it, "children"), depth + 1)

    walk(get(result, "structure"), 0)
    return out


def pick_extractor():
    try:
        if any(s[1] == "probe" and s[0] == 1 for s in by_treesitter("def probe():\n    pass\n", ".py")):
            return "tree-sitter", by_treesitter
    except Exception:
        pass
    if shutil.which("ctags"):
        try:
            if any(s[1] == "probe" for s in by_ctags("def probe():\n    pass\n", ".py")):
                return "ctags", by_ctags
        except Exception:
            pass
    return "regex", by_regex


def main():
    venv = CACHE / "venv" / "bin" / "python"
    if venv.exists() and Path(sys.prefix) != venv.parent.parent:
        os.execv(str(venv), [str(venv), "-I", __file__, *sys.argv[1:]])
    ap = argparse.ArgumentParser()
    ap.add_argument("--project-dir", default=".")
    ap.add_argument("--area", action="append", default=[], help="name=path[,path]; default: top-level directories")
    ap.add_argument("--budget", type=int, default=5000, help="approx tokens per area map")
    a = ap.parse_args()

    root = Path(git(a.project_dir, "rev-parse", "--show-toplevel").strip())
    head = git(root, "rev-parse", "HEAD").strip()
    dirty = len([l for l in git(root, "status", "--porcelain").splitlines() if OUT not in l])
    files = {}
    for rec in git(root, "ls-tree", "-r", "-l", "-z", "HEAD").split("\0"):
        if not rec:
            continue
        meta, path = rec.split("\t", 1)
        mode, kind, sha, size = meta.split()
        if kind == "blob" and mode != "120000" and Path(path).suffix in LANGS and not path.startswith(OUT) \
                and int(size) < 400_000 and not path.endswith(".min.js"):
            files[path] = sha

    areas = {}
    for spec in a.area:
        name, _, paths = spec.partition("=")
        if not re.fullmatch(r"[\w-]+", name) or name == "INDEX" or not paths:
            sys.exit(f"bad --area {spec!r}")
        areas[name] = [p.strip("/") for p in paths.split(",")]
    if not areas:
        for p in files:
            top = p.split("/")[0] if "/" in p else "root"
            areas[re.sub(r"[^\w-]", "_", top)] = [top] if "/" in p else areas.get("root", []) + [p]

    name, extract = pick_extractor()
    CACHE.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE / f"{name}-v{VERSION}.json"
    try:
        cache = json.loads(cache_file.read_text())
    except (OSError, ValueError):
        cache = {}
    parsed, info = 0, {}
    for path, sha in files.items():
        suffix = Path(path).suffix
        key = sha + suffix
        if key not in cache:
            text = git(root, "cat-file", "blob", sha, binary=True).decode(errors="replace")
            try:
                syms, how = extract(text, suffix), name
            except Exception:
                syms, how = by_regex(text, suffix), "regex"
            entry = {"syms": syms, "ids": sorted(set(re.findall(r"[A-Za-z_]\w{3,}", text))), "how": how}
            cache[key] = entry
            parsed += 1
        info[path] = cache[key]
    tmp = cache_file.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(cache))
    tmp.replace(cache_file)

    # Rank: number of other files mentioning a name this file defines.
    users = collections.defaultdict(set)
    for path, e in info.items():
        for i in e["ids"]:
            users[i].add(path)
    score = {p: len(set().union(*(users.get(s[1], set()) for s in e["syms"])) - {p}) for p, e in info.items()}

    out = root / OUT
    out.mkdir(parents=True, exist_ok=True)
    ex = Path(git(root, "rev-parse", "--git-common-dir").strip())
    ex = (ex if ex.is_absolute() else root / ex) / "info" / "exclude"
    cur = ex.read_text() if ex.exists() else ""
    if f"{OUT}/" not in cur.splitlines():
        ex.parent.mkdir(parents=True, exist_ok=True)
        ex.write_text(cur + ("" if not cur or cur.endswith("\n") else "\n") + f"{OUT}/\n")

    stamp = f"commit: {head} | dirty: {dirty} | extractor: {name} v{VERSION} | generated: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}"
    index = ["# Codemap index", stamp, ""]
    for area, paths in sorted(areas.items()):
        members = [p for p in info if any(p == x or p.startswith(x + "/") or x == "." for x in paths)]
        members.sort(key=lambda p: (bool(re.search(r"(^|/)(tests?|conftest|__tests__)(/|\.|_)", p)), -score[p], p))
        body, rest, used = [], [], 0
        for p in members:
            block = f"## {p}\n" + "".join(f"{s[0]}: {s[2]}\n" for s in info[p]["syms"])
            if used + len(block) <= a.budget * 4:
                body.append(block)
                used += len(block)
            else:
                rest.append(p)
        text = f"# Codemap: {area}\n{stamp}\npaths: {', '.join(paths)}\n\n" + "\n".join(body)
        if rest:
            shown = rest[:80]
            text += "\n## Over budget (names only)\n" + "\n".join(shown) + "\n"
            if len(rest) > len(shown):
                text += f"...and {len(rest) - len(shown)} more; split this area\n"
        (out / f"{area}.md").write_text(text)
        index.append(f"- [{area}]({area}.md): {len(members)} files; top: {', '.join(members[:3]) or 'none'}")
    (out / "INDEX.md").write_text("\n".join(index) + "\n")
    fell_back = sum(1 for e in info.values() if e["how"] != name)
    print(f"{OUT}: {len(areas)} areas, {len(info)} files, {parsed} parsed, {len(info) - parsed} cached; "
          f"extractor={name}" + (f" ({fell_back} fell back to regex)" if fell_back else "") + f"; commit={head[:10]}; dirty={dirty}")


if __name__ == "__main__":
    main()
