import json, os, collections, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")

REPOS = ["tstack", "freecad-blender", "reopt-pysam"]
URL = {r: f"https://github.com/TukuCorp/{r}" for r in REPOS}

def load(repo, name):
    with open(os.path.join(RAW, f"{repo}__{name}.json"), "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except Exception:
            return None

with open(os.path.join(HERE, "commit_counts.json"), "r", encoding="utf-8") as f:
    COMMIT_TOTALS = json.load(f)

def tree_of(repo):
    return load(repo, "tree").get("tree", [])

def langs_of(repo):
    l = load(repo, "languages") or {}
    total = sum(l.values()) or 1
    return {k: {"bytes": v, "pct": round(100 * v / total, 2)} for k, v in sorted(l.items(), key=lambda x: -x[1])}

def top_dirs(tree):
    c = collections.Counter()
    for e in tree:
        p = e["path"]
        c[p.split("/")[0] if "/" in p else "(root file)"] += 1
    return dict(c.most_common(16))

def ext_counts(tree):
    c = collections.Counter()
    for e in tree:
        if e["type"] == "blob" and "." in e["path"].rsplit("/", 1)[-1]:
            c[e["path"].rsplit(".", 1)[-1].lower()] += 1
    return dict(c.most_common(18))

def recent_commits(repo, n=10):
    out = []
    for c in (load(repo, "commits") or [])[:n]:
        cm = c["commit"]
        out.append({
            "sha": c["sha"][:10],
            "date": cm["author"]["date"],
            "first_line": cm["message"].splitlines()[0],
        })
    return out

def blob_count(tree):
    return sum(1 for e in tree if e["type"] == "blob")

def md_count(tree):
    return sum(1 for e in tree if e["type"] == "blob" and e["path"].endswith(".md"))

def py_count(tree):
    return sum(1 for e in tree if e["type"] == "blob" and e["path"].endswith(".py"))

def skill_counts(tree):
    out = {}
    for harness in ["claude", "codex", "opencode", "hermes", "agy"]:
        skills = set()
        for e in tree:
            p = e["path"]
            for pref in (harness + "/skills/", harness + "/skills-synced/"):
                if p.startswith(pref):
                    rest = p[len(pref):].split("/")
                    if len(rest) >= 2 and rest[1] == "SKILL.md":
                        skills.add(rest[0])
        out[harness] = len(skills)
    return out

def harness_file_counts(tree):
    out = {}
    for harness in ["claude", "codex", "opencode", "hermes", "agy"]:
        out[harness] = sum(1 for e in tree if e["type"] == "blob" and e["path"].startswith(harness + "/"))
    return out

# ---------------- tstack ----------------
t_tree = tree_of("tstack")
t_meta = load("tstack", "meta")
t_skills = skill_counts(t_tree)
t_files = harness_file_counts(t_tree)
tstack = {
    "name": "tstack",
    "full_name": t_meta["full_name"],
    "url": URL["tstack"],
    "homepage": t_meta.get("homepage"),
    "description": t_meta.get("description"),
    "description_status": "VERIFIED exact GitHub description; it says 'omp' where the README and folders say 'agy'. Treat 'omp' as a typo and use 'agy' in the pane.",
    "default_branch": t_meta["default_branch"],
    "created_at": t_meta["created_at"],
    "pushed_at": t_meta["pushed_at"],
    "stars": t_meta["stargazers_count"],
    "forks": t_meta["forks_count"],
    "archived": t_meta["archived"],
    "license": t_meta.get("license"),
    "primary_language": t_meta["language"],
    "languages": langs_of("tstack"),
    "tree": {
        "entries": len(t_tree),
        "blobs": blob_count(t_tree),
        "truncated": load("tstack", "tree").get("truncated"),
        "markdown_files": md_count(t_tree),
        "python_files": py_count(t_tree),
        "top_dirs": top_dirs(t_tree),
        "extensions": ext_counts(t_tree),
    },
    "commits": {"total": COMMIT_TOTALS["tstack"]["count"], "recent": recent_commits("tstack")},
    "readme": {
        "present": True,
        "path": "README.md",
        "size_bytes": 6773,
        "url": URL["tstack"] + "/blob/main/README.md",
        "summary": "A mirror of one Windows machine's coding-agent setup. sync.py rebuilds five harness folders plus shared, Herdr, noctty and machine folders from live files, sanitizes configs, applies a private redaction map and secret-scans the result; restore.py reverses it onto a new machine and bootstrap.ps1 installs the toolchain.",
    },
    "functionality": [
        "Mirrors Claude Code, Codex, Opencode, Hermes and agy (Antigravity CLI) configurations into one public repo.",
        "Also mirrors shared AGENTS.md, noctty terminal config, AutoHotkey Herdr toggle, Herdr app settings/watchdog and global CLI package lists.",
        "Each harness is self-contained since 2026-11-24; the shared ~/.agents/skills pool is retired.",
        "Restores the mirror to a new Windows machine; bootstrap.ps1 installs Git, Node, Python, uv, Bun, noctty, AutoHotkey, fonts, Helium and the agent CLIs.",
        "A Windows scheduled task named tstack-sync runs Sundays at 09:00 via run-sync.cmd.",
    ],
    "architecture": [
        "SOURCES maps live paths to repo folders; build() wipes and rebuilds each tool folder.",
        "sanitize_json / sanitize_text_config strip secret-looking keys and env/header blocks to <REDACTED>.",
        "redact() applies a private, gitignored mapping; mask_home() replaces the Windows username with <USER>.",
        "scan_repo() runs SECRET_RE over every mirrored file; --push aborts if any hit remains.",
        "restore.py is the reverse mapping and backs up changed live files as *.bak-tstack-<timestamp>.",
    ],
    "verified_facts": [
        {"label": "VERIFIED", "fact": "1,365 tree entries; 535 Markdown files; 228 Python files; 9 test files.", "evidence": "GitHub git/trees HEAD recursive + tests/ listing"},
        {"label": "VERIFIED", "fact": "144 skills across five harnesses: claude 29, codex 36, opencode 40, hermes 6, agy 33.", "evidence": "counted SKILL.md folders in the tree"},
        {"label": "VERIFIED", "fact": "112 commits; latest 2026-12-01, 'coop: depth, build and labor modes for quota-aware runs; necro names coop'.", "evidence": "GitHub commits API + Link last page"},
        {"label": "VERIFIED", "fact": "Python is 83.87% of bytes; HTML 12.15%; TypeScript 1.29%; PowerShell 1.16%.", "evidence": "GitHub languages API"},
        {"label": "VERIFIED", "fact": "Sync runs manually (python sync.py) and weekly via the tstack-sync scheduled task on Sundays at 09:00.", "evidence": "README.md"},
        {"label": "VERIFIED", "fact": "The repo is a mirror, not the source of truth; live files win and restore.py is the reverse path.", "evidence": "README.md"},
    ],
    "not_found": [
        "No README screenshot or UI image. Only two noctty background PNGs (pcb-dark.png, bg-blur.png) and 16 generic HTML templates; none depict tstack itself.",
        "No license declared in the GitHub API.",
    ],
    "media": {
        "found": [
            {"path": "noctty/dotconfig/backgrounds/pcb-dark.png", "bytes": 323916, "use": "noctty terminal wallpaper; not product UI"},
            {"path": "noctty/dotconfig/bg-blur.png", "bytes": 415011, "use": "noctty terminal wallpaper; not product UI"},
        ],
        "recommendation": [],
        "note": "Use an inline SVG only. There is no honest screenshot of the stack in the repo, and a synthetic terminal screenshot would invent evidence.",
    },
    "pane": {
        "eyebrow": "TOOLING · PYTHON 84%",
        "title": "tstack",
        "caption_en": "One sanitized mirror of five coding agents: 144 skills, secret-scanned before every push.",
        "caption_vi": "Một bản sao đã khử thông tin mật của năm agent lập trình: 144 kỹ năng, quét khoá bí mật trước mỗi lần đẩy mã.",
        "primary_visual": {
            "kind": "inline SVG architecture diagram",
            "canvas": "360 × 208 viewBox, matching the existing 340–360 px pane visuals",
            "layout": "Top row: live machine → sync.py → public repo. Bottom: horizontal skill bars for the five harnesses.",
            "nodes": [
                "LIVE MACHINE", ".claude", ".codex", "opencode/", ".hermes", ".gemini (agy)",
                "sync.py", "copy + redact", "sanitize configs", "secret scan",
                "PUBLIC REPO", "1,365 entries", "535 .md · 228 .py", "9 test files", "push only if clean",
                "restore.py · bootstrap.ps1",
                "144 SKILLS ACROSS 5 HARNESSES", "claude 29", "codex 36", "opencode 40", "hermes 6", "agy 33",
                "weekly task: Sundays 09:00 · 112 commits"
            ],
            "flow": ["live folders → sync.py → sanitize → secret scan → repo (push only if clean)", "repo → restore.py / bootstrap.ps1 → new machine (dashed reverse arrow)"],
            "style_notes": [
                "Use existing v-box, v-box-accent, v-flow, v-flow-dash, v-muted, v-ink and v-accent-fill classes; the preview's hex colours are only a mock.",
                "The five source rows on the left should be small text, not boxes; the skill bars are the visual payload.",
                "Bars scale to 40 skills width; hermes at 6 must stay visibly short, because that is the real distribution.",
            ],
            "preview_file": "_sq2/previews.html",
        },
        "stat_tiles": [
            {"value": "5", "label": "harnesses"},
            {"value": "144", "label": "skills"},
            {"value": "1,365", "label": "tree entries"},
            {"value": "112", "label": "commits"},
        ],
        "supporting_media": [],
        "source_notes": [
            "README: " + URL["tstack"] + "/blob/main/README.md",
            "sync.py: " + URL["tstack"] + "/blob/main/sync.py",
            "tests/: " + URL["tstack"] + "/tree/main/tests",
            "Do not show a fake terminal; the diagram is the evidence.",
        ],
    },
}

# ---------------- freecad-blender ----------------
f_tree = tree_of("freecad-blender")
f_meta = load("freecad-blender", "meta")
with open(os.path.join(HERE, "files", "freecad-blender", "designs__contractor-as-drawn.json"), "r", encoding="utf-8") as f:
    design = json.load(f)
floors = []
for st in design["storeys"]:
    floors.append({"level": st["level"], "name": st["name"], "height_mm": st["height_mm"], "rooms": len(st.get("rooms", []))})
views = [v["name"] for v in design["meta"]["views"]]
freecad = {
    "name": "freecad-blender",
    "full_name": f_meta["full_name"],
    "url": URL["freecad-blender"],
    "homepage": f_meta.get("homepage"),
    "homepage_status": "VERIFIED 200 text/html on 2026-12-02",
    "description": f_meta.get("description"),
    "description_status": "VERIFIED exact GitHub description, but STALE: it says 'FreeCAD + JSON spec'. AGENTS.md and activeContext.md say the old FreeCAD pipeline is retired and the current pipeline is pure Python + headless Blender.",
    "default_branch": f_meta["default_branch"],
    "created_at": f_meta["created_at"],
    "pushed_at": f_meta["pushed_at"],
    "stars": f_meta["stargazers_count"],
    "forks": f_meta["forks_count"],
    "archived": f_meta["archived"],
    "license": f_meta.get("license"),
    "primary_language": f_meta["language"],
    "languages": langs_of("freecad-blender"),
    "tree": {
        "entries": len(f_tree),
        "blobs": blob_count(f_tree),
        "truncated": load("freecad-blender", "tree").get("truncated"),
        "markdown_files": md_count(f_tree),
        "python_files": py_count(f_tree),
        "top_dirs": top_dirs(f_tree),
        "extensions": ext_counts(f_tree),
    },
    "commits": {"total": COMMIT_TOTALS["freecad-blender"]["count"], "recent": recent_commits("freecad-blender")},
    "readme": {
        "present": False,
        "status": "GitHub /readme returns 404; no README.md at the default branch root.",
        "alternatives": [
            {"path": "AGENTS.md", "bytes": 8561, "url": URL["freecad-blender"] + "/blob/master/AGENTS.md", "role": "Scope, entry points, render-engine rules, verification"},
            {"path": "activeContext.md", "bytes": 45366, "url": URL["freecad-blender"] + "/blob/master/activeContext.md", "role": "Current plan, phase history, test counts, render/publish state"},
            {"path": "docs/index.html", "bytes": 4387, "url": URL["freecad-blender"] + "/blob/master/docs/index.html", "role": "Published 3D viewer index (Vietnamese UI)"},
        ],
        "summary": "A pure-Python + headless-Blender home-design compiler. A JSON HomeSpec under designs/ is compiled into a geometric model, checked, drawn as 2D plans/elevations/sections (SVG and DXF), built as a Blender scene, rendered to PNG, exported as GLB with a self-contained web viewer, and bound into an A3 architect-brief PDF.",
    },
    "functionality": [
        "Compiles designs/<slug>.json against spec/homespec.schema.json into a validated home model.",
        "Emits floor plans, elevations and sections; produces SVG, DXF, PDF and a Blender scene.",
        "Builds a furnished 3D model and renders it with Blender 4.1 legacy EEVEE (~30 s/view); Cycles is CPU-only (~3 min/view).",
        "Exports GLB plus a self-contained Three.js web viewer with whole-building and floor-by-floor modes.",
        "Builds an A3 landscape architect brief and hash-verifies published deliverables.",
    ],
    "architecture": [
        "designs/*.json → compiler.py → checks.py → plan2d.py / elevation.py → blender/build_scene.py → render_profiles.py → pdf.py / viewer.py / publish.py.",
        "src/homedesign/ holds pure geometry; src/homedesign/blender/ is the only bpy-facing layer.",
        "Millimetres on the pure side, metres in Blender; scene_ledger.py owns the conversion at the boundary.",
        "The old FreeCAD launcher and legacy spec format are archived under docs/archive/.",
    ],
    "design_case": {
        "name": design["meta"]["name"],
        "style": design["meta"]["style"],
        "plot_width_mm": design["site"]["plot_width_mm"],
        "plot_depth_mm": design["site"]["plot_depth_mm"],
        "storeys": floors,
        "views": views,
        "view_count": len(views),
        "sections": design["meta"]["sections"],
        "source": URL["freecad-blender"] + "/blob/master/designs/contractor-as-drawn.json",
    },
    "verified_facts": [
        {"label": "VERIFIED", "fact": "Current pipeline is pure Python + headless Blender; the old FreeCAD pipeline is retired.", "evidence": "AGENTS.md Scope; activeContext.md objective says 'built entirely in Python + Blender (no FreeCAD)'"},
        {"label": "VERIFIED", "fact": "Flagship design has 7 storeys, a 3,960 mm × 25,000 mm plot, and 13 declared camera views.", "evidence": "designs/contractor-as-drawn.json site + storeys + meta.views"},
        {"label": "VERIFIED", "fact": "Storey heights are Ground 3.8 m, Mezzanine 3.2 m, Floors 2–5 3.4 m each, Roof Terrace 3.2 m.", "evidence": "designs/contractor-as-drawn.json storeys[].height_mm"},
        {"label": "VERIFIED", "fact": "204 tests pass and ruff is clean after the six-phase plan; activeContext records the count.", "evidence": "activeContext.md phase summary"},
        {"label": "VERIFIED", "fact": "98 commits; latest 2026-10-25, 'ci: fix pdf tests needing gitignored output/, grant Pages deploy write token'.", "evidence": "GitHub commits API + Link last page"},
        {"label": "VERIFIED", "fact": "HTML is 96.27% of bytes because tracked 3D viewer HTML/three.js dominates; Python is 3.27%.", "evidence": "GitHub languages API"},
        {"label": "VERIFIED", "fact": "12 published room/exterior JPGs exist under deliverables/contractor-as-drawn/share, plus 8 dream-render PNGs and 5 A3 plates.", "evidence": "tree listing"},
        {"label": "NOT FOUND", "fact": "No README.md and no license declared.", "evidence": "/readme 404; license null"},
    ],
    "media": {
        "found_counts": {"jpg": 104, "png": 89, "svg": 18, "glb": 16, "pdf": 14, "dxf": 13, "blend": 1, "hdr": 2},
        "found": [
            {"path": "deliverables/contractor-as-drawn/share/exterior_aerial.jpg", "bytes": 61449, "use": "hero aerial render"},
            {"path": "deliverables/contractor-as-drawn/share/exterior_front.jpg", "bytes": 43521, "use": "street elevation render"},
            {"path": "deliverables/contractor-as-drawn/share/khach.jpg", "bytes": 204594, "use": "living-room render"},
            {"path": "deliverables/contractor-as-drawn/share/bep_an.jpg", "bytes": 216021, "use": "kitchen/dining render"},
            {"path": "deliverables/contractor-as-drawn/share/san_thuong.jpg", "bytes": 89674, "use": "roof terrace render"},
            {"path": "deliverables/contractor-as-drawn/a3/plate_khach.png", "bytes": 6019246, "use": "A3 plate with render + title block; resize before shipping"},
            {"path": "docs/contractor-as-drawn-light.html", "bytes": 8362957, "use": "self-contained 3D viewer; screenshot for a UI shot"},
            {"path": "docs/contractor-as-drawn-floors.html", "bytes": 902029, "use": "floor-by-floor 3D viewer"},
        ],
        "recommendation": [
            {"copy_to": "media/freecad-blender/exterior-aerial.jpg", "from": "deliverables/contractor-as-drawn/share/exterior_aerial.jpg", "note": "61 KB, already web-sized"},
            {"copy_to": "media/freecad-blender/living.jpg", "from": "deliverables/contractor-as-drawn/share/khach.jpg", "note": "205 KB"},
            {"copy_to": "media/freecad-blender/kitchen.jpg", "from": "deliverables/contractor-as-drawn/share/bep_an.jpg", "note": "216 KB"},
            {"copy_to": "media/freecad-blender/roof-terrace.jpg", "from": "deliverables/contractor-as-drawn/share/san_thuong.jpg", "note": "90 KB"},
            {"copy_to": "media/freecad-blender/viewer-3d.jpg", "from": "screenshot of docs/contractor-as-drawn-light.html", "note": "1440×900 screenshot captured in _sq2/shots/viewer/desktop.png"},
        ],
        "note": "All media is from the repo's own published deliverables. The A3 south-elevation plate is broken (raw XML text visible) — do not use it; use the room plates and share renders.",
    },
    "pane": {
        "eyebrow": "HOME DESIGN · PYTHON + BLENDER",
        "title": "freecad-blender",
        "caption_en": "One JSON spec, seven floors: plans, elevations, renders and a contractor PDF from a single build.",
        "caption_vi": "Một tệp JSON, bảy tầng: mặt bằng, mặt đứng, phối cảnh và hồ sơ PDF cho nhà thầu từ một lần build.",
        "primary_visual": {
            "kind": "composite: real exterior render + 7-storey stack + output pipeline",
            "canvas": "360 × 208 viewBox with an <image> slot; keep the render clipped to a rounded 200 × 126 frame",
            "layout": "Left: a proportional 7-bar storey stack with real names and heights. Right: the exterior_aerial render with a caption chip. Bottom: a four-step output pipeline.",
            "nodes": [
                "7 STOREYS", "Roof 3.2 m", "F5 3.4 m", "F4 3.4 m", "F3 3.4 m", "F2 3.4 m", "Mezz 3.2", "Ground 3.8",
                "4.0 × 25 m plot", "+20.60 m · 12 rendered views",
                "exterior_aerial · Blender 4.1 EEVEE",
                "JSON spec", "compiler", "plans", "Blender 4.1", "PDF + GLB",
            ],
            "flow": ["designs/*.json → compiler → checks → plans/elevations → Blender 4.1 EEVEE → PDF + GLB viewer"],
            "style_notes": [
                "The storey stack is the data graphic: bar heights are proportional to the real 3.8 / 3.2 / 3.4 m storey heights.",
                "Use the real render, not a traced illustration. The aerial already reads at 200 px wide.",
                "Name the engine 'Blender 4.1 EEVEE' on the image chip; do not label the pane FreeCAD, because that pipeline is retired.",
            ],
            "preview_file": "_sq2/previews.html",
        },
        "stat_tiles": [
            {"value": "7", "label": "storeys"},
            {"value": "4.0 × 25 m", "label": "plot"},
            {"value": "204", "label": "tests passing"},
            {"value": "12", "label": "published renders"},
        ],
        "supporting_media": [
            "media/freecad-blender/living.jpg",
            "media/freecad-blender/kitchen.jpg",
            "media/freecad-blender/roof-terrace.jpg",
            "media/freecad-blender/viewer-3d.jpg",
        ],
        "source_notes": [
            "AGENTS.md: " + URL["freecad-blender"] + "/blob/master/AGENTS.md",
            "activeContext.md: " + URL["freecad-blender"] + "/blob/master/activeContext.md",
            "designs/contractor-as-drawn.json: " + URL["freecad-blender"] + "/blob/master/designs/contractor-as-drawn.json",
            "Published viewer: " + f_meta["homepage"],
        ],
    },
}

# ---------------- reopt-pysam ----------------
r_tree = tree_of("reopt-pysam")
r_meta = load("reopt-pysam", "meta")
reopt = {
    "name": "reopt-pysam",
    "full_name": r_meta["full_name"],
    "url": URL["reopt-pysam"],
    "homepage": r_meta.get("homepage"),
    "description": r_meta.get("description"),
    "description_status": "VERIFIED null on GitHub. The README's first line is the usable description: 'Techno-economic optimization and finance modeling for solar, wind, storage, and corporate PPA workflows in Vietnam using NREL REopt.jl plus PySAM.'",
    "default_branch": r_meta["default_branch"],
    "created_at": r_meta["created_at"],
    "pushed_at": r_meta["pushed_at"],
    "stars": r_meta["stargazers_count"],
    "forks": r_meta["forks_count"],
    "archived": r_meta["archived"],
    "license": r_meta.get("license"),
    "primary_language": r_meta["language"],
    "languages": langs_of("reopt-pysam"),
    "tree": {
        "entries": len(r_tree),
        "blobs": blob_count(r_tree),
        "truncated": load("reopt-pysam", "tree").get("truncated"),
        "markdown_files": md_count(r_tree),
        "python_files": py_count(r_tree),
        "top_dirs": top_dirs(r_tree),
        "extensions": ext_counts(r_tree),
    },
    "commits": {"total": COMMIT_TOTALS["reopt-pysam"]["count"], "recent": recent_commits("reopt-pysam")},
    "readme": {
        "present": True,
        "path": "README.md",
        "size_bytes": 13263,
        "url": URL["reopt-pysam"] + "/blob/main/README.md",
        "summary": "A Vietnam-specific techno-economic and finance model for solar, wind, storage and corporate PPA deals. One DealConfig drives two first-class analysis modes: onsite BTM PV+BESS sizing/dispatch against EVN TOU, and offsite/DPPA developer finance with CfD settlement and strike search. REopt solves via the NREL web API; PySAM 7.1 models developer/single-owner finance; a legacy Julia/REopt.jl path handles offline solves and the Decree 57/243 export-cap constraint.",
    },
    "functionality": [
        "Onsite mode: run_onsite(deal_config) → OnsiteResult; post-processes a pre-solved REopt results dict and never invokes the Julia solver implicitly.",
        "Offsite/DPPA mode: run_offsite_dppa(deal_config) → OffsiteDppaResult; PySAM developer finance + CfD settlement + strike-price search.",
        "Registry routes registered cases (DPPA_SAMSUNG_TTC, DPPA_CASE_1_NINHSIM) or a generic_vn_dppa fallback flagged 'directional'.",
        "Vietnam preprocessing applies 8,760-hour EVN TOU rates, zeros US incentives, sets CIT 20% / 25-year defaults, 0.681 tCO2e/MWh grid emissions and Decree 57 export rules.",
        "Ships four scenario templates: commercial rooftop PV, industrial PV+storage, off-grid microgrid, hospital resilience.",
        "Four-layer test suite: data validation, unit tests, Julia↔Python cross-validation, integration/regression.",
    ],
    "architecture": [
        "DealConfig → run_onsite → REopt results → OnsiteResult (dispatch, bill savings, delivered fraction).",
        "DealConfig → run_offsite_dppa → orchestrator registry → PySAM generation/finance → CfD settlement → strike sweep → OffsiteDppaResult.",
        "src/python/reopt_pysam_vn/analysis/ is the public API; integration/ case modules are deprecated as direct entry points.",
        "src/python/reopt_pysam_vn/reopt/preprocess.py applies Vietnam defaults; data/vietnam/ holds versioned policy JSON.",
        "legacy/julia/ is off the primary path and not in CI; it exists for offline local solves and the Decree 57/243 export-cap JuMP constraint.",
    ],
    "verified_facts": [
        {"label": "VERIFIED", "fact": "Two analysis modes from one DealConfig: onsite BTM and offsite DPPA.", "evidence": "README.md and docs/onsite_vs_offsite.md"},
        {"label": "VERIFIED", "fact": "Vietnam defaults include 8,760-hour TOU, CIT 20%, 25-year analysis, 0.681 tCO2e/MWh and a 20% export cap.", "evidence": "README.md 'What it does'"},
        {"label": "VERIFIED", "fact": "Four scenario templates and a four-layer test suite.", "evidence": "README.md tables; scenarios/templates/"},
        {"label": "VERIFIED", "fact": "244 commits; latest 2026-10-22, 'Untrack local Claude settings and log files'.", "evidence": "GitHub commits API + Link last page"},
        {"label": "VERIFIED", "fact": "741 tree entries; 290 Python files; 112 HTML files; 122 Markdown files.", "evidence": "git/trees HEAD recursive"},
        {"label": "VERIFIED", "fact": "HTML is 49.46% of bytes and Python 47.03%; Julia legacy is 2.24%.", "evidence": "GitHub languages API"},
        {"label": "NOT FOUND", "fact": "No PNG/JPG/SVG images in the repo.", "evidence": "tree extension scan returned 0 image files"},
        {"label": "NOT FOUND", "fact": "No repository description and no license declared.", "evidence": "meta.json description/license null"},
    ],
    "caveats": [
        "README carries a security note: an NREL Developer API key was historically committed and must be rotated. Do not put key or account details in the pane.",
        "The tracked Samsung-TTC example report is client-facing and contains deal-specific numbers. Do not screenshot or republish those numbers on the public site.",
        "Samsung-TTC parity is currently xfail'ed/local-only; do not claim bit-for-bit parity as a current passing result.",
    ],
    "media": {
        "found": [],
        "found_counts": {"images": 0, "html_files": 112},
        "recommendation": [],
        "note": "Use an inline SVG two-mode diagram. The 112 HTML files include charts, but the tracked example is a client deal with specific figures; crop nothing from it for a public pane.",
    },
    "pane": {
        "eyebrow": "ENERGY FINANCE · PYTHON 47%",
        "title": "reopt-pysam",
        "caption_en": "Two deal modes from one descriptor: onsite PV+BESS sizing, or offsite DPPA finance and strike search.",
        "caption_vi": "Hai chế độ phân tích từ một cấu hình: định cỡ PV+BESS tại chỗ, hoặc tài chính DPPA và tìm giá thực hiện cho dự án ngoài cơ sở.",
        "primary_visual": {
            "kind": "inline SVG two-mode architecture diagram",
            "canvas": "360 × 208 viewBox",
            "layout": "Left: one DealConfig box. Middle: split into onsite (top) and offsite DPPA (bottom). Right: the two result objects. Centre band: the Vietnam assumption layer.",
            "nodes": [
                "ONE DEALCONFIG · TWO MODES", "DealConfig", "one descriptor",
                "ONSITE · BTM", "REopt PV + BESS", "vs EVN TOU", "OnsiteResult", "dispatch · bill savings", "delivered fraction",
                "OFFSITE · DPPA", "PySAM finance + CfD", "strike search", "OffsiteDppaResult", "recommended position", "buyer / developer split",
                "VIETNAM LAYER", "8,760-h EVN TOU", "20% export cap", "0.681 tCO2e/MWh", "CIT 20% · 25 yr",
                "registry: Samsung · Ninhsim · generic fallback", "4 templates · 4-layer tests · 244 commits",
            ],
            "flow": [
                "DealConfig → ONSITE (REopt PV+BESS vs EVN TOU) → OnsiteResult",
                "DealConfig → OFFSITE (PySAM finance + CfD + strike search) → OffsiteDppaResult",
            ],
            "style_notes": [
                "The split is the story: one input, two branches, two typed results. Keep the Vietnam layer as a shared band rather than repeating it in both branches.",
                "Use v-box for the neutral stages and v-box-accent for the DealConfig and result boxes; v-flow for the arrows.",
                "Do not add a chart of deal results; the honest visual here is the architecture, not client numbers.",
            ],
            "preview_file": "_sq2/previews.html",
        },
        "stat_tiles": [
            {"value": "2", "label": "modes"},
            {"value": "4", "label": "templates"},
            {"value": "4-layer", "label": "tests"},
            {"value": "244", "label": "commits"},
        ],
        "supporting_media": [],
        "source_notes": [
            "README: " + URL["reopt-pysam"] + "/blob/main/README.md",
            "docs/onsite_vs_offsite.md: " + URL["reopt-pysam"] + "/blob/main/docs/onsite_vs_offsite.md",
            "analysis/onsite.py: " + URL["reopt-pysam"] + "/blob/main/src/python/reopt_pysam_vn/analysis/onsite.py",
            "analysis/offsite_dppa.py: " + URL["reopt-pysam"] + "/blob/main/src/python/reopt_pysam_vn/analysis/offsite_dppa.py",
        ],
    },
}

data = {
    "meta": {
        "generated_at": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "brief": "_sq2/sq2-brief-repos.md",
        "method": "GitHub REST API: repo, readme, git/trees/HEAD?recursive=1, languages, commits?per_page=10; commit total from the Link rel=last page. Key files fetched through the contents API.",
        "date_context": "2026-12-02 Asia/Bangkok",
        "site_reference": "Allotrope panes use 340–360 px inline SVGs plus one-line captions (assets/visuals.js, assets/allotrope.js).",
        "previews": "_sq2/previews.html and _sq2/shots/previews/desktop.png",
        "no_site_edits": True,
    },
    "repos": [tstack, freecad, reopt],
}

BRANCH = {"tstack": "main", "freecad-blender": "master", "reopt-pysam": "main"}
for repo_obj in data["repos"]:
    for item in repo_obj.get("media", {}).get("found", []):
        item["raw_url"] = (f"https://raw.githubusercontent.com/TukuCorp/{repo_obj['name']}/"
                           f"{BRANCH[repo_obj['name']]}/{item['path']}")

out = os.path.join(HERE, "repos-detail.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("wrote", out, os.path.getsize(out), "bytes")
print("tstack", tstack["tree"]["entries"], tstack["commits"]["total"], t_skills)
print("freecad", freecad["tree"]["entries"], freecad["commits"]["total"], len(floors), len(views), "views")
print("reopt", reopt["tree"]["entries"], reopt["commits"]["total"])
