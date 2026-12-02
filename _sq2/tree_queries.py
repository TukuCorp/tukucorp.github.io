import json, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")

def tree(repo):
    with open(os.path.join(RAW, f"{repo}__tree.json"), "r", encoding="utf-8") as f:
        return json.load(f).get("tree", [])

print("=== tstack skills ===")
t = tree("tstack")
for harness in ["claude", "codex", "opencode", "hermes", "agy"]:
    skills = set()
    for e in t:
        p = e["path"]
        if p.startswith(harness + "/skills/") or p.startswith(harness + "/skills-synced/"):
            rest = p.split("/skills/", 1)[-1] if "/skills/" in p else p.split("/skills-synced/", 1)[-1]
            parts = rest.split("/")
            if len(parts) >= 2 and parts[1] == "SKILL.md":
                skills.add(parts[0])
    print(harness, "skills", len(skills), sorted(skills)[:60])

print("\n=== tstack root-ish totals ===")
for harness in ["claude", "codex", "opencode", "hermes", "agy"]:
    files = [e for e in t if e["type"] == "blob" and e["path"].startswith(harness + "/")]
    md = [e for e in files if e["path"].endswith(".md")]
    print(harness, "files", len(files), "md", len(md))

print("\n=== tstack tests + root ===")
for e in t:
    p = e["path"]
    if p.startswith("tests/") or "/" not in p:
        print(e["type"], p, e.get("size", 0))

print("\n=== freecad src ===")
for e in tree("freecad-blender"):
    p = e["path"]
    if p.startswith("src/") and e["type"] == "blob":
        print(p, e.get("size", 0))

print("\n=== freecad designs/spec/scenarios ===")
for e in tree("freecad-blender"):
    p = e["path"]
    if (p.startswith("designs/") or p.startswith("spec/") or p.startswith("deliverables/")) and e["type"] == "blob":
        if p.endswith(".json") or p.endswith(".png") or p.endswith(".jpg"):
            print(p, e.get("size", 0))

print("\n=== freecad tests ===")
for e in tree("freecad-blender"):
    p = e["path"]
    if p.startswith("tests/") and e["type"] == "blob":
        print(p, e.get("size", 0))

print("\n=== reopt analysis/src ===")
for e in tree("reopt-pysam"):
    p = e["path"]
    if (p.startswith("src/python/reopt_pysam_vn/analysis/") or p.startswith("src/python/reopt_pysam_vn/reopt/") or p.startswith("src/python/reopt_pysam_vn/pysam/")) and e["type"] == "blob":
        print(p, e.get("size", 0))

print("\n=== reopt scenarios/data/examples ===")
for e in tree("reopt-pysam"):
    p = e["path"]
    if (p.startswith("scenarios/") or p.startswith("data/vietnam/") or p.startswith("examples/")) and e["type"] == "blob":
        print(p, e.get("size", 0))
