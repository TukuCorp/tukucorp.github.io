# sq2-repos — visual brief for the three repo panes

Date: 2026-12-02 (Asia/Bangkok). Scope: `TukuCorp/tstack`, `TukuCorp/freecad-blender`, `TukuCorp/reopt-pysam` only. No site files were edited and `tah-allotrope` commit frequency was not fetched.

Outputs:

- `_sq2/repos-detail.json` — structured repo facts and pane specs.
- `_sq2/sq2-repos.md` — this brief.
- `_sq2/previews.html` — pane-scale SVG drafts for the three primary visuals.
- `_sq2/shots/previews/desktop.png` — rendered preview used for legibility QA.
- `_sq2/media/freecad/` — downloaded repo renders and a 3D-viewer screenshot for evaluation.

Method: GitHub REST API (`/repos`, `/readme`, `/git/trees/HEAD?recursive=1`, `/languages`, `/commits?per_page=10`), with commit totals taken from the `Link` header’s `rel="last"` page. Key files were read through the contents API. Repository images were downloaded from `raw.githubusercontent.com`. All counts below are from the API on 2026-12-02 unless marked otherwise.

## At a glance

| Repo | What it is | Best primary visual | Commit count | Last push |
|---|---|---|---:|---|
| [tstack](https://github.com/TukuCorp/tstack) | Mirror of one Windows machine’s agent setup: five harnesses, shared rules, Herdr, noctty and machine configs | Inline SVG mirror pipeline + 5-harness skill bars | 112 | 2026-12-01 |
| [freecad-blender](https://github.com/TukuCorp/freecad-blender) | JSON-spec home compiler: plans, elevations, Blender renders, GLB viewer, A3 brief | Real exterior render + proportional 7-storey stack + output pipeline | 98 | 2026-10-25 |
| [reopt-pysam](https://github.com/TukuCorp/reopt-pysam) | Vietnam REopt + PySAM analysis for onsite PV+BESS and offsite DPPA deals | Inline SVG one-input / two-mode architecture | 244 | 2026-10-22 |

The site’s existing single-visual panes are built as a 340–360 px inline SVG plus one line of caption (`assets/allotrope.js`, `assets/visuals.js`). These specs follow that pattern: one diagram or one render-led composite, four small stat tiles at most, and a caption that fits on one line.

## Shared implementation rules

- Draw with the existing `v-*` classes (`v-box`, `v-box-accent`, `v-flow`, `v-flow-dash`, `v-muted`, `v-ink`, `v-accent-fill`, `v-amber-fill`, `v-grid`, `v-track`). The colours in `previews.html` are mock colours only; use the theme variables so both site themes keep working.
- Keep the SVG `viewBox` at `360 208` or `340 184`. Use `preserveAspectRatio="xMidYMid meet"`.
- Keep the caption to one sentence in each language. No second paragraph inside the pane.
- Use real repo labels. Do not add a metric that is not in `repos-detail.json` or the cited file.
- Copy only the recommended media into `media/`; do not hot-link GitHub at runtime.

## 1 · tstack

### Identity — VERIFIED

| Field | Value |
|---|---|
| URL | https://github.com/TukuCorp/tstack |
| Description | “My agent setup: skills, agents, hooks and sanitized configs for Claude Code, Codex, Opencode, Hermes and omp” |
| Homepage | None |
| Primary language | Python (1,916,135 bytes, 83.87%) |
| Other languages | HTML 12.15%, TypeScript 1.29%, PowerShell 1.16%, GLSL 0.96%, JavaScript 0.44%, Shell 0.06%, AutoHotkey 0.06%, Batchfile 0.01% |
| Tree | 1,365 entries, 935 blobs, 535 Markdown files, 228 Python files, 9 test files, not truncated |
| Commits | 112; latest 2026-12-01T22:24:29Z |
| Stars / forks | 0 / 0 |
| License | None declared — NOT FOUND |

**Description mismatch — VERIFIED:** the GitHub description says “omp” where the README and the folder tree say `agy` (Antigravity CLI). Use `agy` in the pane; do not repeat “omp”.

### What it actually does — VERIFIED

`sync.py` rebuilds a public mirror from live files on a Windows machine. It copies each harness into its own folder, sanitizes configs, applies a private redaction map, replaces the Windows username with `<USER>`, and secret-scans every mirrored file. `--push` commits only when that scan is clean. `restore.py` reverses the mapping onto a new machine; `bootstrap.ps1` installs the toolchain first.

Five harnesses are mirrored, each self-contained since 2026-11-24:

| Harness | Skills | Files in repo | Primary live path |
|---|---:|---:|---|
| Claude Code | 29 | 167 | `~/.claude` |
| Codex | 36 | 170 | `~/.codex` |
| Opencode | 40 | 188 | `~/.config/opencode` |
| Hermes | 6 | 177 | `~/.hermes` |
| agy (Antigravity CLI) | 33 | 157 | `~/.gemini` |
| **Total** | **144** | — | — |

Other mirrored folders: `shared/AGENTS.md`, `noctty/` (terminal config, shaders, backgrounds), `ahk/` (Herdr window toggle), `herdr/` (app settings and watchdog), `machine/` (global package list and PowerShell profile). A `tstack-sync` scheduled task runs Sundays at 09:00 via `run-sync.cmd`.

### Verified facts

- **VERIFIED:** 144 skill folders across the five harnesses; the counts above come from counting each `SKILL.md` in the tree.
- **VERIFIED:** 9 test files under `tests/`, including `test_sync.py`, `test_restore.py`, `test_self_contained.py` and `test_file_length.py`.
- **VERIFIED:** 112 commits, latest first line “coop: depth, build and labor modes for quota-aware runs; necro names coop”.
- **VERIFIED:** the repo is a mirror, not the source of truth; live files win and `restore.py` is the reverse path.
- **VERIFIED:** Python is 83.87% of bytes.
- **NOT FOUND:** no product screenshot, UI image or terminal capture. The only PNGs are two noctty wallpapers (`pcb-dark.png`, `bg-blur.png`), which do not depict tstack.

### Media

No image should be copied. The honest visual is a diagram of the pipeline. Using a stock terminal image or a fabricated screenshot would invent evidence.

### Pane spec

Eyebrow: `TOOLING · PYTHON 84%`  
Title: `tstack`  
Caption EN: **“One sanitized mirror of five coding agents: 144 skills, secret-scanned before every push.”**  
Caption VI: **“Một bản sao đã khử thông tin mật của năm agent lập trình: 144 kỹ năng, quét khoá bí mật trước mỗi lần đẩy mã.”**

Primary visual: inline SVG, `360 × 208` viewBox. Top row is the pipeline; bottom half is the skill distribution.

```
[ LIVE MACHINE ] → [ sync.py → sanitize → scan ] → [ PUBLIC REPO ]
        ← restore.py / bootstrap.ps1 (dashed reverse arrow)

144 SKILLS ACROSS 5 HARNESSES
claude    █████████████▌        29
codex     █████████████████▌    36
opencode  ███████████████████   40
hermes    ██▌                    6
agy       ███████████████▌      33
```

Exact node labels:

- Left box: `LIVE MACHINE`; rows `.claude`, `.codex`, `opencode/`, `.hermes`, `.gemini (agy)`.
- Middle: `sync.py` / `copy + redact`; `sanitize configs`; `secret scan`.
- Right box: `PUBLIC REPO`; `1,365 entries`; `535 .md · 228 .py`; `9 test files`; `push only if clean`.
- Reverse dashed path: `restore.py · bootstrap.ps1`.
- Bar chart: `144 SKILLS ACROSS 5 HARNESSES`; `claude 29`, `codex 36`, `opencode 40`, `hermes 6`, `agy 33`.
- Footer: `weekly task: Sundays 09:00 · 112 commits` (optional if it crowds the bottom).

Layout notes:

- Bar length is linear in skill count. With a 190 px track, 40 skills = 190 px; 6 skills = 28.5 px. The short Hermes bar is the point: that harness carries only its workflow skills.
- Put the source names in small text, not five heavy boxes. The visual payload is the pipeline and the bars.
- The label is `1,365 entries`, not “files”: the GitHub tree includes directories. The JSON also records 935 blobs.

Stat tiles: **5** harnesses · **144** skills · **1,365** tree entries · **112** commits.

Source links: [README](https://github.com/TukuCorp/tstack/blob/main/README.md) · [sync.py](https://github.com/TukuCorp/tstack/blob/main/sync.py) · [tests/](https://github.com/TukuCorp/tstack/tree/main/tests)

## 2 · freecad-blender

### Identity — VERIFIED

| Field | Value |
|---|---|
| URL | https://github.com/TukuCorp/freecad-blender |
| Homepage | https://tukucorp.github.io/freecad-blender/ — verified 200 `text/html` on 2026-12-02 |
| Description | “4x25m Vietnamese tubehouse floorplan generator (FreeCAD + JSON spec)” |
| Primary language | HTML (27,239,687 bytes, 96.27%) |
| Other languages | Python 3.27%, JavaScript 0.46% |
| Tree | 829 entries, 761 blobs, 94 Markdown files, 173 Python files, 29 test files, not truncated |
| Commits | 98; latest 2026-10-25T20:24:14Z |
| Stars / forks | 0 / 0 |
| License | None declared — NOT FOUND |
| README | **NOT FOUND** — GitHub `/readme` returns 404 |

**Description is stale — VERIFIED.** The GitHub description still says “FreeCAD + JSON spec”, but `AGENTS.md` says “The old FreeCAD pipeline is retired” and `activeContext.md` defines the objective as “built entirely in Python + Blender (no FreeCAD)”. The pane must say **Python + headless Blender**, not FreeCAD.

Because there is no README, the source of truth is:

- [AGENTS.md](https://github.com/TukuCorp/freecad-blender/blob/master/AGENTS.md) — scope, entry points, render-engine rule, verification.
- [activeContext.md](https://github.com/TukuCorp/freecad-blender/blob/master/activeContext.md) — phase history, 204 passing tests, render/publish state.
- [docs/index.html](https://github.com/TukuCorp/freecad-blender/blob/master/docs/index.html) — published Vietnamese 3D-viewer index.

### What it actually does — VERIFIED

A pure-Python compiler takes a JSON HomeSpec under `designs/`, validates it against `spec/homespec.schema.json`, builds a geometric model, and emits:

- 2D plans, elevations and sections as SVG and DXF.
- A furnished Blender scene, rendered headlessly with Blender 4.1 legacy EEVEE (~30 s/view; Cycles is CPU-only at ~3 min/view).
- A GLB model plus a self-contained Three.js viewer, whole-building and floor-by-floor.
- An A3 landscape architect-brief PDF, with a freshness check that fails on stale renders.

Entry points are `homedesign build`, `render`, `pdf`, `brief` and `publish`; `publish` hash-verifies the copy into `deliverables/`.

### The flagship case — VERIFIED

`designs/contractor-as-drawn.json` is a 7-storey tube house. The plot is **3,960 mm × 25,000 mm** (the “4 × 25 m” in the description). It defines 13 camera views; the published share folder has 12 JPGs.

| Level | Name | Height |
|---:|---|---:|
| 6 | Roof Terrace | 3.2 m |
| 5 | Floor 5 | 3.4 m |
| 4 | Floor 4 | 3.4 m |
| 3 | Floor 3 | 3.4 m |
| 2 | Floor 2 | 3.4 m |
| 1 | Mezzanine | 3.2 m |
| 0 | Ground | 3.8 m |

The published viewer footer reads `7 tầng • +20.60 m`.

### Verified facts

- **VERIFIED:** current pipeline is pure Python + headless Blender; FreeCAD is retired.
- **VERIFIED:** 7 storeys, 3,960 × 25,000 mm plot, 13 declared views, 12 published share renders.
- **VERIFIED:** storey heights 3.8 / 3.2 / 3.4 / 3.4 / 3.4 / 3.4 / 3.2 m.
- **VERIFIED:** 204 tests passing, `ruff` clean, per `activeContext.md`.
- **VERIFIED:** 98 commits, latest first line “ci: fix pdf tests needing gitignored output/, grant Pages deploy write token”.
- **VERIFIED:** HTML is 96.27% of bytes because the tracked viewer HTML and three.js dominate; Python source is 3.27%.
- **VERIFIED:** 2 authored designs, 4 example specs, 5 A3 plates, 29 test files.
- **NOT FOUND:** no README, no license.

### Media

The repo is image-rich: 104 JPGs, 89 PNGs, 18 SVGs, 16 GLBs, 14 PDFs, 13 DXFs, 1 Blender file and 2 HDRIs. Use the real renders:

| Repo path | Bytes | Recommended use |
|---|---:|---|
| `deliverables/contractor-as-drawn/share/exterior_aerial.jpg` | 61,449 | **Hero image** in the primary visual |
| `deliverables/contractor-as-drawn/share/exterior_front.jpg` | 43,521 | Street elevation, supporting |
| `deliverables/contractor-as-drawn/share/khach.jpg` | 204,594 | Living room, supporting |
| `deliverables/contractor-as-drawn/share/bep_an.jpg` | 216,021 | Kitchen/dining, supporting |
| `deliverables/contractor-as-drawn/share/san_thuong.jpg` | 89,674 | Roof terrace, supporting |
| `docs/contractor-as-drawn-light.html` | 8,362,957 | Self-contained 3D viewer; screenshot locally |

All paths above resolve at `https://raw.githubusercontent.com/TukuCorp/freecad-blender/master/<path>`; the JSON records the exact `raw_url` for each file.

Recommended copies:

- `media/freecad-blender/exterior-aerial.jpg`
- `media/freecad-blender/living.jpg`
- `media/freecad-blender/kitchen.jpg`
- `media/freecad-blender/roof-terrace.jpg`
- `media/freecad-blender/viewer-3d.jpg` (use `_sq2/shots/viewer/desktop.png`, 1440×900)

Do **not** use `deliverables/contractor-as-drawn/a3/plate_elev_south.png`: it renders the raw SVG/XML text as a line of literal `<svg …>` markup and is visually broken. The room plate `plate_khach.png` is good but 6 MB; resize before shipping.

### Pane spec

Eyebrow: `HOME DESIGN · PYTHON + BLENDER`  
Title: `freecad-blender`  
Caption EN: **“One JSON spec, seven floors: plans, elevations, renders and a contractor PDF from a single build.”**  
Caption VI: **“Một tệp JSON, bảy tầng: mặt bằng, mặt đứng, phối cảnh và hồ sơ PDF cho nhà thầu từ một lần build.”**

Primary visual: composite SVG, `360 × 208`, three zones.

```
┌ 7 STOREYS ─┐   ┌──────── exterior_aerial ────────┐
│ Roof  3.2  │   │                                 │
│ F5    3.4  │   │        real Blender render      │
│ F4    3.4  │   │    caption chip: Blender 4.1    │
│ F3    3.4  │   └─────────────────────────────────┘
│ F2    3.4  │
│ Mezz  3.2  │   4.0 × 25 m plot · +20.60 m
│ Ground 3.8 │
└────────────┘   [ JSON ] → [ plans ] → [ Blender ] → [ PDF + GLB ]
```

Exact node labels:

- Stack header `7 STOREYS`; bars `Roof 3.2 m`, `F5 3.4 m`, `F4 3.4 m`, `F3 3.4 m`, `F2 3.4 m`, `Mezz 3.2`, `Ground 3.8`.
- Under the stack: `4.0 × 25 m plot` and `+20.60 m · 12 rendered views`.
- Image chip: `exterior_aerial · Blender 4.1 EEVEE`.
- Pipeline: `JSON spec` → `compiler` → `plans` → `Blender 4.1` → `PDF + GLB`.

Layout notes:

- Bar heights must be proportional to the real storey heights; do not make seven equal bars. At 126 px of stack height, 1 m is about 5.3 px.
- The render is the hero. Clip it to a rounded 200 × 126 frame and let the dark sky blend into the pane background.
- The image already carries its own footer text (`PHỐI CẢNH — exterior_aerial`), so keep the overlay chip short; do not duplicate the Vietnamese label.
- The caption must say “contractor PDF” or “A3 brief” only if the stat strip has room; otherwise keep the single sentence above.

Stat tiles: **7** storeys · **4.0 × 25 m** plot · **204** tests passing · **12** published renders.

Source links: [AGENTS.md](https://github.com/TukuCorp/freecad-blender/blob/master/AGENTS.md) · [activeContext.md](https://github.com/TukuCorp/freecad-blender/blob/master/activeContext.md) · [contractor-as-drawn.json](https://github.com/TukuCorp/freecad-blender/blob/master/designs/contractor-as-drawn.json) · [published viewer](https://tukucorp.github.io/freecad-blender/)

## 3 · reopt-pysam

### Identity — VERIFIED

| Field | Value |
|---|---|
| URL | https://github.com/TukuCorp/reopt-pysam |
| Homepage | None |
| Description | **null** on GitHub (NOT FOUND). Use the README’s first line as the description. |
| Primary language | HTML (2,597,823 bytes, 49.46%) |
| Other languages | Python 47.03%, Julia 2.24%, PowerShell 1.09%, JavaScript 0.19% |
| Tree | 741 entries, 649 blobs, 290 Python files, 112 HTML files, 122 Markdown files |
| Commits | 244; latest 2026-10-22T22:42:10Z |
| Stars / forks | 0 / 0 |
| License | None declared — NOT FOUND |

README opening (link markup removed): “Techno-economic optimization and finance modeling for solar, wind, storage, and corporate PPA workflows in Vietnam using NREL REopt.jl plus PySAM.”

### What it actually does — VERIFIED

One `DealConfig` drives two first-class modes through `reopt_pysam_vn.analysis`:

| | Onsite (BTM) | Offsite / DPPA |
|---|---|---|
| Question | Size and dispatch PV+BESS at my site to cut my EVN bill | Does a Direct PPA with an offsite plant pencil for buyer and developer? |
| Engine | REopt PV+BESS optimization vs EVN TOU | PySAM developer finance + CfD settlement + strike search |
| Entry point | `run_onsite(deal_config)` → `OnsiteResult` | `run_offsite_dppa(deal_config)` → `OffsiteDppaResult` |
| CLI | `python -m reopt_pysam_vn.analysis onsite …` | `python -m reopt_pysam_vn.analysis offsite_dppa …` |

The registry serves `DPPA_SAMSUNG_TTC` (derives generation internally via PySAM/PVWatts), `DPPA_CASE_1_NINHSIM` (consumes a REopt `results` dict plus its `scenario`), and a generic `generic_vn_dppa` fallback that returns a result flagged `directional`. New cases register with `register_orchestrator(case, fn)`.

The Vietnam preprocessing layer is the shared band under both modes:

- 8,760-hour EVN TOU rate series.
- All US incentives zeroed; CIT 20%; 25-year analysis.
- Grid emissions factor 0.681 tCO2e/MWh.
- Decree 57 export rules with a 20% rooftop export cap; Decree 243 data also tracked.
- Regional PV/wind/battery/generator costs.
- Four templates: commercial rooftop PV, industrial PV+storage, off-grid microgrid, hospital resilience.

`src/python/reopt_pysam_vn/analysis/` is the public API. The bespoke `integration/dppa_case_1/2/3`, `dppa_samsung_ttc` and `ninhsim_solar_storage_60pct` modules remain orchestration engines behind the registry but are deprecated as direct entry points. The legacy Julia path is retained for offline local solves and the Decree 57/243 export-cap JuMP constraint; it is not on the primary path and not in CI.

### Verified facts

- **VERIFIED:** two modes from one `DealConfig`; one entry point each.
- **VERIFIED:** four templates and a four-layer test suite (data validation <2 s, unit <3 s, Julia↔Python cross-validation <5 s, integration ~30–60 s per scenario).
- **VERIFIED:** 244 commits, latest first line “Untrack local Claude settings and log files”.
- **VERIFIED:** 741 tree entries; 290 Python files; 112 HTML files; 122 Markdown files.
- **VERIFIED:** HTML 49.46% of bytes, Python 47.03%, Julia 2.24%.
- **NOT FOUND:** no PNG/JPG/SVG image anywhere in the tree (0 image files).
- **NOT FOUND:** no repository description and no license.

### Caveats for the pane

- The README carries a security note that an NREL Developer API key was historically committed and must be rotated. Do not surface key or account details in the pane.
- The tracked Samsung-TTC example report is a client-facing deal model with specific figures. Do not screenshot or republish its numbers. The usage here is architecture only: one descriptor, two modes, two typed results.
- Samsung-TTC parity is currently `xfail`ed and local-only. Do not claim a passing bit-for-bit parity.

### Media

No repo images. The 112 HTML files do contain charts, but the tracked example is a specific deal. Use an inline SVG instead. A generic report screenshot would either expose client numbers or require inventing a chart; both are worse than the architecture diagram.

### Pane spec

Eyebrow: `ENERGY FINANCE · PYTHON 47%`  
Title: `reopt-pysam`  
Caption EN: **“Two deal modes from one descriptor: onsite PV+BESS sizing, or offsite DPPA finance and strike search.”**  
Caption VI: **“Hai chế độ phân tích từ một cấu hình: định cỡ PV+BESS tại chỗ, hoặc tài chính DPPA và tìm giá thực hiện cho dự án ngoài cơ sở.”**

Primary visual: inline SVG, `360 × 208` viewBox.

```
                 [ ONSITE · BTM ] → [ OnsiteResult ]
                /  REopt PV+BESS      dispatch · bill savings
[ DealConfig ] →
                \
                 [ OFFSITE · DPPA ] → [ OffsiteDppaResult ]
                    PySAM + CfD         recommended position

            VIETNAM LAYER (shared band)
   8,760-h TOU | 20% export cap | 0.681 tCO2e/MWh | CIT 20% · 25 yr
```

Exact node labels:

- Header `ONE DEALCONFIG · TWO MODES`; input `DealConfig` / `one descriptor`.
- Top branch `ONSITE · BTM` / `REopt PV + BESS` / `vs EVN TOU`.
- Bottom branch `OFFSITE · DPPA` / `PySAM finance + CfD` / `strike search`.
- Results `OnsiteResult` (`dispatch · bill savings`, `delivered fraction`) and `OffsiteDppaResult` (`recommended position`, `buyer / developer split`).
- Shared band `VIETNAM LAYER`: `8,760-h EVN TOU`, `20% export cap`, `0.681 tCO2e/MWh`, `CIT 20% · 25 yr`.
- Footer `registry: Samsung · Ninhsim · generic fallback` and `4 templates · 4-layer tests · 244 commits`.

Layout notes:

- Put the Vietnam band between the two branches, not inside each one. It is shared preprocessing, and drawing it twice implies two implementations.
- Keep the branch boxes the same width; the visual contrast is top/bottom, not emphasis.
- Use `v-box-accent` for `DealConfig` and the two result boxes; `v-box` for the engines and chips.

Stat tiles: **2** modes · **4** templates · **4-layer** tests · **244** commits.

Source links: [README](https://github.com/TukuCorp/reopt-pysam/blob/main/README.md) · [onsite_vs_offsite.md](https://github.com/TukuCorp/reopt-pysam/blob/main/docs/onsite_vs_offsite.md) · [analysis/onsite.py](https://github.com/TukuCorp/reopt-pysam/blob/main/src/python/reopt_pysam_vn/analysis/onsite.py) · [analysis/offsite_dppa.py](https://github.com/TukuCorp/reopt-pysam/blob/main/src/python/reopt_pysam_vn/analysis/offsite_dppa.py)

## Gaps and things not to claim

| Item | Status | Handling |
|---|---|---|
| `tstack` description says “omp” | VERIFIED mismatch | Use `agy`; quote the GitHub description only in the research file, not the pane. |
| `freecad-blender` description says FreeCAD | VERIFIED stale | Pane says Python + Blender 4.1; note the retirement in the caption or source footnote. |
| `freecad-blender` README | NOT FOUND | Cite AGENTS.md and activeContext.md instead. |
| `reopt-pysam` description | NOT FOUND | Use the README opening sentence if a description is needed. |
| `reopt-pysam` images | NOT FOUND | Architecture diagram only; do not crop client reports. |
| Licenses on all three | NOT FOUND | Do not add a license badge. |
| `freecad-blender` A3 south elevation | VERIFIED broken | Do not ship `plate_elev_south.png`; it contains raw SVG markup text. |
| `tstack` screenshot | NOT FOUND | No synthetic terminal shot. |

## Verification performed

```powershell
python -X utf8 _sq2/fetch_repos.py          # all 15 API calls: 14×200, 1×404 (freecad README)
python -X utf8 _sq2/analyze_repos.py        # tree/readme/language summaries
python -X utf8 _sq2/commit_counts.py        # Link rel=last totals: 112 / 98 / 244
python -X utf8 _sq2/build_detail.py         # writes 42,293-byte repos-detail.json
python -X utf8 _sq2/check_outputs.py         # schema + markdown + 6 media HEAD checks
python -X utf8 C:/Users/tukum/.codex/skills/verify/scripts/shot.py _sq2/previews.html --out _sq2/shots/previews --presets desktop --full
python -X utf8 C:/Users/tukum/.codex/skills/verify/scripts/shot.py _sq2/media/freecad/viewer_light.html --out _sq2/shots/viewer --presets desktop --full
```

The preview screenshot is `_sq2/shots/previews/desktop.png`; the three diagrams render legibly at pane scale. The 3D-viewer screenshot is `_sq2/shots/viewer/desktop.png`. No site file, `index.html`, `assets/*` or `tests/*` was modified.

Coverage check: all three repos have exact description/URL/homepage, primary language and byte breakdown, tree summary, commit count and recent dates, README/key-file reading, image inventory, and a visual-first pane spec with exact labels and a one-line caption.
