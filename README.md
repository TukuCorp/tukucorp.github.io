# tukucorp.github.io

Personal website for Tung Ho (clean energy finance, Vietnam), published via GitHub Pages at [tukucorp.github.io](https://tukucorp.github.io).

The site is a static HTML, CSS, and vanilla JavaScript application with no build step. Desktop visitors get an interactive pane-based sidequest layout with 3D and Allotrope charts; mobile screens default to the PokeDev interactive view with a 151-sprite party bar and touch controls sized down to 320px width.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/architecture-light.svg">
  <img alt="Architecture diagram" src=".github/assets/architecture-light.svg">
</picture>

## Repository layout

| Path | Contents |
|---|---|
| `index.html` | Single-page entry point |
| `assets/` | Modular JS (`app.js`, `panes.js`, `charts3d.js`, `charts-allotrope.js`, `repos.js`, `content.js`, `data.js`) and CSS (`base.css`, `glass.css`, `panes.css`, `reel.css`, `art.css`) |
| `media/` | Sprites and static media assets |
| `tests/` | Python verification suite (`check_site.py`, `check_panes.py`, `check_shell.py`, `check_sidequest.py`, `check_media.py`) |
| `scripts/` | `update_contributions.py`, which refreshes the Sidequest contribution calendar |
| `reports/` | Verification logs and rendered screenshots |

## Local preview and checks

Serve the repository root with any static HTTP server:

```powershell
python -m http.server 8000
```

Open `http://localhost:8000` in a browser.

Run the verification scripts from the repository root:

```powershell
python tests/check_site.py
python tests/check_panes.py
python tests/check_shell.py
python tests/check_sidequest.py
python tests/check_media.py
```

## Refreshing the contribution calendar

```powershell
python scripts/update_contributions.py          # rewrite the data in assets/repos.js
python scripts/update_contributions.py --push   # also run the Sidequest check, commit and push
```

It shows the last year of `tah-allotrope`'s public GitHub calendar. With `--push` it first catches up with `origin/main`, and stops if files are uncommitted, local commits are unpushed, or the check fails.
