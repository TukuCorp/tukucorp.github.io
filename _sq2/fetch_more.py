import json, os, urllib.request, urllib.error, base64, time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "files")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
WANT = [
    ("freecad-blender", "master", "designs/contractor-as-drawn.json"),
    ("freecad-blender", "master", "spec/examples/tubehouse-mini.json"),
]
for repo, branch, path in WANT:
    url = f"https://api.github.com/repos/tukucorp/{repo}/contents/{path}?ref={branch}"
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "sq2-research")
    if TOKEN:
        req.add_header("Authorization", "Bearer " + TOKEN)
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    txt = base64.b64decode(data["content"]).decode("utf-8", "replace")
    d = os.path.join(OUT, repo)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, path.replace("/", "__")), "w", encoding="utf-8") as f:
        f.write(txt)
    print(repo, path, len(txt))
    time.sleep(0.3)

# summarize design
p = os.path.join(OUT, "freecad-blender", "designs__contractor-as-drawn.json")
with open(p, "r", encoding="utf-8") as f:
    des = json.load(f)
print("\nTOP KEYS", list(des.keys()))
for k, v in des.items():
    if isinstance(v, (str, int, float, bool)) or v is None:
        print(k, "=", v)
    elif isinstance(v, list):
        print(k, "= list len", len(v))
    elif isinstance(v, dict):
        print(k, "= dict keys", list(v.keys())[:20])

floors = des.get("floors") or des.get("storeys") or []
if isinstance(floors, list):
    print("\nFLOOR COUNT", len(floors))
    for i, fl in enumerate(floors):
        if isinstance(fl, dict):
            print(i, {k: fl.get(k) for k in list(fl.keys())[:14]})
