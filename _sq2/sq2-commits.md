# sq2-commits — `tah-allotrope` contribution frequency

Fetched 2026-12-02T10:23:45Z (17:23 Asia/Bangkok). Machine-readable data: `_sq2/tah-commits.json` (19.8 KB). Scripts that produced it: `_sq2/fetch_commits.py`, checks in `_sq2/verify_calendar.py` and `_sq2/verify_profile.py`.

## Headline numbers

| Metric | Value |
|---|---|
| Account created | 2025-12-22 08:33:58 UTC |
| Date range covered | 2025-12-22 → 2026-12-02 (346 days) |
| Total contributions | **823** |
| Active days | **179** (51.7% of the span) |
| Average per day | 2.38 (4.60 per active day) |
| Busiest day | **106** on 2026-09-11 |
| Longest streak | **15 days**, 2026-11-18 → 2026-12-02 (still running) |
| Public commits (REST) | 34 across 4 public repos |
| Heatmap columns | 50 Sunday-start weeks, 346 in-span days |

All figures above come from the GitHub contributions calendar and REST API, both fetched 2026-12-02. VERIFIED for 2026-09-11: raw tooltip `106 contributions on September 11th.` on `https://github.com/users/tah-allotrope/contributions?from=2026-01-01&to=2026-12-02` (fetched 2026-12-02).

## Monthly contributions

| Month | Contributions |
|---|---:|
| 2025-12 (from 22nd) | 1 |
| 2026-01 | 0 |
| 2026-02 | 78 |
| 2026-03 | 45 |
| 2026-04 | 25 |
| 2026-05 | 51 |
| 2026-06 | 58 |
| 2026-07 | 44 |
| 2026-08 | 77 |
| 2026-09 | 176 |
| 2026-10 | 122 |
| 2026-11 | 141 |
| 2026-12 (to 2nd) | 5 |

Weekday totals over the same span: Mon 133, Tue 50, Wed 110, Thu 98, Fri 200, Sat 152, Sun 80. Work clusters late in the week; Tuesday is the quiet day.

Top days: 2026-09-11 (106), 2026-10-12 (40), 2026-09-12 (30), 2026-11-21 (20), 2026-11-23 (18), 2026-11-18 (15).

## Public repos and commits

VERIFIED via `https://api.github.com/users/tah-allotrope/repos?per_page=100&type=public` and `https://api.github.com/repos/tah-allotrope/<repo>/commits?per_page=100&author=tah-allotrope` (fetched 2026-12-02):

| Repo | Commits by user | Latest commit | Last push | Fork |
|---|---:|---|---|---|
| pdp8-backer-map | 24 | 2026-11-26 | 2026-11-26 | no |
| bidv-next-week | 5 | 2026-11-26 | 2026-11-26 | no |
| hp-plan-review | 3 | 2026-11-22 | 2026-11-22 | no |
| dppa-deal-room | 2 | 2026-10-13 | 2026-10-13 | no |
| **Total** | **34** | | | |

No repo hit the 2,000-commit pagination cap; every result set was under 100 commits, so per-repo counts are complete for public repos.

## How the data was fetched

1. Contributions calendar: `https://github.com/users/tah-allotrope/contributions?from=<year>-01-01&to=<year>-12-31`, parsed with Python `urllib.request`. Each `<td>` gave `data-date` and `data-level`; each `<tool-tip for="<cell id>">` gave the exact count (`106 contributions on ...` or `No contributions on ...`). Two year requests, 365 cells and 365 tooltips each.
2. Repos: public repo list, then commit history per repo filtered with `author=tah-allotrope`, using the `gh` CLI token in an `Authorization` header to stay inside the 5,000/hour limit.
3. Aggregation: daily counts summed into Sunday-start weeks, months, weekday totals, streaks, and per-repo totals.

Two GitHub quirks shaped the output:

- The 2026 request with `to=2026-12-02` still returned a full 365-cell year through 2026-12-31, zero-filled after today. All cells after 2026-12-02 are flagged `outside: true` in the JSON and excluded from totals.
- GitHub assigns `data-level` per queried range. The single 2025 contribution (2025-12-22) came back as level 4 because it was the maximum in that year's query. Levels were therefore recomputed once over the merged span from quartiles of non-zero daily counts (thresholds: 1, 2, 5), giving 167 zero days and 53/42/47/37 days at levels 1–4. The raw per-range levels are not stored.

## Reading `tah-commits.json`

`weeks` is the heatmap: 50 entries, each `{week_start (Sunday), total, days[7]}`, every day `{date, count, level, outside?}`. `monthly`, `top_days`, `by_repo`, `calendar_requests`, and the headline scalars sit alongside. `total_contributions` (823) is the calendar number; `total_commits_api` (34) is authored commits in public repos only.

## Limits and confidence

- **823 vs 34.** The calendar counts commits on default branches plus issues, pull requests, and reviews, including activity in private repos when the profile setting allows it. The public REST scan can only see 4 repos and 34 authored commits. The gap cannot be decomposed without access to the private repos, so treat 823 as the profile-level signal and 34 as the public-commit floor. VERIFIED: both numbers; NOT VERIFIED: their private/public split.
- Contributions to non-default branches are not counted by GitHub's calendar, so this undercounts total Git activity.
- The account is young (created 2025-12-22), so there is no multi-year seasonality to show; the full active span is only 346 days.
- `data-level` is a display scale, not a count. Use `count` for any numeric label; use `level` only for cell shading.
