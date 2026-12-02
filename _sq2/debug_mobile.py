from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:8765/index.html?space=sidequest"
UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 393, "height": 852}, device_scale_factor=3, is_mobile=True, has_touch=True, user_agent=UA)
    page = ctx.new_page()
    page.on("console", lambda m: print("CONSOLE", m.type, m.text))
    page.on("pageerror", lambda e: print("PAGEERROR", e))
    page.goto(URL)
    page.wait_for_timeout(1500)
    print("space select:", page.evaluate("document.getElementById('spaceSelect').innerHTML.slice(0,200)"))
    print("visible panes:", page.evaluate("[...document.querySelectorAll('.pane:not([hidden])')].map(e=>e.id)"))
    print("stage h:", page.evaluate("document.getElementById('stageGrid').getBoundingClientRect().height"))
    print("tiles h:", page.evaluate("document.getElementById('tiles').getBoundingClientRect().height"))
    print("innerWidth:", page.evaluate("innerWidth"), "scrollW:", page.evaluate("document.documentElement.scrollWidth"))
    page.screenshot(path="_sq2/shots/debug-phone.png")
    b.close()
