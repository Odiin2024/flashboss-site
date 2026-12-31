#!/usr/bin/env python3
"""Build locale pages from a phrase catalogue (Portuguese and Indonesian, 2026-12-30).

    python3 scripts/l10n/segments.py list home pt        # segments with no translation yet
    python3 scripts/l10n/segments.py build pt home index # write home.pt.html, index.pt.html
    python3 scripts/l10n/segments.py build pt            # every page of PAGES
    python3 scripts/l10n/segments.py wire                # hreflang, switcher and redirect on all siblings

The English page is the only template. It is cut into SEGMENTS: runs of text with
their inline tags, the tags written as <1>…</1> so a translation never retypes an
href. catalog/<loc>.json maps an English segment to its translation. A phrase that
returns on ten pages is translated once; "<page>::<segment>" overrides it on one page.
catalog/<loc>.json also holds "js": {page: {english: translation}} for strings inside
<script> and <style>, replaced literally.

A segment without a translation stops the page from being written, so an edit to the
English page can never leave a stray English sentence in a translated one. A segment
that is meant to stay as it is (a German sample word, a pack name) is in the
catalogue with the value "=".

Translations are placed by position. The mechanical half (lang, canonical, hreflang,
switcher, links, Steam language, numerals) is localize_new_pages.build().
Run scripts/stamp_nav.py afterwards: it owns the menu.
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import localize_new_pages as L

PAGES = ["wordlists", "lessons", "index", "home", "packs", "voices", "about", "resources",
         "english", "german", "spanish", "italian", "french", "esperanto", "latin", "swahili",
         "toki-pona", "the-guide", "immersion", "german-roots", "norman-roots", "latin-roots",
         "greek-roots", "in-development", "affiliate"]
INLINE = {"a", "b", "i", "em", "strong", "span", "br", "code", "small", "sup", "sub", "u",
          "abbr", "wbr", "kbd", "cite", "q", "mark", "s"}
VOID = {"br", "wbr", "img", "meta", "link", "input", "hr", "source"}
HOLES = re.compile(r'<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<nav\b[^>]*fbnav[^>]*>.*?</nav>'
                   r'|<div class="lang-switch">.*?</ul>\s*</div>|<title>.*?</title>', re.S | re.I)
TAG = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)[^>]*?(/?)>', re.S)
ATTR = re.compile(r'\b(alt|aria-label|placeholder|title)="([^"]*)"')
META = re.compile(r'(<meta (?:name="(?:twitter:title|twitter:description|twitter:image:alt|description)"'
                  r'|property="(?:og:title|og:description|og:image:alt)") content=")([^"]*)(")')
WORDS = re.compile(r'[^\W\d_]{2}')
NAVBITS = re.compile(r'(<span class="fb-here">|<a class="fb-extra"[^>]*>)(.*?)(?=</)', re.S)


def words(t):
    return bool(WORDS.search(re.sub(r'&[a-zA-Z#0-9]+;|</?\d+/?>', ' ', t)))


def tokens(s):
    """[(kind, start, end, tagname)] with kind text/open/close/void/wall."""
    out, pos = [], 0
    def text_and_tags(a, b):
        p = a
        for m in TAG.finditer(s, a, b):
            if m.start() > p:
                out.append(["text", p, m.start(), ""])
            n = m.group(2).lower()
            k = "void" if (n in VOID or m.group(3)) else ("close" if m.group(1) else "open")
            out.append([k, m.start(), m.end(), n])
            p = m.end()
        if p < b:
            out.append(["text", p, b, ""])
    for h in HOLES.finditer(s):
        text_and_tags(pos, h.start())
        out.append(["wall", h.start(), h.end(), ""])
        pos = h.end()
    text_and_tags(pos, len(s))
    return out


def segments(s):
    """Yield (start, end) of every translatable run."""
    tk = tokens(s)
    stack, match, hasblock = [], {}, set()
    for i, (k, a, b, n) in enumerate(tk):
        if k == "open":
            stack.append(i)
        elif k == "close":
            for j in range(len(stack) - 1, -1, -1):
                if tk[stack[j]][3] == n:
                    o = stack[j]; del stack[j:]
                    match[o] = i; match[i] = o
                    break
        if (k in ("open", "void") and n not in INLINE) or k == "wall":
            for o in stack[:-1] if k == "open" else stack:
                hasblock.add(o)
    def is_wall(i):
        k, a, b, n = tk[i]
        if k == "text": return False
        if k == "wall" or n not in INLINE: return True
        if k == "void": return False
        if i not in match: return True
        return (i if k == "open" else match[i]) in hasblock
    runs, cur = [], []
    for i in range(len(tk)):
        if is_wall(i):
            if cur: runs.append(cur)
            cur = []
        else:
            cur.append(i)
    if cur: runs.append(cur)

    def emit(run):
        # trim blank text, unwrap a single enclosing element, split tag-only siblings
        while run and tk[run[0]][0] == "text" and not s[tk[run[0]][1]:tk[run[0]][2]].strip(): run = run[1:]
        while run and tk[run[-1]][0] == "text" and not s[tk[run[-1]][1]:tk[run[-1]][2]].strip(): run = run[:-1]
        if not run: return
        if tk[run[0]][0] == "open" and match.get(run[0]) == run[-1]:
            yield from emit(run[1:-1]); return
        depth, own, tops = 0, False, []
        start = None
        for i in run:
            k, a, b, n = tk[i]
            if depth == 0:
                if k == "text" and words(s[a:b]): own = True
                if k == "open": start = i
            if k == "open": depth += 1
            elif k == "close":
                depth -= 1
                if depth == 0: tops.append((start, i))
        if not own and tops:
            for x, y in tops: yield from emit(list(range(x, y + 1)))
            return
        a, b = tk[run[0]][1], tk[run[-1]][2]
        t = s[a:b]; a += len(t) - len(t.lstrip()); b -= len(t) - len(t.rstrip())
        if words(re.sub(r'<[^>]*>', ' ', s[a:b])): yield a, b
    for r in runs:
        yield from emit(r)
    for m in NAVBITS.finditer(s):
        yield m.start(2), m.end(2)


KEEP_ENT = {"&amp;", "&lt;", "&gt;", "&nbsp;", "&quot;"}
def plain(t):
    return re.sub(r'&[a-zA-Z#0-9]+;', lambda m: m.group(0) if m.group(0) in KEEP_ENT
                  else html.unescape(m.group(0)), t)


def encode(raw):
    """HTML run -> ('text with <1>…</1>', {'<1>': '<a href=…>', …})"""
    tags, stack, n = {}, [], 0
    out, p = [], 0
    for m in TAG.finditer(raw):
        out.append(raw[p:m.start()]); p = m.end()
        name = m.group(2).lower()
        if name in VOID or m.group(3):
            n += 1; key = f"<{n}/>"
        elif m.group(1):
            key = f"</{stack.pop()}>"
        else:
            n += 1; stack.append(n); key = f"<{n}>"
        tags[key] = m.group(0); out.append(key)
    out.append(raw[p:])
    return re.sub(r'\s+', ' ', plain("".join(out))).strip(), tags


def decode(t, tags, where):
    used = re.findall(r'</?\d+/?>', t)
    if sorted(used) != sorted(tags):
        raise SystemExit(f"{where}: tags {sorted(set(tags) ^ set(used))} do not match in: {t[:90]}")
    return re.sub(r'</?\d+/?>', lambda m: tags[m.group(0)], t)


def load(loc):
    f = pathlib.Path(__file__).with_name("catalog") / f"{loc}.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"text": {}, "js": {}}


def lookup(cat, page, key):
    v = cat["text"].get(f"{page}::{key}", cat["text"].get(key))
    return key if v == "=" else v


def wanted(page):
    """Every English string of the page, in document order."""
    s = (ROOT / f"{page}.html").read_text(encoding="utf-8")
    out = [html_title(s)]
    out += [plain(m.group(2)) for m in META.finditer(s)]
    out += [encode(s[a:b])[0] for a, b in sorted(segments(s))]
    clean = HOLES.sub(" ", s)
    out += [plain(m.group(2)) for m in ATTR.finditer(clean) if words(m.group(2))]
    return list(dict.fromkeys(x for x in out if x))


def html_title(s):
    return plain(re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip())


def build(page, loc):
    cat = load(loc)
    s = (ROOT / f"{page}.html").read_text(encoding="utf-8")
    missing = [w for w in wanted(page) if lookup(cat, page, w) is None]
    if missing:
        print(f"  {page}.{loc}.html NOT WRITTEN, {len(missing)} segments without a translation, "
              f"first: {missing[0][:80]!r}")
        return False
    title = lookup(cat, page, html_title(s))
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    description = lookup(cat, page, plain(m.group(1))) if m else ""
    for a, b in sorted(segments(s), reverse=True):
        key, tags = encode(s[a:b])
        s = s[:a] + decode(lookup(cat, page, key), tags, f"{page}.{loc}") + s[b:]
    # attributes, outside the holes
    parts, p = [], 0
    fix = lambda t: ATTR.sub(lambda m: f'{m.group(1)}="{lookup(cat, page, plain(m.group(2))) or m.group(2)}"'
                             if words(m.group(2)) else m.group(0), t)
    for h in HOLES.finditer(s):
        parts += [fix(s[p:h.start()]), h.group(0)]; p = h.end()
    s = "".join(parts) + fix(s[p:])
    s = META.sub(lambda m: m.group(1) + (lookup(cat, page, plain(m.group(2))) or m.group(2)) + m.group(3), s)
    for en, tr in {**cat["js"].get("*", {}), **cat["js"].get(page, {})}.items():
        if en in s:
            s = s.replace(en, tr)
        elif en in cat["js"].get(page, {}):
            raise SystemExit(f"{page}.{loc}: script string not found any more: {en[:90]}")
    out = L.build(page, loc, {}, title, description, src=s)
    pdf = f"FlashBoss_Player_Manual_{loc.upper()}.pdf"          # the manual in the page's own language
    if (ROOT / "manual" / pdf).exists():
        out = out.replace("FlashBoss_Player_Manual_EN.pdf", pdf)
    (ROOT / L.page_name(page, loc)).write_text(out, encoding="utf-8")
    print(f"  wrote {L.page_name(page, loc)}  ({len(out):,} bytes)")
    return True


def wire():
    """Give every existing page the hreflang line and the switcher entry of each pt/id sibling
    on disk, and lang-redirect.js the locale. Adds only what is missing."""
    touched = 0
    for page in PAGES:
        new = [l for l in ("pt", "id") if (ROOT / L.page_name(page, l)).exists()]
        for loc in L.LOCALES:
            f = ROOT / L.page_name(page, loc)
            if not f.exists():
                continue
            s0 = s = f.read_text(encoding="utf-8")
            for l in new:
                if f'hreflang="{l}"' not in s:
                    s = re.sub(r'(<link rel="alternate" hreflang="x-default")',
                               f'<link rel="alternate" hreflang="{l}" href="{L.page_url(page, l)}">\n\\1', s, count=1)
                if f">{L.NATIVE[l]}</a>" not in s:
                    s = re.sub(r'(<ul class="lang-menu"[^>]*>.*?)(\s*</ul>)', lambda m: m.group(1) +
                               f'\n      <li><a href="{L.page_name(page, l)}">{L.NATIVE[l]}</a></li>' + m.group(2),
                               s, count=1, flags=re.S)
                if f'hreflang="{l}"' not in s or f">{L.NATIVE[l]}</a>" not in s:
                    raise SystemExit(f"{f.name}: no place found for {l}")
            if s != s0:
                f.write_text(s, encoding="utf-8"); touched += 1
        f = ROOT / "lang-redirect.js"
        js = f.read_text(encoding="utf-8")
        for l in new:
            js = re.sub(rf"('{page}':\s*\[)([^\]]*)\]", lambda m: m.group(0) if f"'{l}'" in m.group(2)
                        else f"{m.group(1)}{m.group(2)}, '{l}']", js)
        f.write_text(js, encoding="utf-8")
    print(f"  wired {touched} pages")


if __name__ == "__main__":
    import os
    os.chdir(ROOT)
    cmd = sys.argv[1]
    if cmd == "wire":
        wire()
    elif cmd == "list":
        cat = load(sys.argv[3])
        for w in wanted(sys.argv[2]):
            if lookup(cat, sys.argv[2], w) is None:
                print(w)
    else:
        ok = [build(p, sys.argv[2]) for p in (sys.argv[3:] or PAGES)]
        sys.exit(0 if all(ok) else 1)
