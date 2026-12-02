import re, urllib.request

url = "https://github.com/users/tah-allotrope/contributions?from=2026-01-01&to=2026-12-02"
req = urllib.request.Request(url, headers={"User-Agent": "sq2-verify/1.0"})
html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
print("bytes", len(html))

for d in ["2026-09-11", "2026-10-12", "2026-11-21", "2026-12-02"]:
    m = re.search(r'<td[^>]*data-date="%s"[^>]*>' % d, html)
    if not m:
        m = re.search(r'<td[^>]*id="[^"]+"[^>]*data-date="%s"[^>]*>' % d, html)
    if not m:
        print(d, "cell NOT FOUND")
        continue
    tag = m.group(0)
    fid = re.search(r'id="([^"]+)"', tag).group(1)
    tip = re.search(r'<tool-tip[^>]*for="%s"[^>]*>(.*?)</tool-tip>' % re.escape(fid), html, re.S)
    txt = re.sub(r'<[^>]+>', '', tip.group(1)).strip() if tip else "NO TIP"
    lvl = re.search(r'data-level="(\d)"', tag).group(1)
    print(d, "level", lvl, "|", txt)

for kw in ["private contributions", "Private contributions", "contribution activity", "including private"]:
    i = html.find(kw)
    print(kw, "->", (re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html[max(0, i-200):i+200])) if i >= 0 else "absent"))

future = re.findall(r'data-date="(2026-12-(?:0[3-9]|[12]\d|3[01]))"[^>]*data-level="([1-4])"', html)
print("nonzero future cells:", future)
