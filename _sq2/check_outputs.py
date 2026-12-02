import json, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "repos-detail.json"), "r", encoding="utf-8") as f:
    data = json.load(f)

names = [r["name"] for r in data["repos"]]
assert names == ["tstack", "freecad-blender", "reopt-pysam"], names
for r in data["repos"]:
    for key in ["url", "description_status", "primary_language", "languages", "tree", "commits", "readme", "pane"]:
        assert key in r, (r["name"], key)
    assert r["pane"]["caption_en"] and r["pane"]["caption_vi"]
    assert len(r["pane"]["primary_visual"]["nodes"]) >= 10
    assert r["commits"]["total"] > 0
    print("PASS", r["name"], "entries", r["tree"]["entries"], "commits", r["commits"]["total"],
          "nodes", len(r["pane"]["primary_visual"]["nodes"]))

md = open(os.path.join(HERE, "sq2-repos.md"), "r", encoding="utf-8").read()
for n in names:
    assert n in md
assert "VERIFIED" in md and "NOT FOUND" in md
print("PASS markdown", len(md), "chars")

checked = 0
for r in data["repos"]:
    for m in r["media"].get("found", [])[:4]:
        req = urllib.request.Request(m["raw_url"], method="HEAD")
        try:
            status = urllib.request.urlopen(req, timeout=20).status
        except Exception as e:
            status = str(e)
        assert status == 200, (m["raw_url"], status)
        checked += 1
print("PASS media HEAD", checked, "files")
