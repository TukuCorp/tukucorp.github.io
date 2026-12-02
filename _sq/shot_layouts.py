"""Desktop screenshots of Sidequest in every layout, with an overflow probe."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_sq" / "shots"
BASE = (ROOT / "index.html").as_uri() + "?space=sidequest&layout="

with sync_playwright() as p:
    try:
        b = p.chromium.launch()
    except Exception:
        b = p.chromium.launch(channel="chrome")
    page = b.new_page(viewport={"width": 1440, "height": 900})
    for layout in ("logging-glass", "tuitrix", "pokedev", "vim98", "diffablo"):
        page.goto(BASE + layout)
        page.wait_for_timeout(700)
        out = OUT / layout
        out.mkdir(parents=True, exist_ok=True)
        png = out / "desktop.png"
        page.screenshot(path=str(png))
        probe = page.evaluate("""(() => {
          const off = [...document.querySelectorAll('a[href],button,select')].filter(el => {
            const cs = getComputedStyle(el), r = el.getBoundingClientRect();
            if (cs.display === 'none' || cs.visibility === 'hidden' || !r.width || !r.height) return false;
            return r.right > innerWidth + 1 || r.left < -1;
          }).map(el => el.tagName + ' ' + (el.innerText || '').slice(0, 20));
          const bad = [...document.querySelectorAll('#pane-sq-overview, #pane-sq-tukucorp, #pane-sq-tukumalu, #pane-sq-tah-allotrope')]
            .map(e => [e.id.slice(5), e.querySelector('.pane-body').scrollHeight - e.querySelector('.pane-body').clientHeight])
            .filter(x => x[1] > 2);
          return {sw: document.documentElement.scrollWidth, iw: innerWidth, off, bad} })()""")
        print(layout, probe, png)
    b.close()
