# zh manual refresh, 2026-12-02 (relayed by knight-87)

- 21 pages; every measured page fits (ROOM_MM ≥ 16). PDF: manual_zh.pdf in _src (not yet copied to the site). Uncommitted, in parts_zh/.
- The whole b1ebb17→bdf261f diff is carried over, plus the new 05_tier0.html. Game strings come from the next build's lang/zh.json.
- GAME STRING INCONSISTENCY (for knight-ce): the zh catalogue's tier 0 strings use 首领 for "boss" ("检验所学 - 首领战"), but the canon term is 头目. The manual quotes only "检验所学".
- PICTURES:
  - T/02_tier0_letter.png is missing in opt_zh, so the page points at the English stand-in opt/T/…; switch it back to ../shots/T/… once a zh shot exists.
  - Wrong in opt_zh: A/03_doors, A/45_master_list (专横), m03_sanctum (no 7 偏好设置), D/10_records, C/24_weekly_front.
  - To check: A/06_choose_path_p2 (Ancient Greek).
- Doubts: "LUNA 师父 欢迎你" quoted with its spaces; 字母表 for the alphabet's name; S N A P compares against pinyin.
