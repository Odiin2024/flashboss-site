#!/bin/bash
# The English player manual, as a PDF: ./build.sh [page ...]
#   writes ../FlashBoss_Player_Manual_EN.pdf (the file the site links) from head.html + parts/*.html + tail.html,
#   prints ROOM_MM (spare millimetres per page; a negative number = that page overflows), pages and size,
#   and, for each page number given, a preview PNG in prev/ (RES=80 by default).
# Needs google-chrome (headless: no window, no sound, no network; fonts/ and img/ are local), pdfinfo, pdftoppm.
# The screenshots are opt/ (the 884 px crops; the parts say ../shots/, rewritten here to opt/).
# manual/_src is skipped by GitHub Pages (Jekyll leaves folders that start with _ out of the site).
# Translations: knight docs/manual_src/parts_<lc>/ and build_lang.sh (branch manual-1117, 2026-11-17).
set -e
cd "$(dirname "$0")"
OUT=../FlashBoss_Player_Manual_EN.pdf
{ cat head.html; cat parts/*.html; cat tail.html; } | sed "s|\.\./shots/|opt/|g" > manual.html
google-chrome --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer --run-all-compositor-stages-before-draw --virtual-time-budget=8000 \
  --user-data-dir="$PWD/.chrome" --print-to-pdf="$OUT" "file://$PWD/manual.html" 2>/dev/null
google-chrome --headless=new --disable-gpu --no-sandbox --virtual-time-budget=8000 --user-data-dir="$PWD/.chrome" --window-size=794,1123 --dump-dom "file://$PWD/manual.html" 2>/dev/null | grep -o "ROOM_MM[^<]*"
pdfinfo "$OUT" | grep -E "Pages|File size"
mkdir -p prev; R=${RES:-80}
for p in "$@"; do pdftoppm -r $R -f $p -l $p -png "$OUT" prev/p; done
