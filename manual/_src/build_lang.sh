#!/bin/bash
# One translation of the player manual: ./build_lang.sh de   (de es ja ru ar zh)
#   builds manual_<lc>.pdf here (gitignored) from head.<lc>.html + parts_<lc>/*.html + tail.html, with the
#   language's own screenshots (opt_<lc>/, same file names as opt/) where they exist, else the English ones.
#   Prints ROOM_MM (spare millimetres per page; a negative number = that page overflows), then pages and size.
# Headless google-chrome: no window, no sound, no network. The site's copy is made by hand once the
# translation is checked:  cp manual_<lc>.pdf ../FlashBoss_Player_Manual_<LC>.pdf
# Moved here from knight docs/manual_src (branch manual-1117, the 2026-11-17 draft) on 2026-12-02.
set -e
L="$1"; [ -n "$L" ] || { echo "usage: $0 <lang>"; exit 2; }
cd "$(dirname "$0")"
H=head.$L.html; [ -f "$H" ] || H=head.html
O=opt; [ -d "opt_$L" ] && O=opt_$L
{ cat "$H"; cat parts_$L/*.html; cat tail.html; } > manual_$L.html
# per picture: the language's own shot where it exists, else the English one
python3 -c 'import re,os,sys;f,O=sys.argv[1:];t=open(f).read();t=re.sub(r"\.\./shots/([^\"\x27 )]+)",lambda m:(O if os.path.exists(O+"/"+m.group(1)) else "opt")+"/"+m.group(1),t);open(f,"w").write(t)' manual_$L.html "$O"
google-chrome --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer --run-all-compositor-stages-before-draw --virtual-time-budget=8000 \
  --user-data-dir="$PWD/.chrome_$L" --print-to-pdf=manual_$L.pdf "file://$PWD/manual_$L.html" 2>/dev/null
google-chrome --headless=new --disable-gpu --no-sandbox --virtual-time-budget=8000 --user-data-dir="$PWD/.chrome_$L" --window-size=794,1123 --dump-dom "file://$PWD/manual_$L.html" 2>/dev/null | grep -o "ROOM_MM[^<]*"
pdfinfo manual_$L.pdf | grep -E "Pages|File size"
