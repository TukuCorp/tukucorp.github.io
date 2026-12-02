import json, os, re, urllib.request, urllib.error, time

REPOS = ["tstack", "freecad-blender", "reopt-pysam"]
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
out = {}
for repo in REPOS:
    url = f"https://api.github.com/repos/tukucorp/{repo}/commits?per_page=1"
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "sq2-research")
    if TOKEN:
        req.add_header("Authorization", "Bearer " + TOKEN)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            link = r.headers.get("Link", "")
            body = json.load(r)
        m = re.search(r'[?&]page=(\d+)>; rel="last"', link)
        out[repo] = {"count": int(m.group(1)) if m else len(body), "link": link}
    except urllib.error.HTTPError as e:
        out[repo] = {"count": None, "error": e.code}
    print(repo, out[repo]["count"])
    time.sleep(0.3)

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "commit_counts.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
