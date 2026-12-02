import os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "media")
os.makedirs(OUT, exist_ok=True)

WANT = [
    ("freecad-blender", "master", "deliverables/contractor-as-drawn/share/exterior_front.jpg", "freecad/exterior_front.jpg"),
    ("freecad-blender", "master", "deliverables/contractor-as-drawn/share/exterior_aerial.jpg", "freecad/exterior_aerial.jpg"),
    ("freecad-blender", "master", "deliverables/contractor-as-drawn/share/khach.jpg", "freecad/living.jpg"),
    ("freecad-blender", "master", "deliverables/contractor-as-drawn/share/bep_an.jpg", "freecad/kitchen.jpg"),
    ("freecad-blender", "master", "deliverables/contractor-as-drawn/share/san_thuong.jpg", "freecad/roof_terrace.jpg"),
    ("freecad-blender", "master", "deliverables/tubehouse-dream/png/tubehouse-dream_exterior_front.png", "freecad/dream_front.png"),
    ("freecad-blender", "master", "deliverables/contractor-as-drawn/png/contractor-as-drawn_exterior_front.png", "freecad/front_full.png"),
    ("reopt-pysam", "main", "examples/samsung-ttc_final-report.example.html", "reopt/samsung-ttc-report.html"),
    ("freecad-blender", "master", "deliverables/contractor-as-drawn/a3/plate_elev_south.png", "freecad/plate_elev_south.png"),
    ("freecad-blender", "master", "deliverables/contractor-as-drawn/a3/plate_khach.png", "freecad/plate_khach.png"),
    ("freecad-blender", "master", "docs/contractor-as-drawn-light.html", "freecad/viewer_light.html"),
]

for repo, branch, path, dest in WANT:
    url = f"https://raw.githubusercontent.com/TukuCorp/{repo}/{branch}/{path}"
    target = os.path.join(OUT, dest)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "sq2-research"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        with open(target, "wb") as f:
            f.write(data)
        print(dest, len(data))
    except Exception as e:
        print("FAIL", dest, e)
