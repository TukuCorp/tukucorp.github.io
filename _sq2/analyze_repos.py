import json, os, base64, collections

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
OUT = os.path.join(HERE, "analysis")
os.makedirs(OUT, exist_ok=True)
REPOS = ["tstack", "freecad-blender", "reopt-pysam"]

def load(repo, name):
    p = os.path.join(RAW, f"{repo}__{name}.json")
    if not os.path.exists(p):
        return None
    with open(p, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except Exception:
            return None

for repo in REPOS:
    lines = [f"# {repo}", ""]
    meta = load(repo, "meta") or {}
    lines.append(f"full_name: {meta.get('full_name')}")
    lines.append(f"description: {meta.get('description')}")
    lines.append(f"homepage: {meta.get('homepage')}")
    lines.append(f"language: {meta.get('language')}  size_kb: {meta.get('size')}  branch: {meta.get('default_branch')}")
    lines.append(f"created: {meta.get('created_at')}  pushed: {meta.get('pushed_at')}  updated: {meta.get('updated_at')}")
    lines.append(f"stars: {meta.get('stargazers_count')}  forks: {meta.get('forks_count')}")
    langs = load(repo, "languages") or {}
    total = sum(langs.values()) or 1
    lines.append("")
    lines.append("## Languages")
    for k, v in sorted(langs.items(), key=lambda x: -x[1]):
        lines.append(f"{k}: {v} bytes ({100*v/total:.2f}%)")
    rd = load(repo, "readme")
    lines.append("")
    lines.append("## README")
    if rd and rd.get("content"):
        try:
            txt = base64.b64decode(rd["content"]).decode("utf-8", "replace")
        except Exception as e:
            txt = f"decode error {e}"
        lines.append(f"name: {rd.get('name')}  size: {rd.get('size')}")
        lines.append(txt)
    else:
        lines.append("NO README (API 404)")
    tree = (load(repo, "tree") or {}).get("tree", [])
    lines.append("")
    lines.append("## Tree summary")
    lines.append(f"entries: {len(tree)}")
    top = collections.Counter()
    ext = collections.Counter()
    for e in tree:
        p = e["path"]
        parts = p.split("/")
        top[parts[0] if len(parts) > 1 else "(root file)"] += 1
        if e["type"] == "blob":
            base = parts[-1]
            if "." in base:
                ext[base.rsplit(".", 1)[1].lower()] += 1
    for k, v in top.most_common(40):
        lines.append(f"top {k}: {v}")
    for k, v in ext.most_common(30):
        lines.append(f"ext .{k}: {v}")
    lines.append("")
    lines.append("## Root files")
    for e in tree:
        if "/" not in e["path"] and e["type"] == "blob":
            lines.append(f"{e['path']}  ({e.get('size', 0)} bytes)")
    lines.append("")
    lines.append("## Images / previews (png jpg jpeg gif svg webp mp4 pdf)")
    imgs = [e for e in tree if e["type"] == "blob" and e["path"].lower().rsplit(".",1)[-1] in ("png","jpg","jpeg","gif","svg","webp","mp4","pdf")]
    lines.append(f"count: {len(imgs)}")
    for e in imgs[:120]:
        lines.append(f"{e['path']}  ({e.get('size', 0)} bytes)")
    lines.append("")
    lines.append("## HTML files")
    htmls = [e for e in tree if e["type"] == "blob" and e["path"].lower().endswith(".html")]
    lines.append(f"count: {len(htmls)}")
    for e in htmls[:80]:
        lines.append(f"{e['path']}  ({e.get('size', 0)} bytes)")
    commits = load(repo, "commits") or []
    lines.append("")
    lines.append("## Commits (first page)")
    for c in commits:
        cm = c["commit"]
        lines.append(f"{cm['author']['date']}  {cm['message'].splitlines()[0]}")
    with open(os.path.join(OUT, f"{repo}.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(repo, "written", len(lines), "lines")
