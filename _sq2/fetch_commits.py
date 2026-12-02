import json, re, statistics, subprocess, sys, urllib.request, urllib.error
from datetime import datetime, date, timedelta, timezone

USER = "tah-allotrope"
OUT = "C:/Users/tukum/Downloads/tukucorp.github.io/_sq2/tah-commits.json"
UA = "sq2-commits-fetch/1.0"


def token():
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception:
        return ""


TOKEN = token()


def get(url, accept="application/vnd.github+json"):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": accept,
    })
    if TOKEN and "api.github.com" in url:
        req.add_header("Authorization", "Bearer " + TOKEN)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace"), dict(r.headers)


def get_json(url):
    body, headers = get(url)
    return json.loads(body), headers


# ---------- contributions calendar ----------
def fetch_calendar(start, end):
    url = f"https://github.com/users/{USER}/contributions?from={start}&to={end}"
    html, _ = get(url, accept="text/html")
    cells = []
    for tag in re.findall(r'<td[^>]*>', html):
        dm = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', tag)
        lm = re.search(r'data-level="(\d)"', tag)
        im = re.search(r'id="([^"]+)"', tag)
        if dm and lm and im:
            cells.append((dm.group(1), lm.group(1), im.group(1)))
    tips = {}
    for fid, text in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>(.*?)</tool-tip>', html, re.S):
        txt = re.sub(r'<[^>]+>', '', text).strip()
        m = re.match(r'(\d+|No)\s+contribution', txt)
        if m:
            tips[fid] = 0 if m.group(1) == "No" else int(m.group(1))
        else:
            m2 = re.match(r'(\d+)', txt)
            tips[fid] = int(m2.group(1)) if m2 else 0
    out = {}
    for d, lvl, fid in cells:
        out[d] = {"count": tips.get(fid, 0), "level": int(lvl)}
    return out, len(cells), len(tips), url, html


# ---------- repos ----------
def list_repos():
    repos, page = [], 1
    while True:
        url = f"https://api.github.com/users/{USER}/repos?per_page=100&type=public&sort=pushed&page={page}"
        batch, _ = get_json(url)
        if not isinstance(batch, list) or not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
        if page > 10:
            break
    return repos


def commit_dates(repo, max_pages=20):
    dates, page, truncated = [], 1, False
    while page <= max_pages:
        url = (f"https://api.github.com/repos/{USER}/{repo}/commits"
               f"?per_page=100&author={USER}&page={page}")
        try:
            batch, headers = get_json(url)
        except urllib.error.HTTPError as e:
            if e.code in (409, 404):  # empty repo
                return dates, False, e.code
            raise
        if not isinstance(batch, list) or not batch:
            break
        for c in batch:
            try:
                dates.append(c["commit"]["author"]["date"])
            except Exception:
                pass
        if len(batch) < 100:
            break
        page += 1
    else:
        truncated = True
    return dates, truncated, 200


def main():
    user, _ = get_json(f"https://api.github.com/users/{USER}")
    created = user.get("created_at", "")
    start_year = int(created[:4]) if created[:4].isdigit() else 2020
    today = date(2026, 12, 2)

    calendar = {}
    requested = []
    for y in range(start_year, today.year + 1):
        s = f"{y}-01-01"
        e = f"{y}-12-31" if y < today.year else today.isoformat()
        try:
            got, ncells, ntips, url, html = fetch_calendar(s, e)
            calendar.update(got)
            requested.append({"range": [s, e], "cells": ncells, "tooltips": ntips, "url": url})
            print(f"calendar {s}..{e}: cells={ncells} tips={ntips} days={len(got)}")
        except Exception as ex:
            print(f"calendar {s}..{e} FAILED: {ex}")
            requested.append({"range": [s, e], "error": str(ex), "url": f"https://github.com/users/{USER}/contributions?from={s}&to={e}"})

    if not calendar:
        sys.exit("no calendar data")

    # Account created 2025-12-22; GitHub returns zero-filled cells for the whole
    # requested year (and even future days), so restrict to the real lifespan.
    created_day = created[:10] if len(created) >= 10 else min(calendar)
    span_start = max(min(calendar), created_day)
    span_end = today.isoformat()
    calendar = {k: v for k, v in calendar.items() if span_start <= k <= span_end}
    print(f"span {span_start}..{span_end} days={len(calendar)}")

    # GitHub assigns levels per queried range (a lone contribution in the 2025
    # query came back as level 4). Recompute one consistent quartile scale over
    # the merged span so the heatmap does not lie at the seams.
    nz = sorted(v["count"] for v in calendar.values() if v["count"] > 0)
    q1, q2, q3 = statistics.quantiles(nz, n=4)

    def level(c):
        if c <= 0:
            return 0
        if c <= q1:
            return 1
        if c <= q2:
            return 2
        if c <= q3:
            return 3
        return 4

    for v in calendar.values():
        v["level"] = level(v["count"])

    repos = list_repos()
    print(f"repos: {len(repos)}")
    by_repo = []
    commit_day_counts = {}
    total_commits = 0
    for r in repos:
        name = r["name"]
        dates, truncated, status = commit_dates(name)
        if status != 200:
            by_repo.append({"repo": name, "commits": None, "status": f"http {status}"})
            continue
        days = {}
        for d in dates:
            day = d[:10]
            days[day] = days.get(day, 0) + 1
            commit_day_counts[day] = commit_day_counts.get(day, 0) + 1
        total_commits += len(dates)
        by_repo.append({
            "repo": name,
            "commits": len(dates),
            "latest_commit": max(dates)[:10] if dates else None,
            "pushed_at": (r.get("pushed_at") or "")[:10] or None,
            "fork": bool(r.get("fork")),
            "truncated": truncated,
        })
        print(f"  {name}: {len(dates)} commits{' (truncated)' if truncated else ''}")

    days_sorted = sorted(calendar)
    start, end = days_sorted[0], days_sorted[-1]
    total_contrib = sum(v["count"] for v in calendar.values())
    active_days = sum(1 for v in calendar.values() if v["count"] > 0)
    max_day = max(calendar.items(), key=lambda kv: kv[1]["count"])

    # streaks over the contiguous calendar span (missing days treated as 0)
    d0 = date.fromisoformat(start)
    d1 = date.fromisoformat(end)
    longest = cur = best_end = 0
    cur_start = best_start = best_end = None
    cur_start = d0
    d = d0
    while d <= d1:
        c = calendar.get(d.isoformat(), {"count": 0})["count"]
        if c > 0:
            cur += 1
            if cur == 1:
                cur_start = d
            if cur > longest:
                longest, best_start, best_end = cur, cur_start, d
        else:
            cur = 0
        d += timedelta(days=1)

    # weeks: Sunday-start columns, full span
    first_sunday = d0 - timedelta(days=(d0.weekday() + 1) % 7)
    weeks = []
    wstart = first_sunday
    while wstart <= d1:
        days = []
        wsum = 0
        for i in range(7):
            dd = wstart + timedelta(days=i)
            key = dd.isoformat()
            c = calendar.get(key)
            if c is None:
                days.append({"date": key, "count": 0, "level": 0, "outside": True})
            else:
                days.append({"date": key, "count": c["count"], "level": c["level"]})
                wsum += c["count"]
        weeks.append({"week_start": wstart.isoformat(), "total": wsum, "days": days})
        wstart += timedelta(days=7)

    top_days = sorted(calendar.items(), key=lambda kv: -kv[1]["count"])[:14]
    monthly = {}
    for k, v in calendar.items():
        monthly[k[:7]] = monthly.get(k[:7], 0) + v["count"]

    data = {
        "user": USER,
        "source": [
            f"https://github.com/users/{USER}/contributions (per-year ranges, HTML data-level + tool-tip counts)",
            f"https://api.github.com/users/{USER}/repos?per_page=100&type=public",
            f"https://api.github.com/repos/{USER}/<repo>/commits?per_page=100&author={USER}",
        ],
        "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "account_created": created,
        "date_range": {"start": start, "end": end},
        "total_contributions": total_contrib,
        "total_commits_api": total_commits,
        "active_days": active_days,
        "days_in_span": (d1 - d0).days + 1,
        "max_day": {"date": max_day[0], "count": max_day[1]["count"]},
        "longest_streak": {"days": longest,
                           "start": best_start.isoformat() if best_start else None,
                           "end": best_end.isoformat() if best_end else None},
        "level_rule": {"method": "quartiles of non-zero daily counts over merged span",
                       "thresholds": [q1, q2, q3]},
        "weeks": weeks,
        "monthly": monthly,
        "top_days": [{"date": k, "count": v["count"]} for k, v in top_days],
        "by_repo": sorted([b for b in by_repo if b.get("commits")], key=lambda b: -b["commits"]),
        "repos_empty_or_error": [b for b in by_repo if not b.get("commits")],
        "calendar_requests": requested,
        "notes": [
            "Contributions calendar counts include commits on default branches, plus issues, PRs and reviews (GitHub's definition).",
            "total_commits_api counts only commits authored by the user, across all public repos, via REST; may differ from calendar totals.",
            "Weeks are Sunday-start columns like GitHub's heatmap.",
        ],
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

    print(json.dumps({k: data[k] for k in ["date_range", "total_contributions", "total_commits_api",
                                           "active_days", "days_in_span", "max_day", "longest_streak"]}, indent=1))
    print("monthly:", json.dumps(monthly))
    print("weeks:", len(weeks), "repos:", len(data["by_repo"]))
    print("top repos:", [(b["repo"], b["commits"], b["pushed_at"]) for b in data["by_repo"][:12]])


if __name__ == "__main__":
    main()
