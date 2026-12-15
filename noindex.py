"""Make every published HTML page tell search engines not to index it.

Run by publish.sh after the student build is copied into docs/. Adds a robots meta tag to any page
that lacks one (e.g. reveal.js's speaker-view page) and strengthens existing tags to
"noindex, nofollow, noarchive, noimageindex" so images are not indexed either.
"""
import pathlib, re, sys

TAG = '<meta name="robots" content="noindex, nofollow, noarchive, noimageindex">'
docs = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "docs")
changed = 0
for p in docs.rglob("*.html"):
    s = p.read_text(errors="ignore")
    new = re.sub(r'<meta\s+name="robots"\s+content="[^"]*"\s*/?>', TAG, s, flags=re.I)
    if TAG not in new:
        new, n = re.subn(r'(<head[^>]*>)', r'\1\n' + TAG, new, count=1, flags=re.I)
        if n == 0:
            sys.exit(f"no <head> in {p}")
    if new != s:
        p.write_text(new); changed += 1
missing = [p for p in docs.rglob("*.html") if TAG not in p.read_text(errors="ignore")]
if missing:
    sys.exit(f"still missing noindex: {missing}")
print(f"noindex: {changed} pages updated; all pages tagged")
