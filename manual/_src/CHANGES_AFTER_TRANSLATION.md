# English edits made after the translations started (carry into every parts_<lc>/)

1. parts/03_five.html, "False keystrokes of note" box, first row:
   OLD: Rating a card: on the last step of a card, 0–5 are your answer, so 5 there means "I know this perfectly".
   NEW: Rating a card: the keys 0–5 rate your card. Try not to use them as "any key".

2. parts/03_five.html, same box, boss fight row:
   OLD: In a boss fight: 9 twice is a retreat, and it counts as a defeat for today.
   NEW: In a boss fight: 9 asks first, but a double tap retreats, and a retreat counts as a defeat for today.

3. parts/10_study.html, the card page ("One card, four presses"), Odiin 11-15: at the rating step any key that is not a rating opens the notes; a rating skips them; 7 works before and after the notes; 6 only once they are open.
   - Title: "One card, four presses" -> "One card, five presses"
   - Lead: "Each press of Enter reveals one more line." -> "Each press of Enter reveals one more line, then the notes."
   - Caption 4: "The answer. Now rate yourself, 0 to 5." -> "The answer. Rate now, or press on for the notes."
   - "The rating step" paragraph, after the quoted footer: "The card waits here as long as you like." -> "From here any key but a rating opens the notes (grammar, plural, usage): Enter, 8, Space, a click, any button. That is the normal way on. A rating skips them, for busy days."
   - Table: the 8/notes row is removed. 0-5 row: "Rate the card and move on, with or without the notes. The next page explains the numbers." 7 row adds "before or after the notes". 6 row adds "(once the notes are open)".
   - "After the rating", 2nd paragraph: "Anything more is a bonus." removed.
   Easiest: re-translate parts/10_study.html's second <section> (the card page) from the current English.

4. parts/30_extras.html, the "Three similar names" box named only two screens: now "Two similar names" ... "the only one of the two that feeds the streak".

5. parts/60_keys.html (page 20): Ctrl+P and Ctrl+E were one row; now two rows ("Text to speech" / "Esperanto word analyser").

6. January 2027 round (Odiin), pages 2 and 3. Items 1 and 2 above no longer apply: the box is gone.
   - parts/02_contents.html: h1 "What this manual is for" -> "Overview"; "If you read only three pages" -> "Useful Pages"; the four page names stand in single quote marks, each with its page number (span.ref to five, study, rate, keys).
   - parts/03_five.html: h1 "Five things, and you can play" -> "Five things to know", with id="five"; the whole "False keystrokes of note" box is removed.
   - The h1 of the other three pages must keep the ids study, rate, keys.

**2026-12-31:** all of the above is now in the six older translations (de, es, ja, ru, ar, zh); pt and id were written from this English. Still open in the six: seven pictures show the menus from before January (`opt_<lc>/`: A/01, A/03, A/06, A/45, C/02, D/10, m03_sanctum). When C/02 is retaken, add the caption "The bar under a game shows how many of its words you have reviewed." (translations ready in the kit, `upd/<lc>.txt`, line #CAP).
