import json, os, urllib.request, urllib.error, base64, time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "files")
os.makedirs(OUT, exist_ok=True)
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

FILES = {
    "tstack": ["sync.py", "restore.py", "bootstrap.ps1", "README.md", "pytest.ini"],
    "freecad-blender": ["AGENTS.md", "activeContext.md", "docs/index.html", "pyproject.toml", "lessons.md"],
    "reopt-pysam": ["docs/onsite_vs_offsite.md", "examples/README.md", "activeContext.md", "pyproject.toml"],
}
BRANCH = {"tstack": "main", "freecad-blender": "master", "reopt-pysam": "main"}

def fetch(repo, path):
    url = f"https://api.github.com/repos/tukucorp/{repo}/contents/{path}?ref={BRANCH[repo]}"
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "sq2-research")
    if TOKEN:
        req.add_header("Authorization", "Bearer " + TOKEN)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        return f"HTTP {e.code}", None
    if isinstance(data, list):
        return "dir", data
    content = data.get("content")
    if content:
        return "ok", base64.b64decode(content).decode("utf-8", "replace")
    return "no-content", None

for repo, paths in FILES.items():
    d = os.path.join(OUT, repo)
    os.makedirs(d, exist_ok=True)
    for p in paths:
        st, txt = fetch(repo, p)
        print(repo, p, st, len(txt) if txt else 0)
        if txt:
            safe = p.replace("/", "__")
            with open(os.path.join(d, safe), "w", encoding="utf-8") as f:
                f.write(txt if isinstance(txt, str) else json.dumps(txt, indent=2))
        time.sleep(0.3)
