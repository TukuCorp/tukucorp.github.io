"""Measure the Sidequest overview under each arrangement at diffablo/laptop."""
from playwright.sync_api import sync_playwright
from pathlib import Path

BASE = (Path(__file__).resolve().parent.parent / "index.html").as_uri()

with sync_playwright() as p:
    try:
        b = p.chromium.launch()
    except Exception:
        b = p.chromium.launch(channel="chrome")
    page = b.new_page(viewport={"width": 1280, "height": 800})
    for lang in ("en", "vi"):
        page.goto(BASE + f"?layout=diffablo&space=sidequest&lang={lang}")
        page.wait_for_timeout(500)
        for i in range(5):
            h = page.evaluate("""(() => { const b = document.querySelector('#pane-sq-overview .pane-body');
            const kids = [...b.children].map(e => [e.className, Math.round(e.getBoundingClientRect().height)]);
            const r = document.querySelector('#pane-sq-overview').getBoundingClientRect();
            return {pane: Math.round(r.height), body: b.clientHeight, scroll: b.scrollHeight, kids, gap: getComputedStyle(b).gap} })()""")
            print(lang, i, h)
            page.locator("#reshapeBtn").click()
            page.wait_for_timeout(400)
    b.close()
