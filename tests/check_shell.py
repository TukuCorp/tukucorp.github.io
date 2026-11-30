"""Browser checks for the shell: opening space, header, removed controls, reshape, sidebar and reopening (needs playwright).

    python -X utf8 tests/check_shell.py [base-url]

Defaults to the local index.html. Exit 1 on any failure.
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BASE = sys.argv[1] if len(sys.argv) > 1 else (ROOT / "index.html").as_uri()
PHONE, DESKTOP, LAPTOP = {"width": 393, "height": 852}, {"width": 1440, "height": 900}, {"width": 1280, "height": 800}
SPACES = ["allotrope", "shireoak", "erm", "thesis"]
STORE = "tukucorp-site-v1"

failures = []


def check(ok, msg):
    if not ok:
        failures.append(msg)


def rects(page):
    """Visible panes as {id: (x, y, w, h)}, relative to the stage."""
    return {k: tuple(v) for k, v in page.evaluate("""(() => { const s = document.getElementById('tiles').getBoundingClientRect();
        return Object.fromEntries([...document.querySelectorAll('.pane')].filter(e => !e.hidden).map(e => { const r = e.getBoundingClientRect();
        return [e.id.slice(5), [Math.round(r.left - s.left), Math.round(r.top - s.top), Math.round(r.width), Math.round(r.height)]] })) })()""").items()}


def sig(page):
    return json.dumps(sorted(rects(page).items()))


def same(a, b):
    return sorted(a) == sorted(b) and all(abs(x - y) <= 2 for k in a for x, y in zip(a[k], b[k]))


PROBLEMS = """() => [...document.querySelectorAll('.pane:not([hidden])')].flatMap(e => {
  const id = e.id.slice(5), body = e.querySelector('.pane-body'), out = [];
  if (body.scrollHeight > body.clientHeight + 2) out.push(id + ' scrolls by ' + (body.scrollHeight - body.clientHeight) + 'px');
  const view = e.querySelector('.reel-view');
  if (view && view.getBoundingClientRect().height < 80) out.push(id + ' reel view only ' + Math.round(view.getBoundingClientRect().height) + 'px tall');
  body.querySelectorAll('canvas').forEach(c => { const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
    let n = 0; for (let i = 3; i < d.length; i += 40) if (d[i]) n++; if (n < 30) out.push(id + ' blank canvas') });
  return out })"""


def overlaps(boxes):
    names = list(boxes)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            x, y = boxes[a], boxes[b]
            if min(x[0] + x[2], y[0] + y[2]) - max(x[0], y[0]) > 1 and min(x[1] + x[3], y[1] + y[3]) - max(x[1], y[1]) > 1:
                yield f"{a} over {b}"


def visit(page, sid):
    if page.locator(f'.nav-btn[data-space="{sid}"]').is_visible():
        page.locator(f'.nav-btn[data-space="{sid}"]').click()
    else:
        page.locator("#spaceSelect").select_option(sid)
    page.wait_for_timeout(250)


def removed(page, label):
    for sel in ("#cmdBtn", "#palBg", '[data-cc-act="cmd"]', "#drawer", "#promptOut", "[data-set-theme]", "#pane-intro", '[data-open-pane="intro"]'):
        check(page.locator(sel).count() == 0, f"{label}: {sel} should be gone")
    page.keyboard.press("Control+k")
    page.wait_for_timeout(100)
    check(page.locator('[role="dialog"]:visible').count() == 0, f"{label}: Ctrl K still opens something")
    for sid in SPACES:
        visit(page, sid)
        text = page.evaluate("document.body.textContent + [...document.querySelectorAll('[data-cap],[alt],[aria-label]')]"
                             ".map(e => (e.dataset.cap || '') + e.getAttribute('alt') + e.getAttribute('aria-label')).join(' ')")
        check(not re.search(r"CEIA|Ctrl K|Command palette|Copy prompt", text), f"{label} {sid}: removed wording still on the page")


def header(page, label):
    bar = page.locator(".top-chrome")
    for lang, name in (("en", "Tung Ho"), ("vi", "Hồ Anh Tùng")):
        node = bar.locator(".title-name")
        if not node.count():
            check(False, f"{label}: no name in the top bar")
            return
        check(node.inner_text().strip() == name, f"{label} {lang}: top bar name is {node.inner_text()!r}")
        brand = bar.locator(".title-txt")
        check("tukucorp" in brand.inner_text().lower(), f"{label}: tukucorp missing from the top bar")  # some layouts upper-case it
        a, b = brand.bounding_box(), node.bounding_box()
        check(0 <= b["x"] - (a["x"] + a["width"]) <= 24 and abs(a["y"] - b["y"]) < 8, f"{label} {lang}: name is not next to tukucorp")
        cut = page.evaluate("[...document.querySelectorAll('.title-txt, .title-name')].filter(e => e.scrollWidth > e.clientWidth + 1).map(e => e.className)")
        check(not cut, f"{label} {lang}: cut off in the top bar: {cut}")
        page.locator("#langBtn").click()


def reshape(page, label, wanted_panes):
    for sid in SPACES:
        visit(page, sid)
        start = rects(page)
        seen, prev = {sig(page): start}, sig(page)
        for click in range(12):
            page.locator("#reshapeBtn").click()
            page.wait_for_timeout(300)
            boxes, now = rects(page), sig(page)
            check(now != prev, f"{label} {sid}: reshape click {click + 1} changed nothing")
            prev = now
            check(sorted(boxes) == sorted(start), f"{label} {sid}: reshape lost panes {sorted(set(start) - set(boxes))}")
            if now not in seen:
                seen[now] = boxes
                for p in page.evaluate(PROBLEMS):
                    check(False, f"{label} {sid} arrangement {len(seen)}: {p}")
                for o in overlaps(boxes):
                    check(False, f"{label} {sid} arrangement {len(seen)}: {o}")
                small = [f"{k} {w}x{h}" for k, (_, _, w, h) in boxes.items() if w < 200 or h < 190]
                check(not small, f"{label} {sid} arrangement {len(seen)}: small panes {small}")
        check(len(seen) == 5, f"{label} {sid}: {len(seen)} distinct arrangements, want 5")
        wanted_panes[sid] = list(seen.values())


def reopening(page):
    visit(page, "allotrope")
    for _ in range(2):  # from the opening arrangement, then from a reshaped one
        base = rects(page)
        tool = lambda k, a: page.locator(f'#pane-{k} [data-pane-act="{a}"]').click(force=True)
        tool("bess", "close")
        check("bess" not in rects(page), "close did not remove the pane")
        tool("proc", "right")
        page.wait_for_timeout(200)
        check(same(rects(page), base), "reopening the only closed pane did not restore the arrangement")
        for k in ("bess", "banks", "vn"):
            tool(k, "close")
        for _ in range(3):
            page.locator('.pane:not([hidden]) [data-pane-act="down"]:not([disabled])').first.click(force=True)
            page.wait_for_timeout(100)
        check(same(rects(page), base), "reopening every closed pane did not restore the arrangement")
        for k in ("bess", "banks"):
            tool(k, "close")
        page.locator('[data-open-pane="banks"]').click()
        page.wait_for_timeout(200)
        check(list(rects(page)) == ["banks"], f"sidebar on a closed pane should expand it, got {sorted(rects(page))}")
        page.locator('[data-open-pane="banks"]').click()
        page.wait_for_timeout(200)
        check(same(rects(page), base), "after a sidebar reopen the arrangement is not back")
        page.locator("#reshapeBtn").click()
        page.wait_for_timeout(300)


def expanding(page):
    visit(page, "allotrope")
    base = rects(page)
    full = page.locator("#tiles").bounding_box()
    page.locator('[data-open-pane="proc"]').click()
    page.wait_for_timeout(200)
    got = rects(page)
    check(list(got) == ["proc"] and got["proc"][2] >= full["width"] - 4, f"sidebar did not expand the pane: {got}")
    check(page.locator('[data-open-pane="proc"]').get_attribute("aria-pressed") == "true", "expanded subsection is not marked")
    page.locator('[data-open-pane="bess"]').click()
    page.wait_for_timeout(200)
    check(list(rects(page)) == ["bess"], "another subsection should expand that pane instead")
    page.locator('[data-open-pane="bess"]').click()
    page.wait_for_timeout(200)
    check(same(rects(page), base), "clicking the expanded subsection again should tile the space")
    page.locator('[data-open-pane="heat"]').click()
    page.locator('.nav-btn[data-space="allotrope"]').click()
    page.wait_for_timeout(200)
    check(same(rects(page), base), "clicking the space should tile it again")
    page.locator('[data-open-pane="vn"]').click()
    page.keyboard.press("Escape")
    page.wait_for_timeout(200)
    check(same(rects(page), base), "Escape should tile the space again")


def main():
    for f in [ROOT / "index.html", *(ROOT / "assets").glob("*")]:
        check("CEIA" not in f.read_text(encoding="utf-8"), f"{f.name} still mentions CEIA")
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:  # no bundled Chromium: use the installed Chrome
            browser = p.chromium.launch(channel="chrome")

        def run(label, viewport, fn, query="", init=None):
            ctx = browser.new_context(viewport=viewport, reduced_motion="reduce")
            if init:
                ctx.add_init_script(init)
            page = ctx.new_page()
            page.set_default_timeout(4000)
            page.on("pageerror", lambda e: failures.append(f"{label}: JS error: {e}"))
            try:
                page.goto(BASE + query, timeout=30000)
                page.wait_for_timeout(400)
                fn(page)
            except Exception as e:  # one missing control should fail one flow, not hide the rest
                failures.append(f"{label}: {str(e).splitlines()[0]}")
            ctx.close()

        def opens_allotrope(page):
            check(page.locator('.nav-btn[data-space="allotrope"]').get_attribute("aria-current") == "true", "a returning visitor does not land on Allotrope")
            check("proc" in rects(page) and len(rects(page)) > 1, f"Allotrope should open tiled, got {sorted(rects(page))}")

        saved = {"space": "erm", "theme": "matrix", "spaces": {"allotrope": {"tree": {"p": "proc"}, "zoom": True}}}
        run("returning", DESKTOP, opens_allotrope, init=f"localStorage.setItem('{STORE}', JSON.stringify({json.dumps(saved)}))")
        run("deep link", DESKTOP, lambda pg: check("erm-video" in rects(pg), "?space=erm should still open ERM"), "?space=erm")

        def switch_and_reload(page):
            visit(page, "thesis")
            page.locator('[data-open-pane="th-topics"]').click()
            page.reload()
            page.wait_for_timeout(400)
            opens_allotrope(page)
            visit(page, "thesis")
            check(len(rects(page)) > 1, "a reload should not leave a pane expanded")

        run("reload", DESKTOP, switch_and_reload)

        for label, vp in (("desktop", DESKTOP), ("phone", PHONE), ("narrow phone", {"width": 360, "height": 780})):
            run(f"header {label}", vp, lambda pg, label=label: header(pg, label))
            for layout in ("tui", "pokedex", "omarchy", "win98", "codecraft"):
                run(f"header {label} {layout}", vp, lambda pg, n=f"{label} {layout}": header(pg, n), f"?layout={layout}")
        run("removed", DESKTOP, lambda pg: removed(pg, "desktop"))
        run("removed codecraft", DESKTOP, lambda pg: removed(pg, "codecraft"), "?layout=codecraft")

        found = {}
        for label, vp, query in (("desktop", DESKTOP, ""), ("laptop", LAPTOP, ""), ("win98", DESKTOP, "?layout=win98"),
                                 ("codecraft", LAPTOP, "?layout=codecraft"), ("pokedex", DESKTOP, "?layout=pokedex")):
            run(f"reshape {label}", vp, lambda pg, n=label: reshape(pg, n, found), query)

        def remembered(page):
            page.locator("#reshapeBtn").click()
            page.wait_for_timeout(300)
            before = rects(page)
            page.reload()
            page.wait_for_timeout(400)
            check(same(rects(page), before), "the chosen arrangement is lost on reload")

        run("remembered", DESKTOP, remembered)

        def phone_reshape(page):
            order = lambda: sorted(rects(page), key=lambda k: rects(page)[k][1])
            seen = {tuple(order())}
            for _ in range(6):
                page.locator("#reshapeBtn").click()
                page.wait_for_timeout(250)
                seen.add(tuple(order()))
                check(page.evaluate("document.documentElement.scrollWidth") <= 393, "phone reshape: sideways scroll")
            check(len(seen) >= 4, f"phone reshape: only {len(seen)} pane orders")

        run("phone reshape", PHONE, phone_reshape)
        run("reopening", DESKTOP, reopening)
        run("expanding", DESKTOP, expanding)

        def art_buttons(page, sel):
            before = sig(page)
            page.locator(sel).click()
            page.wait_for_timeout(300)
            check(sig(page) != before, f"{sel} should reshape")

        run("win98 start", DESKTOP, lambda pg: art_buttons(pg, "#w98StartBtn"), "?layout=win98")
        run("pokedex B", DESKTOP, lambda pg: art_buttons(pg, '[data-dex-act="reshape"]'), "?layout=pokedex")
        run("codecraft slot", DESKTOP, lambda pg: art_buttons(pg, '[data-cc-act="reshape"]'), "?layout=codecraft")
        browser.close()

    for f in dict.fromkeys(failures):
        print("FAIL", f)
    print(f"{len(dict.fromkeys(failures))} failure(s)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
