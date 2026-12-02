# sq-build report: Sidequest space

Built 2026-12-02 (Asia/Bangkok). Changes are in the working tree only: no commit, no push.

## What changed

| File | Change |
| --- | --- |
| `index.html` | Loads `repos.js`, `sidequest.js`, `sidequest.css`; adds the Sidequest Win98 shortcut, the diffablo HUD slot 5, the third account in the footer, and updates the OG description. |
| `assets/repos.js` | New. Static snapshot of the 23 public repos, generated from the API dump. |
| `assets/sidequest.js` | New. Defines the fifth space: overview pane plus one pane per account, 23 linked repo rows, five tilings for Reshape. |
| `assets/sidequest.css` | New. Repo-row, language-bar and overview styles using the existing theme tokens. |
| `assets/content.js` | Registers `window.SIDEQUEST` after Master Thesis. |
| `assets/arrange.js` | `Arrange.all` returns `space.tilings` when a space supplies its own five arrangements. |
| `assets/app.js` | Diffablo HUD meta text now says 5 spaces (EN and VI). |
| `tests/check_panes.py`, `tests/check_shell.py`, `tests/check_site.py` | Fifth space added to the space registry, opening-column expectation and name list. |
| `tests/check_sidequest.py` | New. Verifies every row link against `window.REPOS`, per-owner counts, no scroll, no sideways scroll, on desktop and phone. |
| `_sq/fetch_repos.py`, `_sq/build_repos_js.py`, `_sq/repos.json`, `_sq/repos-slim.json` | Fetch/audit/build helpers and raw API data. |

Sidequest is listed as `05 Sidequest` directly below `04 Master Thesis` in the sidebar, the space picker and Alt+5. The Win98 shortcut wall and the diffablo action belt (slot 5) follow the same order.

## Public repos fetched

Source: `https://api.github.com/users/<owner>/repos?per_page=100&type=public`, fetched 2026-12-02. No private repos, no invented descriptions. 23 repos total; none excluded, none archived.

| Account | Public repos | Forks | Archived | Languages | Newest push | Notes |
| --- | ---: | ---: | ---: | --- | --- | --- |
| `tukucorp` | 12 | 0 | 0 | HTML, JavaScript, Python, C, TypeScript | 2026-12-01 | Includes `tukucorp.github.io`; 4 repos have a homepage link. |
| `tukumalu` | 7 | 1 | 0 | HTML, JavaScript, Python, none | 2026-11-18 | `datasharing` is a fork and carries a FORK badge; it has no language. |
| `tah-allotrope` | 4 | 0 | 0 | HTML, JavaScript | 2026-11-26 | |
| **Total** | **23** | **1** | **0** | **5 + 1 without language** | | 0 stars across the set. |

Language mix: HTML 15, JavaScript 3, Python 2, C 1, TypeScript 1, no language 1.

## The space

Four panes: `Overview` (totals, one square per repo grouped by account, language mix, profile links), then `tukucorp`, `tukumalu` and `tah-allotrope`. The opening tiling puts Overview over tah-allotrope on the left, with the two larger accounts as full-height columns; Reshape offers four more tilings that keep the 12-row column readable.

Repos are rows inside their account pane, using the same mono type, hairline borders and hover states as the rest of the site. Every row opens the repo's real `html_url`; rows with a GitHub `homepage` get a second `↗` link. This keeps all 23 repos usable at once: 23 separate 220x170 frames would fall below the site's own minimum pane size and break the Reshape/overflow checks.

A pane-per-repo layout was prototyped from the same data (`_sq/wall-preview.html`, screenshot `_sq/wall-preview.png`) before choosing the account panes. At the site's pane sizes the 23 frames read as mostly empty boxes and lose the density of the other spaces. The three account panes are the reading in the brief's own intro ("panes showing the public GitHub repositories under three accounts"), and they label each owner directly in its pane header.

Data is a static snapshot so the site keeps working offline and in tests. Refresh with:

```
python -X utf8 _sq/fetch_repos.py
python -X utf8 _sq/build_repos_js.py
```

## Tests

All run from the repo root with `python -X utf8`; every suite exits 0.

| Command | Result |
| --- | --- |
| `tests/check_panes.py` | `0 failure(s)` (5 spaces x 5 layouts, desktop and phone) |
| `tests/check_shell.py` | `0 failure(s)` (header, opening columns, 5 Reshape arrangements per space, reopening, keys) |
| `tests/check_site.py` | `0 failure(s)` (contrast, no sideways scroll, pane overflow, media) |
| `tests/check_media.py` | `0 failure(s)` |
| `tests/check_sidequest.py` | `0 failure(s)` (23 unique links, 12/7/4 rows, no scroll, desktop and phone) |

## Screenshot check

The brief's exact command, on the site root with no query:

```
python -X utf8 C:/Users/tukum/.gemini/config/skills/verify/scripts/shot.py C:/Users/tukum/Downloads/tukucorp.github.io/index.html --out _sq/shots
phone (393px): OK -> _sq\shots\phone.png
phone-landscape (852px): OK -> _sq\shots\phone-landscape.png
desktop (1440px): OK -> _sq\shots\desktop.png
```

The space itself, with `?space=sidequest` on a local server (`127.0.0.1:8765`), returned OK for the same three presets in `_sq/shots-sidequest/`:

```
desktop (1440px): OK -> _sq\shots-sidequest\desktop.png
phone (393px): OK -> _sq\shots-sidequest\phone.png
phone-landscape (852px): OK -> _sq\shots-sidequest\phone-landscape.png
```

Per-layout desktop screenshots plus an overflow probe (`_sq/shot_layouts.py`) reported `scrollWidth == 1440`, no off-screen controls and no pane-body scroll for logging-glass, tuitrix, pokedev, vim98 and diffablo:

- `_sq/shots-sidequest/logging-glass/desktop.png`
- `_sq/shots-sidequest/tuitrix/desktop.png`
- `_sq/shots-sidequest/pokedev/desktop.png`
- `_sq/shots-sidequest/vim98/desktop.png`
- `_sq/shots-sidequest/diffablo/desktop.png`

EN and VI were both checked for the tightest diffablo arrangement: `scrollHeight == clientHeight` in every case.

## Limits

- GitHub data is the 2026-12-02 snapshot; a repo added or renamed later will not appear until the two build commands above are rerun.
- Unauthenticated API use (3 requests); no rate-limit issues were hit.
- Working tree only. `git status` shows the modified and added files; nothing is staged, committed or pushed.
