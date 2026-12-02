"""Fetch public repos for the three accounts and save raw JSON plus a small summary."""
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OWNERS = ["tukucorp", "tukumalu", "tah-allotrope"]
UA = {"User-Agent": "tukucorp-site-build", "Accept": "application/vnd.github+json"}


def fetch(owner):
    out = []
    page = 1
    while True:
        url = f"https://api.github.com/users/{owner}/repos?per_page=100&type=public&page={page}"
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as resp:
            batch = json.load(resp)
        out.extend(batch)
        if len(batch) < 100:
            return out
        page += 1


def keep(r):
    return {k: r.get(k) for k in (
        "name", "full_name", "html_url", "homepage", "description", "language",
        "stargazers_count", "fork", "archived", "pushed_at", "topics", "forked_from",
    )}


def main():
    raw, slim = {}, {}
    for owner in OWNERS:
        rows = fetch(owner)
        raw[owner] = rows
        slim[owner] = [keep(r) for r in rows]
        forks = sum(1 for r in rows if r.get("fork"))
        archived = sum(1 for r in rows if r.get("archived"))
        print(f"{owner}: {len(rows)} public repos, {forks} forks, {archived} archived")
        for r in rows:
            print(f"  {r['name']:<40} {r.get('language') or '-':<12} stars={r.get('stargazers_count', 0)}")
    (ROOT / "repos.json").write_text(json.dumps(raw, indent=1, ensure_ascii=False), encoding="utf-8")
    (ROOT / "repos-slim.json").write_text(json.dumps(slim, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
