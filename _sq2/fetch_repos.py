import json, os, sys, urllib.request, urllib.error, base64, time

REPOS = ["tstack", "freecad-blender", "reopt-pysam"]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw")
os.makedirs(OUT, exist_ok=True)

TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

def get(url):
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "sq2-research")
    if TOKEN:
        req.add_header("Authorization", "Bearer " + TOKEN)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()

def save(name, status, body):
    path = os.path.join(OUT, name)
    with open(path, "wb") as f:
        f.write(body)
    try:
        data = json.loads(body)
    except Exception:
        data = None
    return status, data

summary = {}
for repo in REPOS:
    base = f"https://api.github.com/repos/tukucorp/{repo}"
    calls = {
        "meta.json": base,
        "readme.json": base + "/readme",
        "tree.json": base + "/git/trees/HEAD?recursive=1",
        "languages.json": base + "/languages",
        "commits.json": base + "/commits?per_page=10",
    }
    summary[repo] = {}
    for fname, url in calls.items():
        st, hdr, body = get(url)
        st2, data = save(f"{repo}__{fname}", st, body)
        brief = None
        if data is not None:
            if fname == "meta.json":
                brief = {k: data.get(k) for k in ["full_name","description","homepage","language","size","stargazers_count","forks_count","created_at","updated_at","pushed_at","default_branch","archived","topics","license"]}
            elif fname == "commits.json" and isinstance(data, list):
                brief = [{k: c["commit"][k] for k in ["author","message"]} for c in data[:3]]
            elif fname == "languages.json":
                brief = data
            elif fname == "tree.json" and isinstance(data, dict):
                brief = {"truncated": data.get("truncated"), "count": len(data.get("tree", []))}
        summary[repo][fname] = {"status": st2, "brief": brief}
        print(repo, fname, st2)
        time.sleep(0.4)

for repo, calls in summary.items():
    ok = sum(1 for v in calls.values() if v["status"] == 200)
    print(f"{repo}: {ok}/{len(calls)} calls returned 200")
