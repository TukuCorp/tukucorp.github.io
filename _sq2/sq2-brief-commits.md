# Brief sq2-commits: Fetch real commit frequency data for tah-allotrope

Folder: `C:/Users/tukum/Downloads/tukucorp.github.io`.
Output files: `_sq2/tah-commits.json` and `_sq2/sq2-commits.md`. Throwaway files go in `_sq2/`.
Today is 2026-12-02 (Asia/Bangkok, UTC+7).

Context: We are redesigning the `05 Sidequest` space in `tukucorp.github.io`. One pane (`tah-allotrope`) will display a GitHub-profile-style commit frequency / contribution heatmap. Another agent (`sq2-repos`) is researching `tstack`, `freecad-blender`, and `reopt-pysam`; stay strictly on `tah-allotrope` commit frequency.

Out of scope:
- Do NOT edit any site files (`index.html`, `assets/*`, `tests/*`).
- Do NOT research `tstack`, `freecad-blender`, or `reopt-pysam`.

## Task
1. Fetch real commit/contribution frequency for GitHub user `tah-allotrope`:
   - First try fetching the public GitHub profile contributions calendar HTML (`https://github.com/users/tah-allotrope/contributions`) with Python `urllib.request` (parsing `data-date` and `data-level` / tooltip counts).
   - Also fetch commit histories across all public repos of `tah-allotrope` via `https://api.github.com/users/tah-allotrope/repos?per_page=100&type=public` and `https://api.github.com/repos/tah-allotrope/<repo>/commits?per_page=100` (paginated if needed) so we have exact commit dates, counts per day/week, active streak/totals, and per-repo breakdown.
2. Save a clean, compact JSON file `_sq2/tah-commits.json` containing:
   - `source`, `fetched_at`, `date_range` (start, end)
   - `total_contributions` (or `total_commits`), `active_days`, `max_day_count`, `longest_streak` (if computable)
   - `weeks`: array of weeks (e.g. last 26 or 52 weeks, or the full active span), each with 7 days `{date, count, level}` (level 0-4 like GitHub)
   - `by_repo`: per-repo commit count and latest push date
3. Write `_sq2/sq2-commits.md` summarizing the method, exact counts, date range, and any API/scraping limits (label claims VERIFIED with URL and date, or NOT FOUND if unavailable).

## Hard rules
1. Never invent commit counts or dates. Use only real fetched data.
2. Do not dump raw HTML/JSON to the terminal; parse with Python scripts (`python -X utf8`, `encoding="utf-8"`).
3. Never call `tools.web_search` or any `default.*` tool directly.

## Done when
- `_sq2/tah-commits.json` exists, is valid JSON, and has real daily/weekly commit data for `tah-allotrope`.
- `_sq2/sq2-commits.md` is written with verified counts and URLs.

## Last action (mandatory)
When finished, run:
hc send t108 "sq2-commits finished: <total commits/contributions, date range>, files _sq2/tah-commits.json and _sq2/sq2-commits.md"
