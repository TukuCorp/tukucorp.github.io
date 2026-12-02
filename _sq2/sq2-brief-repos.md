# Brief sq2-repos: Research tstack, freecad-blender, and reopt-pysam for visual-first panes

Folder: `C:/Users/tukum/Downloads/tukucorp.github.io`.
Output files: `_sq2/repos-detail.json` and `_sq2/sq2-repos.md`. Throwaway files and any downloaded repo images go in `_sq2/`.
Today is 2026-12-02 (Asia/Bangkok, UTC+7).

Context: We are redesigning the `05 Sidequest` space in `tukucorp.github.io`. Three panes will showcase three specific repos under `tukucorp`: `tstack`, `freecad-blender`, and `reopt-pysam` using **more visuals (diagrams, charts, images/SVGs) than words**, matching the site's visual language (like the inline SVG diagrams in Allotrope's `Clean heat + EE`, `Hai Phong GHG + BAU`, and `Vietnam since 2018` panes). Another agent (`sq2-commits`) is fetching `tah-allotrope` commit frequency; stay strictly on these three repos.

Out of scope:
- Do NOT edit any site files (`index.html`, `assets/*`, `tests/*`).
- Do NOT fetch `tah-allotrope` commit frequency.

## Task
For each of the 3 repos (`tukucorp/tstack`, `tukucorp/freecad-blender`, `tukucorp/reopt-pysam`):
1. Fetch via GitHub API (`https://api.github.com/repos/tukucorp/<repo>`, `/readme`, `/git/trees/HEAD?recursive=1`, `/languages`, `/commits?per_page=10`):
   - Exact description, URL, homepage (if any), primary language, language byte breakdown, file tree summary, commit count/recent dates.
   - Read the README and key top-level files to understand what the project actually does, its architecture/pipeline/workflow, and any real numbers/components.
   - Check if the repo already contains images/screenshots/SVGs/HTML previews we can reference or copy into `media/`.
2. For each repo, design a **visual-first pane spec** (fewer words, more visuals):
   - Propose 1 primary visual per pane (e.g., an inline SVG architecture/pipeline diagram, chart, or repo screenshot) that accurately reflects the real repo's structure/workflow, with exact node labels and real facts (no invented metrics or features).
   - Keep caption/prose to 1 short line (matching Allotrope's panes like "Apparel supplier decarbonisation: pick facilities, verify technically, find financing.").
3. Save structured data to `_sq2/repos-detail.json` and write the full visual brief to `_sq2/sq2-repos.md` (with VERIFIED/NOT FOUND labels and GitHub URLs).

## Hard rules
1. Never invent features, metrics, or pipeline stages not present in the actual repo.
2. Do not dump raw JSON/HTML to the terminal; parse with Python scripts (`python -X utf8`, `encoding="utf-8"`).
3. Never call `tools.web_search` or any `default.*` tool directly.

## Done when
- `_sq2/repos-detail.json` and `_sq2/sq2-repos.md` cover all 3 repos (`tstack`, `freecad-blender`, `reopt-pysam`) with verified facts, any found images, and concrete visual-first pane specs.

## Last action (mandatory)
When finished, run:
hc send t108 "sq2-repos finished: 3 repos researched, files _sq2/repos-detail.json and _sq2/sq2-repos.md"
