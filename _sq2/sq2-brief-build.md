# Brief sq2-build: Redesign Sidequest space (Overview + tah-allotrope heatmap + 3 visual repo panes)

Folder: `C:/Users/tukum/Downloads/tukucorp.github.io`.
Inputs: `_sq2/tah-commits.json`, `_sq2/sq2-commits.md`, `_sq2/repos-detail.json`, `_sq2/sq2-repos.md`.
Output report: `_sq2/sq2-build-report.md`. Throwaway files go in `_sq2/`.
Today is 2026-12-02 (Asia/Bangkok, UTC+7).

Context: Update the `05 Sidequest` space in `tukucorp.github.io` to have **5 panes** instead of 4:
1. **Overview** — keep the existing Overview pane (totals, repo squares per account, language mix, profile links).
2. **tah-allotrope** — show a **GitHub-profile-style commit frequency / contribution heatmap** using the real fetched data in `_sq2/tah-commits.json` (levels 0-4, crisp grid, month labels, key stats like 823 contributions / active days / date range, and link to `https://github.com/tah-allotrope`).
3. **tstack** — visual-first pane for `tukucorp/tstack` (more visuals: inline SVG diagram/chart/visuals than words, grounded strictly in `_sq2/sq2-repos.md` and `_sq2/repos-detail.json`, 1 short caption line, link to repo).
4. **freecad-blender** — visual-first pane for `tukucorp/freecad-blender` (more visuals: inline SVG diagram/chart/visuals than words, grounded strictly in `_sq2/sq2-repos.md` and `_sq2/repos-detail.json`, 1 short caption line, link to repo).
5. **reopt-pysam** — visual-first pane for `tukucorp/reopt-pysam` (more visuals: inline SVG diagram/chart/visuals than words, grounded strictly in `_sq2/sq2-repos.md` and `_sq2/repos-detail.json`, 1 short caption line, link to repo).

Out of scope:
- Do NOT `git commit` or `git push`.
- Do NOT break the mobile header spacing fix (`>=14px` gap between LinkedIn link and space dropdown).
- Do NOT invent metrics, commit counts, or repo features not in `_sq2/`.

## Task
1. Read `_sq2/tah-commits.json`, `_sq2/sq2-commits.md`, `_sq2/repos-detail.json`, `_sq2/sq2-repos.md`, and the existing `assets/sidequest.js`, `assets/sidequest.css`, `assets/repos.js`, and `tests/check_sidequest.py`.
2. Embed the compact `tah-allotrope` contribution calendar data into `assets/repos.js` (or `assets/sidequest.js`) so the site works offline and in tests without live API calls.
3. Implement the 5 panes in `assets/sidequest.js` and `assets/sidequest.css`:
   - Keep `Overview` intact.
   - Build the `tah-allotrope` GitHub-style contribution heatmap (responsive, crisp in all 5 themes/layouts and dark/light modes, no horizontal overflow on desktop or 393px phone).
   - Build the 3 visual-first repo panes (`tstack`, `freecad-blender`, `reopt-pysam`) using clean inline SVGs (or repo images copied into `media/` if any exist and fit cleanly) that match the site's existing diagram aesthetic (see Allotrope's SVG panes in `assets/content.js`). Keep prose minimal (1 short caption line + concise diagram labels).
   - Provide 5 clean Reshape tilings for the 5 panes.
4. Update `tests/check_sidequest.py` (and `check_panes.py` / `check_shell.py` / `check_site.py` if pane counts/names changed) so all 5 test suites pass with `0 failure(s)`.
5. Run `shot.py` on `http://127.0.0.1:8765/index.html?space=sidequest` for `desktop`, `phone`, and `phone-landscape` (`--out _sq2/shots`) and visually inspect the generated PNGs to ensure the heatmap and 3 visual panes look crisp, legible, and free of overflow/clipping.
6. Write `_sq2/sq2-build-report.md` summarizing files changed, visual design of each pane, test outputs, and screenshot paths.

## Hard rules
1. Do not print or paste huge raw JSON/HTML dumps into the terminal.
2. UTF-8 for all files (`python -X utf8`, `encoding="utf-8"`).
3. Do NOT commit or push to git.
4. Never call `tools.web_search` or any `default.*` tool directly.

## Done when
- `05 Sidequest` has 5 panes: `Overview`, `tah-allotrope` (GitHub-style commit heatmap), `tstack`, `freecad-blender`, `reopt-pysam` (all 3 visual-first).
- All 5 test suites (`check_panes.py`, `check_shell.py`, `check_site.py`, `check_media.py`, `check_sidequest.py`) exit 0 with `0 failure(s)`.
- `shot.py` exits OK on desktop 1440, phone 393, and phone-landscape 852 (`_sq2/shots/`).
- `_sq2/sq2-build-report.md` is written.

## Last action (mandatory)
When finished, run:
hc send t108 "sq2-build finished: 5-pane Sidequest (Overview, tah-allotrope heatmap, tstack, freecad-blender, reopt-pysam), all tests 0 failures, shot.py OK -> _sq2/shots/, report _sq2/sq2-build-report.md"
