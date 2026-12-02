from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in ((1440, 900), (393, 852)):
        pg = b.new_context(viewport={"width": w, "height": h}).new_page()
        pg.goto("http://127.0.0.1:8765/index.html?space=sidequest")
        pg.wait_for_timeout(400)
        print(w, pg.evaluate("""(() => {
            const out = [];
            document.querySelectorAll('#pane-sq-tah-allotrope svg, #pane-sq-tstack svg, #pane-sq-freecad-blender svg, #pane-sq-reopt-pysam svg').forEach(svg => {
              const vb = svg.viewBox.baseVal;
              svg.querySelectorAll('text').forEach(t => { const b = t.getBBox();
                if (b.x < -0.5 || b.y < -0.5 || b.x + b.width > vb.width + 0.5 || b.y + b.height > vb.height + 0.5)
                  out.push([t.textContent.trim(), +b.x.toFixed(1), +b.y.toFixed(1), +b.width.toFixed(1), +b.height.toFixed(1), vb.width, vb.height]); });
            });
            return out; })()"""))
        pg.context.close()
    b.close()
