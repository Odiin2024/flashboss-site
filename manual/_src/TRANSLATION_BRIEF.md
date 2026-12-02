# Translating the FlashBoss player manual (2026-11-15)

> **2026-12-02:** the manual's source now lives in the site repo, `flashboss-site/manual/_src/` (moved from knight `docs/manual_src`, branch manual-1117). The English was refreshed on 2026-12-01: carry `git diff b1ebb17 e53663c -- manual/_src/parts` and the later commits on `manual/_src/parts` into each `parts_<lc>/` (one new part, `05_tier0.html`). Quoted screen text still comes from the game's `lang/<lc>.json` (knight). `./build_lang.sh <lc>` writes `manual_<lc>.pdf` here; copy it to `../FlashBoss_Player_Manual_<LC>.pdf` by hand.


Source: `manual/_src/parts/*.html` (English, final for now; build 1115, tauri-release b30fa0139).
You translate into ONE language, code `<lc>` (de, es, ja, ru, ar or zh).

## What to produce

1. `manual/_src/parts_<lc>/` — the same 14 files, same names, translated.
2. `manual/_src/head.<lc>.html` — a copy of `head.html` with `<html lang="<lc>">` (Arabic: `lang="ar" dir="rtl"`),
   a translated `<title>`, and, if the script needs it, a `<style>` block after the stylesheet link that sets the body
   and heading fonts. Installed fonts you can use: Noto Serif CJK JP / SC, Noto Sans CJK JP / SC, Noto Naskh Arabic,
   Noto Sans Arabic. Latin and Cyrillic: keep the existing fonts.
3. A PDF: run `./build_lang.sh <lc>` in `manual/_src/`. It writes `manual_<lc>.pdf` and prints `ROOM_MM`, the
   spare millimetres per page. **Every page must be 0 or more.** If a page is negative, condense YOUR translation on that
   page (shorter wording, never smaller type, never cut a rule). Rebuild until all pages fit. 20 pages, as in English.

## Rules

- Translate only the visible text. Keep every tag, class, id, `data-*` attribute and `<span class="ref" ...></span>`
  exactly (the page numbers are filled in by script). Keep `<kbd>` keys as they are (5, 9, Enter, Ctrl, F2, A, B ...).
- **Screen titles, menu rows, footers and messages the manual quotes must read exactly as the game shows them in that
  language.** Find the English string in `lang/en.json`, take the SAME key from `lang/<lc>.json`. Titles that appear in
  capitals on screen (e.g. `<em class="t">THE SANCTUM</em>`) are given as the game shows them in that language. If no
  key holds the quoted English, translate it naturally and list it in your report.
- The rating words (page "How to rate a card") are `card_review.rating_guide.0`–`.5` (or `welcome_back.rating_*`) in
  `lang/<lc>.json`; use them verbatim.
- Master names stay Latin everywhere (Luna, Claude, Shen, Odiin, Kitsune, Aquila). The masters' "in the game's words"
  traits come from the catalogue too.
- Course and product names as the catalogue has them (`i18n.pack_display_name` / the course names in `lang/<lc>.json`).
- Register and conventions:
  - **de**: du. **es**: tú.
  - **ru**: ты. Never use a gendered form for the reader (avoid past-tense verbs and adjectives that mark gender for "you").
  - **ar**: gender-neutral (no forms that mark the reader's gender), no harakat, ASCII digits (0-9). Right-to-left: check
    the PDF pages visually (pdftoppm -r 60) and fix layout problems with CSS in `head.ar.html` only.
  - **ja**: follow the register of `lang/ja.json`. **zh**: Simplified Chinese, the canon of `lang/zh.json`
    (头目战, never Boss战).
- Voice: Odiin's. Plain, warm, direct, a teacher talking to a learner, a little dry humour. Short sentences.
  Natural in the target language, not a word-for-word copy.
- The screenshots stay English for now. Do not translate text inside images; captions are translated.

## Do not

- Touch the English `parts/`, `head.html`, `tail.html`, `style.css`, `build.sh`, any `lang/*.json` or any game file.
- Commit, push, or build anything but `./build_lang.sh <lc>`. No sound, no game runs.

## Report (short)

The PDF path, its page count, the final ROOM_MM line, and a list of quoted strings that had no catalogue key (left
translated by you). Nothing else.
