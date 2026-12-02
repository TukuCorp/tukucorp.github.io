import re, urllib.request

req = urllib.request.Request("https://github.com/tah-allotrope",
                             headers={"User-Agent": "sq2-verify/1.0"})
html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
print("bytes", len(html), "title", re.search(r'<title>(.*?)</title>', html, re.S).group(1).strip()[:80])
for m in re.finditer(r'([\d,]+)\s+contribution', html):
    ctx = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html[max(0, m.start()-120):m.end()+80]))
    print("HIT:", ctx)
print("private-mention:", "private" in html.lower())
