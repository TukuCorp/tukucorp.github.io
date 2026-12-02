"""Browser checks for the Sidequest space: every public repo is a working link, nothing overflows.

    python -X utf8 tests/check_sidequest.py [base-url]

Defaults to the local index.html. Exit 1 on any failure.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BASE = sys.argv[1] if len(sys.argv) > 1 else (ROOT / "index.html").as_uri()
PHONE, DESKTOP = {"width": 393, "height": 852}, {"width": 1440, "height": 900}

failures = []


def check(ok, msg):
    if not ok:
        failures.append(msg)


def main():
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:
            browser = p.chromium.launch(channel="chrome")

        def run(label, viewport):
            ctx = browser.new_context(viewport=viewport, reduced_motion="reduce")
            page = ctx.new_page()
            page.set_default_timeout(5000)
            page.on("pageerror", lambda e: failures.append(f"{label}: JS error: {e}"))
            page.goto(BASE + "?space=sidequest")
            page.wait_for_timeout(500)

            data = page.evaluate("window.REPOS")
            want = [(a["login"], r["name"], r["url"], r["site"]) for a in data["accounts"] for r in a["repos"]]
            rows = page.evaluate("""[...document.querySelectorAll('#pane-sq-tukucorp .sq-row, #pane-sq-tukumalu .sq-row, #pane-sq-tah-allotrope .sq-row')]
                .map(r => { const a = r.querySelector('.sq-open'), s = r.querySelector('.sq-site');
                return [a.getAttribute('href'), a.textContent.trim(), s && s.getAttribute('href')] })""")
            check(len(rows) == len(want) == 23, f"{label}: {len(rows)} repo rows, want {len(want)}")
            links = [(r[0], r[2]) for r in rows]
            check(sorted(links) == sorted((u, s) for _, _, u, s in want), f"{label}: links differ from repos.js")
            check(len({r[0] for r in rows}) == len(rows), f"{label}: duplicate repo links")
            for owner, count in (("tukucorp", 12), ("tukumalu", 7), ("tah-allotrope", 4)):
                n = page.locator(f"#pane-sq-{owner} .sq-row").count()
                check(n == count, f"{label}: {owner} shows {n} rows, want {count}")
                hrefs = page.evaluate(f"[...document.querySelectorAll('#pane-sq-{owner} .sq-open')].map(a => a.href)")
                check(all(h.lower().startswith(f"https://github.com/{owner}/") for h in hrefs), f"{label}: {owner} has a link outside the account")

            for pid in ("sq-overview", "sq-tukucorp", "sq-tukumalu", "sq-tah-allotrope"):
                pane = page.locator(f"#pane-{pid}")
                check(pane.is_visible(), f"{label}: {pid} is not tiled")
                check(page.evaluate(f"!!document.querySelector('#pane-{pid} .pane-body svg')"), f"{label}: {pid} has no visual")
                over = page.evaluate(f"(() => {{ const b = document.querySelector('#pane-{pid} .pane-body'); return b.scrollHeight - b.clientHeight }})()")
                check(over <= 2, f"{label}: {pid} body scrolls by {over}px")
            check(page.evaluate("document.documentElement.scrollWidth") <= viewport["width"], f"{label}: sideways scroll")
            ctx.close()

        run("desktop", DESKTOP)
        run("phone", PHONE)
        browser.close()

    for f in failures:
        print("FAIL", f)
    print(f"{len(failures)} failure(s)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
