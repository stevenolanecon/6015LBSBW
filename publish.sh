#!/bin/zsh
# Build and publish the 6015LBSBW student site (GitHub Pages, served from docs/ on main).
# 1. Renders the student versions of the decks in ../2627 (unless --skip-decks).
# 2. Renders this site's home and topics pages into docs/.
# 3. Copies the student decks, tools and seminar pages into docs/.
# 4. Commits and pushes (unless --no-push).
# Only the student build is published: no lecturer appendix, speaker notes, assessment drafts or planning notes.
set -eu
cd "$(dirname "$0")"
SRC=../2627

if [[ " $* " != *" --skip-decks "* ]]; then
  (cd $SRC && scripts/render_all.sh)
fi

quarto render
rsync -a --exclude ".DS_Store" $SRC/docs/students/ docs/
touch docs/.nojekyll
python3 strip_notes.py docs
python3 noindex.py docs

if [[ " $* " != *" --no-push "* ]]; then
  git add -A
  git commit -m "Update site $(date +%Y-%m-%d)" || echo "Nothing to commit"
  git push
fi
echo "Site: https://stevenolanecon.github.io/6015LBSBW/"
