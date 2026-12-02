from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch()
    for layout in ("logging-glass", "pokedev", "vim98", "tuitrix", "diffablo"):
        pg = b.new_context(viewport={"width": 1440, "height": 900}).new_page()
        pg.goto(f"http://127.0.0.1:8765/index.html?layout={layout}&space=sidequest")
        pg.wait_for_timeout(500)
        print(layout, pg.evaluate("""(() => {
            const pane = document.getElementById('pane-sq-tah-allotrope'), body = pane.querySelector('.pane-body');
            const q = s => { const e = body.querySelector(s); return e ? Math.round(e.getBoundingClientRect().height) : null; };
            return { pane: Math.round(pane.getBoundingClientRect().height), body: Math.round(body.getBoundingClientRect().height),
                     scroll: body.scrollHeight - body.clientHeight, top: q('.sq-heat-top'), heat: q('.sq-heat-wrap'), months: q('.sq-month-wrap'), foot: q('.sq-heat-foot'), cap: q('.sq-cap') };
        })()"""))
        pg.context.close()
    b.close()
