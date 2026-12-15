# 6015LBSBW Contemporary Economic Policy: student site

Live at <https://stevenolanecon.github.io/6015LBSBW/> (GitHub Pages, served from `docs/` on `main`).

This repository holds only the published student site: the home and topics pages, plus the **student build** of the lecture decks, tools and seminar pages copied from `../2627/docs/students/`. Lecturer material (appendix slides, assessment drafts, planning notes, source data) stays in `../2627` and is not published.

To update after editing the decks:

```bash
./publish.sh                 # render student decks, render this site, copy, commit and push
./publish.sh --skip-decks    # decks already rendered
./publish.sh --no-push       # build locally only
```
