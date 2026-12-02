from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path("_sq2/shots/layouts")
OUT.mkdir(parents=True, exist_ok=True)
URL = "http://127.0.0.1:8765/index.html"

with sync_playwright() as p:
    b = p.chromium.launch()
    for layout in ("vim98", "pokedev", "tuitrix", "diffablo"):
        ctx = b.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        page.goto(f"{URL}?layout={layout}&space=sidequest")
        page.wait_for_timeout(700)
        page.screenshot(path=str(OUT / f"{layout}.png"))
        print(layout, page.evaluate("document.documentElement.scrollWidth"), page.evaluate("document.querySelectorAll('.pane:not([hidden])').length"))
        ctx.close()
    for lang in ("vi", "en"):
        ctx = b.new_context(viewport={"width": 393, "height": 852})
        page = ctx.new_page()
        page.goto(f"{URL}?space=sidequest&lang={lang}")
        page.wait_for_timeout(500)
        page.locator("#pane-sq-reopt-pysam").scroll_into_view_if_needed()
        page.wait_for_timeout(200)
        page.screenshot(path=str(OUT / f"phone-{lang}.png"))
        print("phone", lang, page.evaluate("document.documentElement.scrollWidth"))
        ctx.close()
    b.close()
