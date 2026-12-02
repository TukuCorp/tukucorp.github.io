import json
from datetime import date, timedelta

d = json.load(open("C:/Users/tukum/Downloads/tukucorp.github.io/_sq2/tah-commits.json", encoding="utf-8"))
days = [x for w in d["weeks"] for x in w["days"] if not x.get("outside")]

assert len(days) == d["days_in_span"] == 346, len(days)
assert sum(x["count"] for x in days) == d["total_contributions"] == 823
assert sum(1 for x in days if x["count"] > 0) == d["active_days"] == 179
assert max(x["count"] for x in days) == d["max_day"]["count"] == 106
assert d["max_day"]["date"] == "2026-09-11"
assert sum(d["monthly"].values()) == 823
assert sum(b["commits"] for b in d["by_repo"]) == d["total_commits_api"] == 34
assert d["date_range"] == {"start": "2025-12-22", "end": "2026-12-02"}
assert len(d["weeks"]) == 50
assert all(len(w["days"]) == 7 for w in d["weeks"])
assert all(w["total"] == sum(x["count"] for x in w["days"] if not x.get("outside")) for w in d["weeks"])
assert all(x["level"] == 0 for x in days if x["count"] == 0)

s = d["longest_streak"]
run, best, cur = 0, 0, date.fromisoformat(s["start"])
while cur <= date.fromisoformat(s["end"]):
    n = next(x["count"] for x in days if x["date"] == cur.isoformat())
    run = run + 1 if n > 0 else 0
    best = max(best, run)
    cur += timedelta(days=1)
assert best == s["days"] == 15, (best, s)

print("OK: 823 contributions, 179 active days, max 106, streak 15, 50 weeks, 34 public commits, monthly+weekly sums tie")
