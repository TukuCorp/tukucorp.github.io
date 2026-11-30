"""Browser checks for the pane multiplexer (needs playwright).

    python -X utf8 tests/check_panes.py [base-url]

Defaults to the local index.html. Exit 1 on any failure.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BASE = sys.argv[1] if len(sys.argv) > 1 else (ROOT / "index.html").as_uri()
LAYOUTS = ["herdr-glass", "tui", "pokedex", "omarchy", "win98", "codecraft"]
PHONE, DESKTOP = {"width": 393, "height": 852}, {"width": 1440, "height": 900}

failures = []


def check(ok, msg):
    if not ok:
        failures.append(msg)


def panes(page):
    """Visible panes as {name: (left, top, right, bottom)}."""
    return {k: (r["x"], r["y"], r["x"] + r["width"], r["y"] + r["height"])
            for k in ("work", "agents", "builds", "system")
            if page.locator(f"#pane-{k}").is_visible()
            for r in [page.locator(f"#pane-{k}").bounding_box()]}


def focused(page):
    return page.evaluate("[...document.querySelectorAll('.pane.focused')].map(e => e.id.slice(5)).join()")


def tool(page, name, action):
    page.locator(f'#pane-{name} [data-pane-act="{action}"]').click(timeout=3000)


def tiled(page, label):
    """Panes sit inside the stage and never overlap."""
    stage = page.locator("#stageGrid").bounding_box()
    boxes = panes(page)
    for k, (l, t, r, b) in boxes.items():
        check(l >= stage["x"] - 1 and r <= stage["x"] + stage["width"] + 1 and t >= stage["y"] - 1
              and b <= stage["y"] + stage["height"] + 1, f"{label}: pane {k} outside the stage")
    names = list(boxes)
    for i, a in enumerate(names):
        for c in names[i + 1:]:
            x, y = boxes[a], boxes[c]
            check(min(x[2], y[2]) - max(x[0], y[0]) <= 0.5 or min(x[3], y[3]) - max(x[1], y[1]) <= 0.5,
                  f"{label}: panes {a} and {c} overlap")


def same(a, b, tol=2):
    return abs(a - b) <= tol


def desktop_flow(page):
    check(list(panes(page)) == ["work"], f"start: want only work, got {list(panes(page))}")
    for act in ("right", "down", "zoom", "close"):
        check(page.locator(f'#pane-work [data-pane-act="{act}"]').is_visible(), f"work header has no {act} button")
    check(page.locator('#pane-work [data-pane-act="close"]').is_disabled(), "close must be off with one pane")
    check(page.locator('#pane-work [data-pane-act="zoom"]').is_disabled(), "zoom must be off with one pane")

    tool(page, "work", "right")
    p = panes(page)
    check(list(p) == ["work", "agents"], f"split right: got {list(p)}")
    w, a = p["work"], p["agents"]
    check(same(w[1], a[1]) and same(w[3], a[3]) and w[2] < a[0], f"split right is not side by side: {w} {a}")
    check(same(w[2] - w[0], a[2] - a[0], 4), "split right is not even")
    check(focused(page) == "agents", f"new pane should take focus, got {focused(page)!r}")

    tool(page, "agents", "down")
    p = panes(page)
    check(list(p) == ["work", "agents", "builds"], f"split down: got {list(p)}")
    w, a, b = p["work"], p["agents"], p["builds"]
    check(same(a[0], b[0]) and same(a[2], b[2]) and a[3] < b[1], f"split down is not stacked: {a} {b}")
    check(same(w[3], b[3]) and same(w[1], a[1]), "left pane should span the full height")
    tiled(page, "3 panes")

    tool(page, "builds", "right")
    check(len(panes(page)) == 4, "fourth pane missing")
    tiled(page, "4 panes")
    off = page.evaluate("""[...document.querySelectorAll('.pane:not([hidden]) [data-pane-act=right],'
        + '.pane:not([hidden]) [data-pane-act=down]')].filter(b => !b.disabled).length""")
    check(off == 0, f"{off} split buttons still enabled at 4 panes")
    check(page.evaluate("document.documentElement.scrollHeight") <= 901, "desktop 2x2 does not fit the window")
    foot = page.locator(".status-foot").bounding_box()
    check(foot["y"] + foot["height"] <= 901, "status bar is below the window")
    scroll = page.locator("#pane-work .pane-body").evaluate("e => [getComputedStyle(e).overflowY, e.scrollHeight, e.clientHeight]")
    check(scroll[0] in ("auto", "scroll"), f"pane body does not scroll on its own: {scroll}")

    before = panes(page)
    tool(page, "agents", "zoom")
    p = panes(page)
    stage = page.locator("#stageGrid").bounding_box()
    check(list(p) == ["agents"], f"zoom: got {list(p)}")
    check("agents" in p and p["agents"][2] - p["agents"][0] > stage["width"] - 30, "zoomed pane does not fill the stage")
    tool(page, "agents", "zoom")
    check(panes(page) == before, "unzoom did not restore the tiles")

    tool(page, "builds", "close")
    p = panes(page)
    check(sorted(p) == ["agents", "system", "work"], f"close: got {list(p)}")
    check(same(p["system"][0], p["agents"][0]) and same(p["system"][2], p["agents"][2]), "sibling did not take the space")
    tiled(page, "after close")

    # Drag the border between the left and right columns
    div = page.locator('.pane-divider[aria-orientation="vertical"]').first
    d = div.bounding_box()
    start = panes(page)["work"]
    x, y = d["x"] + d["width"] / 2, d["y"] + d["height"] / 2
    page.mouse.move(x, y)
    page.mouse.down()
    page.mouse.move(x + 150, y, steps=6)
    page.mouse.up()
    end = panes(page)["work"]
    check(same(end[2] - start[2], 150, 12), f"drag moved the border {end[2] - start[2]:.0f}px, want 150")
    page.mouse.move(x + 150, y)
    page.mouse.down()
    page.mouse.move(5, y, steps=6)
    page.mouse.up()
    narrow = panes(page)["work"]
    check(narrow[2] - narrow[0] >= 150, f"drag crushed a pane to {narrow[2] - narrow[0]:.0f}px")
    tiled(page, "after drag")
    kb = narrow[2]
    div.focus()
    page.keyboard.press("ArrowRight")
    check(panes(page)["work"][2] > kb + 5, "arrow key does not move a focused border")

    saved = panes(page)
    page.reload()
    page.wait_for_timeout(200)
    restored = panes(page)
    check(list(restored) == list(saved) and all(same(restored[k][2], saved[k][2]) for k in saved if k in restored),
          "split layout lost on reload")


def keys_and_tabs(page):
    page.keyboard.press("Control+Shift+O")
    check(len(panes(page)) == 2, "Ctrl+Shift+O did not split right")
    page.keyboard.press("Control+Shift+E")
    check(len(panes(page)) == 3, "Ctrl+Shift+E did not split down")
    page.keyboard.press("Alt+H")
    check(focused(page) == "work", f"Alt+H should focus the left pane, got {focused(page)!r}")
    page.keyboard.press("Alt+L")
    check(focused(page) != "work", "Alt+L should leave the left pane")
    page.keyboard.press("Alt+H")
    page.locator('.tab-btn[data-open="system"]').click()
    check(sorted(panes(page)) == ["agents", "builds", "system"] and focused(page) == "system",
          f"tab should replace the focused pane: {list(panes(page))}")
    page.locator('.tab-btn[data-open="agents"]').click()
    check(len(panes(page)) == 3 and focused(page) == "agents", "tab for a visible section should only focus it")
    page.keyboard.press("Control+Shift+Z")
    check(list(panes(page)) == ["agents"], "Ctrl+Shift+Z did not zoom")
    page.keyboard.press("Control+Shift+Z")
    page.keyboard.press("Control+Shift+X")
    check(len(panes(page)) == 2, "Ctrl+Shift+X did not close")


def main():
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:  # no bundled Chromium: use the installed Chrome
            browser = p.chromium.launch(channel="chrome")

        def run(label, viewport, query, fn, init=None):
            ctx = browser.new_context(viewport=viewport, reduced_motion="reduce")
            if init:
                ctx.add_init_script(init)
            page = ctx.new_page()
            page.on("pageerror", lambda e: failures.append(f"{label}: JS error: {e}"))
            page.goto(BASE + query)
            page.wait_for_timeout(200)
            try:
                fn(page)
            except Exception as e:  # a missing control should fail one flow, not hide the rest
                failures.append(f"{label}: {str(e).splitlines()[0]}")
            ctx.close()

        run("desktop", DESKTOP, "", desktop_flow)
        run("keys", DESKTOP, "", keys_and_tabs)

        def old_state(page):
            check(sorted(panes(page)) == ["builds", "system"], f"old saved split not carried over: {list(panes(page))}")

        run("migrate", DESKTOP, "", old_state,
            "localStorage.setItem('tukucorp-site-v1', JSON.stringify({primary:'builds', secondary:'system'}))")

        for layout in LAYOUTS:
            def wide(page, layout=layout):
                tool(page, "work", "right")
                tool(page, "agents", "down")
                tool(page, "work", "down")
                check(len(panes(page)) == 4, f"{layout}: 4 panes not reached")
                tiled(page, f"{layout} desktop")
                h = page.evaluate("document.documentElement.scrollHeight")
                check(h <= 901, f"{layout}: page is {h}px tall in a 900px window")
                for k, b in panes(page).items():
                    check(b[3] - b[1] >= 120, f"{layout}: pane {k} only {b[3] - b[1]:.0f}px tall")

            def phone(page, layout=layout):
                tool(page, "work", "right")
                tool(page, "agents", "down")
                boxes = list(panes(page).values())
                check(len(boxes) == 3, f"{layout} phone: 3 panes not reached")
                check(all(same(b[0], boxes[0][0]) and same(b[2], boxes[0][2]) for b in boxes),
                      f"{layout} phone: panes are not stacked full width")
                check(all(b[3] - b[1] >= 160 for b in boxes), f"{layout} phone: a pane is under 160px tall")
                tiled(page, f"{layout} phone")
                check(page.evaluate("document.documentElement.scrollWidth") <= 393, f"{layout} phone: sideways scroll")

            run(f"{layout} desktop", DESKTOP, f"?layout={layout}", wide)
            run(f"{layout} phone", PHONE, f"?layout={layout}", phone)
        browser.close()

    for f in failures:
        print("FAIL", f)
    print(f"{len(failures)} failure(s)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
