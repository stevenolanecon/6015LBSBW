"""Remove lecturer speaker notes from the published student pages.

Run by publish.sh after the student build is copied into docs/. Quarto writes each `::: notes`
block as <aside class="notes">...</aside>; reveal.js hides it on screen but shows it in speaker
view (S key) and the page source. This deletes those blocks and stops the publish if any remain.
"""
import pathlib, re, sys

docs = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "docs")
NOTES = re.compile(r'<aside class="notes">.*?</aside>', re.S)
removed = 0
for p in docs.rglob("*.html"):
    s = p.read_text(errors="ignore")
    new, n = NOTES.subn("", s)
    if n:
        p.write_text(new); removed += n
left = [str(p) for p in docs.rglob("*.html") if 'class="notes"' in p.read_text(errors="ignore")]
if left:
    sys.exit(f"speaker notes still present in: {left}")
print(f"strip_notes: {removed} speaker-note blocks removed; none left")
