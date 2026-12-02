# sq2-build report — five-pane Sidequest

Date: 2026-12-02 (Asia/Bangkok). Scope: replace the four-pane Sidequest space with Overview, `tah-allotrope`, `tstack`, `freecad-blender` and `reopt-pysam`. No git commit or push was made.

## What changed

| File | Change |
|---|---|
| `assets/repos.js` | Appended `window.TAH`: 50 Sunday-start weeks (346 in-span days) of daily counts, plus totals. Generated from `_sq2/tah-commits.json` by `_sq2/embed_tah.py`; no live API call at runtime. |
| `assets/sidequest.js` | Rewrote the space: kept the Overview body, added the calendar pane and three SVG repo panes, and replaced the old four-pane tilings with five five-pane tilings. 326 lines. |
| `assets/sidequest.css` | Replaced the old repo-row styles with heatmap, month-bar, diagram, caption and stat-chip styles. 80 lines. |
| `media/sq-freecad-aerial.jpg` | Copied `_sq2/media/freecad/exterior_aerial.jpg` (61,449 bytes, the 2026-09-03 Blender render) for the freecad hero frame. |
| `tests/check_sidequest.py` | Rewritten for the five panes: calendar cell counts/sums/levels, month labels, monthly bars, repo links and labels, one caption per repo pane, broken requests, text inside viewBoxes, body overflow, sideways scroll. |
| `tests/check_panes.py` | Sidequest pane id list now has the five new ids. |
| `tests/check_shell.py` | Sidequest opening tiling expectation now matches the two-row opening. |

## Pane design

**Overview** — unchanged content: 23 repos, 3 accounts, 5 languages, one square per repo grouped by account, language mix, and the three profile links. Its layout stays inside the original 3 KPI cards plus chart.

**tah-allotrope** — a GitHub-style contribution calendar built at runtime from the embedded data. 50 week columns by 7 day rows, square cells with a 1-unit gutter, five shading levels (`0` from `--line`, `1–4` from `--accent` at 24 / 45 / 70 / 100 % opacity), month labels at the first week of each month, Mon/Wed/Fri labels, and a Less→More legend. Three KPI cards read **823 contributions**, **179 active days**, **15-day streak**; a monthly bar strip below shows the 13 month totals with the September 176 peak in amber; the footer carries **22 Dec 2025 → 2 Dec 2026**, **34 public commits**, and `github.com/tah-allotrope ↗`. A one-sentence caption explains the shading. 823 is the calendar total in `_sq2/tah-commits.json` (default-branch commits plus issues, pull requests and reviews, including private repos where the profile exposes them); 34 is the authored public-commit floor. The pane labels both and does not claim 823 public commits.

**tstack** — inline 360 × 208 SVG in the site’s diagram palette: `LIVE MACHINE` (`.claude`, `.codex`, `opencode/`, `.hermes`, `.gemini (agy)`) → `sync.py` → `sanitize configs` → `secret scan` → `PUBLIC REPO` (`1,365` entries, `535 .md · 228 .py`, 9 test files, “push only if clean”), with a dashed `restore.py · bootstrap.ps1` return path. Five skill bars use a linear 190-unit track: claude 29, codex 36, opencode 40, hermes 6 (amber, the short bar is the point), agy 33. Chips: 5 harnesses · 144 skills · 1,365 entries · 112 commits.

**freecad-blender** — a proportional partial elevation beside the real exterior render. Seven storeys are drawn bottom-up at 6 px per metre: Ground 3.8, Mezz 3.2, F2–F5 3.4 each, Roof 3.2, with Ground picked out. The render is clipped to a 206 × 122 rounded frame with an `exterior_aerial · Blender 4.1` chip; under it: `4.0 × 25 m plot`, `+20.60 m · 12 rendered views`, and a JSON → compiler → plans → Blender 4.1 → PDF + GLB pipeline. Chips: 7 storeys · 4.0×25 m plot · 204 tests · 12 renders. The pane says Python + Blender, because the GitHub description’s FreeCAD wording is stale per `AGENTS.md`/`activeContext.md`.

**reopt-pysam** — one `DealConfig` fanning into `ONSITE · BTM` (REopt PV + BESS vs EVN TOU → `OnsiteResult`) and `OFFSITE · DPPA` (PySAM + CfD, strike search → `OffsiteDppaResult`), over a shared `VIETNAM LAYER`: 8,760-h EVN TOU, 20% export cap, 0.681 tCO2e/MWh, CIT 20% · 25 yr. Chips: 2 modes · 4 templates · 4-layer tests · 244 commits. The case registry lives in the SVG tooltip, keeping the visible text within the site’s 520-character body limit.

All three repo panes carry the repo URL at the top, one caption line at the bottom, and 4 stat chips; no fabricated screenshots or client figures are used.

## Tilings

The opening tiling is two rows: Overview | tah-allotrope on top (50/50), then tstack | freecad-blender | reopt-pysam below (34/66 split into halves). The four Reshape tilings alternate tall-heatmap/left-column, half-and-half columns, a 55/45 row split and a 45/55 row split. No arrangement gives a pane under 200 × 190 at 1440, and every pane’s body fits without scrolling at 1440, 1280 and 393 px.

## Verification

```
python -X utf8 tests/check_panes.py http://127.0.0.1:8765/index.html      -> 0 failure(s)
python -X utf8 tests/check_shell.py http://127.0.0.1:8765/index.html      -> 0 failure(s)
python -X utf8 tests/check_site.py http://127.0.0.1:8765/index.html       -> 0 failure(s)
python -X utf8 tests/check_media.py http://127.0.0.1:8765/index.html      -> 0 failure(s)
python -X utf8 tests/check_sidequest.py http://127.0.0.1:8765/index.html  -> 0 failure(s)
python -X utf8 .../shot.py 'http://127.0.0.1:8765/index.html?space=sidequest' --out _sq2/shots --presets desktop,phone,phone-landscape
  desktop (1440px): OK
  phone (393px): OK
  phone-landscape (852px): OK
```

`check_sidequest.py` independently confirms: 346 calendar cells, 179 active-day titles, counts summing to 823, month labels present, 13 monthly bars, both repo/profile links, no broken requests, every SVG text inside its viewBox, no pane body overflow, and no sideways scroll on desktop or 393 px.

## Screenshots

- `_sq2/shots/desktop.png` — 1440 × 900, logging-glass dark
- `_sq2/shots/phone.png` — iPhone 15, 393 × 852
- `_sq2/shots/phone-landscape.png` — 852 × 393
- `_sq2/shots/layouts/vim98.png`, `pokedev.png`, `tuitrix.png`, `diffablo.png` — the other four layouts, light and dark
- `_sq2/shots/layouts/phone-vi.png`, `phone-en.png` — Vietnamese and English phone views

Visual QA found and fixed: inverted storey order, month-label collision (`DecJan`), stat-chip truncation, an in-SVG footer colliding with the agy bar, pane-body overflow in short Reshape tiles, and a monthly strip that crowded the heatmap in short panes. The heatmap and diagrams render cleanly in all five layouts; the calendar levels stay readable in both light themes because the ramp uses `--accent` against `--line`.

## Limits

- 823 is GitHub’s profile calendar total; 34 is the public REST commit floor. The split cannot be decomposed without private repos, so the pane labels both and does not claim 823 public commits.
- The freecad GitHub description still says FreeCAD; the pane follows the repo’s own `AGENTS.md` and says Python + Blender.
- `tstack`’s GitHub description says “omp”; the pane uses `agy` from the repo tree.
- Shot.py occasionally captures the app before its initial paint and yields an empty frame; the committed screenshots here are from a clean run after the app had painted. Re-running the same command produced a populated frame.
