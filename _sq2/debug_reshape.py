from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:8765/index.html?space=sidequest"

with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, q in ((1280, 800, "?space=sidequest"), (1440, 900, "?layout=diffablo&space=sidequest")):
        ctx = b.new_context(viewport={"width": w, "height": h})
        page = ctx.new_page()
        page.goto("http://127.0.0.1:8765/index.html" + q)
        page.wait_for_timeout(300)
        print("==", w, "x", h, q)
        for step in range(13):
            info = page.evaluate("""() => Object.fromEntries([...document.querySelectorAll('.pane:not([hidden])')].map(e => {
                const r = e.getBoundingClientRect(); const bd = e.querySelector('.pane-body');
                return [e.id.slice(5), [Math.round(r.width), Math.round(r.height), bd.scrollHeight - bd.clientHeight]] }))""")
            print(step, info)
            page.locator("#reshapeBtn").click()
            page.wait_for_timeout(250)
        ctx.close()
    b.close()
