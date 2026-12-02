# Brief sq-build: Add Sidequest space below Master Thesis in tukucorp.github.io

Folder: `C:/Users/tukum/Downloads/tukucorp.github.io`.
Output report: `_sq/sq-build-report.md`. Throwaway files go in `_sq/`.
Today is 2026-12-02 (Asia/Bangkok, UTC+7).

Context: This is the user's personal portfolio site (`tukucorp.github.io`). The user wants a new **Sidequest** space added directly below **Master Thesis**, with panes showing the public GitHub repositories under three accounts: `tukucorp`, `tukumalu`, and `tah-allotrope`, styled visually like the other spaces on the site.

Out of scope:
- Do NOT `git commit` or `git push`. Leave changes in the working tree for review.
- Do NOT modify existing spaces (except adding Sidequest below Master Thesis and updating navigation/toc/space-index if other spaces are listed there).
- Do NOT include private repos or invent repo descriptions/metadata.

## Task
1. **Inspect the site structure**: Read `index.html`, `assets/`, and `tests/` to understand:
   - How spaces (especially "Master Thesis" and its siblings) are structured in HTML, CSS, and JS.
   - How panes/cards inside a space are styled, arranged, and made interactive.
   - How navigation, sidebar, space switcher, or tests reference spaces.
2. **Fetch public GitHub repos** for `tukucorp`, `tukumalu`, and `tah-allotrope`:
   - Use Python (`urllib.request` or `requests`) or `gh api` against `https://api.github.com/users/<owner>/repos?per_page=100&type=public` (and handle pagination if >100).
   - Save the raw fetched list to `_sq/repos.json` for audit.
   - Collect for each public repo: `owner`, `name`, `full_name`, `html_url`, `homepage`, `description`, `language`, `stargazers_count`, `fork`, `archived`, `pushed_at`, `topics`.
   - Exclude `tukucorp.github.io` itself only if it's redundant, OR include it if all public repos should be shown — actually include all public repos (and note any forks/archived repos clearly or group/badge them cleanly, matching the site's visual language).
3. **Implement the Sidequest space**:
   - Place the **Sidequest** space directly below **Master Thesis** in `index.html` (and update any space list / nav / JS if other spaces are registered there).
   - Display the public repos under `tukucorp`, `tukumalu`, and `tah-allotrope` as panes visually matching the other spaces on the site.
   - Group or clearly label the three owners (`tukucorp`, `tukumalu`, `tah-allotrope`) in a way that fits the existing space/pane aesthetic cleanly (no generic AI slop, no mismatched fonts/colors).
   - Ensure every repo link opens the real GitHub URL (and homepage link if present).
4. **Verify**:
   - Run any existing test suite in `tests/` and update/add tests if needed so everything passes.
   - Run the screenshot & layout check:
     `python -X utf8 C:/Users/tukum/.gemini/config/skills/verify/scripts/shot.py C:/Users/tukum/Downloads/tukucorp.github.io/index.html --out _sq/shots`
     (check `shot.py --help` first if flags differ).
   - Inspect the output of `shot.py` for any overflow, horizontal scroll, or off-screen controls on desktop and mobile, and fix any issues found.
5. **Write `_sq/sq-build-report.md`**:
   - List all files modified.
   - Summary table of fetched public repos per owner (`tukucorp`, `tukumalu`, `tah-allotrope`) with counts and any exclusions/notes.
   - Test command(s) and pass/fail output.
   - Screenshot check command, output, and paths to generated PNGs.

## Hard rules
1. Do not print or paste huge raw JSON/HTML dumps into the terminal. Use Python scripts to inspect and transform data.
2. UTF-8 for all files (`python -X utf8`, `encoding="utf-8"`). Avoid `$` in shell text where it might expand unexpectedly.
3. Keep code clean, minimal, and consistent with existing conventions in `tukucorp.github.io`.
4. Do NOT commit or push to git.
5. Never call `tools.web_search` or any `default.*` tool directly.

## Done when
- `Sidequest` space is added directly below `Master Thesis` in `index.html` (and any nav/JS).
- All public repos from `tukucorp`, `tukumalu`, and `tah-allotrope` are rendered as panes matching the visual style of other spaces, with real verified URLs from GitHub API.
- Existing tests pass.
- `shot.py` runs cleanly with no overflow/off-screen errors on desktop or mobile.
- `_sq/sq-build-report.md` is written and complete.

## Last action (mandatory)
When finished, as your very last action run:
hc send t108 "sq-build finished: <summary of repo counts and verification>, report _sq/sq-build-report.md"
