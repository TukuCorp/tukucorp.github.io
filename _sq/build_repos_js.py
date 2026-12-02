"""Turn the slim API dump into assets/repos.js (site data, no runtime fetch)."""
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OWNERS = ["tukucorp", "tukumalu", "tah-allotrope"]


def main():
    slim = json.loads((ROOT / "_sq" / "repos-slim.json").read_text(encoding="utf-8"))
    accounts = []
    total = 0
    for login in OWNERS:
        rows = []
        for r in slim[login]:
            site = r.get("homepage") or ""
            rows.append({
                "name": r["name"],
                "url": r["html_url"],
                "site": site if site.startswith("http") else None,
                "desc": (r.get("description") or "").strip() or None,
                "lang": r.get("language"),
                "stars": r.get("stargazers_count", 0),
                "fork": bool(r.get("fork")),
                "archived": bool(r.get("archived")),
                "pushed": (r.get("pushed_at") or "")[:7],
                "topics": r.get("topics") or [],
            })
        rows.sort(key=lambda r: r["pushed"], reverse=True)
        total += len(rows)
        accounts.append({"login": login, "url": "https://github.com/" + login, "repos": rows})
    data = {"fetched": date(2026, 12, 2).isoformat(), "total": total, "accounts": accounts}
    body = json.dumps(data, indent=1, ensure_ascii=False)
    out = ROOT / "assets" / "repos.js"
    out.write_text("/* Public GitHub repositories, fetched from api.github.com on 2026-12-02. */\nwindow.REPOS = " + body + ";\n", encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}: {total} repos across {len(accounts)} accounts, {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
