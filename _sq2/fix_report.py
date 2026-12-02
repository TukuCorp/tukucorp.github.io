from pathlib import Path

p = Path("_sq2/sq2-build-report.md")
text = p.read_text(encoding="utf-8")
old = ("Counts are the calendar totals in `_sq2/tah-commits.json` (826 of them are private-side or issue/PR activity; "
       "34 are authored public commits; the pane keeps that distinction).")
new = ("823 is the calendar total in `_sq2/tah-commits.json` (default-branch commits plus issues, pull requests and reviews, "
       "including private repos where the profile exposes them); 34 is the authored public-commit floor. The pane labels both "
       "and does not claim 823 public commits.")
assert old in text
p.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
print("ok")
