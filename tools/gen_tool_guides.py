"""Long-form help under each tool ("When you need it", common problems, tips, how it works).

Run from the repo root after changing tools/guide_text_*.py, in this order:
    python3 tools/gen_size_pages.py && python3 tools/gen_exam_pages.py   # copies of tool pages (they drop the guide)
    python3 tools/gen_tool_guides.py                                     # every page's own guide
    python3 tools/gen_hindi_tools.py && python3 tools/prerender.py       # Hindi pages get the Hindi guide

The size pages, exam pages and Delete/Rotate PDF pages get their own English text (guide_text_pages.py).
Age Calculator, Sign PDF and Image to Text are in guide_text_new.py (run tools/build_tool_pages.py before this).
The English text goes into each English tool page, after its "How to use it" section. The section is
marked data-noi18n, so the language button leaves it alone; tools/gen_hindi_tools.py puts the Hindi
text in its place on the Hindi page. Keeping the Hindi here, not in assets/hi.js, keeps hi.js small.
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide_text_pdf import GUIDES as PDF  # noqa: E402
from guide_text_img import GUIDES as IMG  # noqa: E402
from guide_text_pages import GUIDES as PAGES  # noqa: E402
from guide_text_new import GUIDES as NEW  # noqa: E402

GUIDES = {**PDF, **IMG, **PAGES, **NEW}
SECTION = re.compile(r'\n[ \t]*<section class="tool-guide".*?</section>', re.S)
TITLE = {"en": "Everything you need to know", "hi": "पूरी जानकारी"}


def lead(x):
    """Bold lead of a list item, ending in punctuation, like Format: or The file is too big."""
    return x if x[-1] in ".?!:।" else x + ":"


def render(slug, lang):
    g = GUIDES[slug]
    e = lambda x: html.escape(x, quote=False)
    out = []
    for i, (h, blocks) in enumerate(g[lang]):
        out.append(f"<h3>{e(h)}</h3>")
        for b in blocks:
            if isinstance(b, str):
                out.append(f"<p>{e(b)}</p>")
            else:
                items = "".join(f"<li><strong>{e(lead(x[0]))}</strong> {e(x[1])}</li>" if isinstance(x, tuple) else f"<li>{e(x)}</li>" for x in b)
                out.append(f"<ul>{items}</ul>")
    hid = f"tg-h-{g['tool']}"
    return (f'\n  <section class="tool-guide" data-tool-content="{g["tool"]}" data-noi18n aria-labelledby="{hid}">\n'
            f'    <h2 id="{hid}">{TITLE[lang]}</h2>\n    ' + "\n    ".join(out) + "\n  </section>")


def strip(page):
    """The page without its guide section (for pages copied from a tool page, like the size pages)."""
    return SECTION.sub("", page)


def put(page, slug, lang):
    """Insert (or replace) the guide section right after the tool's "How to use it" section."""
    page = strip(page)
    tool = GUIDES[slug]["tool"]
    m = re.search(r'<section class="tool-info[^"]*" data-tool-content="%s">.*?</section>' % tool, page, re.S)
    assert m, slug
    return page[:m.end()] + render(slug, lang) + page[m.end():]


def words(slug, lang="en"):
    text = " ".join(h + " " + " ".join(b if isinstance(b, str) else " ".join(x if isinstance(x, str) else " ".join(x) for x in b) for b in bl)
                    for h, bl in GUIDES[slug][lang])
    return len(text.split())


if __name__ == "__main__":
    for slug in GUIDES:
        p = f"{slug}/index.html"
        s = open(p, encoding="utf-8").read()
        s2 = put(s, slug, "en")
        if s2 != s:
            open(p, "w", encoding="utf-8").write(s2)
        print(f"{slug}: {words(slug)} words")
