"""Build the guides written in tools/new_guides_text.py: the English page /guides/<slug>/, its card on
/guides/, its sitemap entries, and its Hindi blocks in tools/hi_guides.json. It also refreshes the
"More guides" list on every English guide. Then run tools/gen_hindi_guides.py for the Hindi pages.

    python3 tools/build_guides.py && python3 tools/gen_hindi_guides.py
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from new_guides_text import G  # noqa: E402
import guide_figures  # noqa: E402

SITE = "https://saralpdf.in"
DATE, DATE_EN, DATE_HI = "2026-12-30", "30 December 2026", "30 दिसंबर 2026"
TEMPLATE = "guides/heic-to-jpg/index.html"


def article(slug, g):
    url, name = g["tool"]
    kick = html.escape(g["kicker"][0])
    out = [f'<article>\n      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/guides/">Guides</a><span>/</span><span>{kick}</span></nav>',
           f"      <h1>{html.escape(g['title'][0])}</h1>",
           f'      <p class="meta">By Anand Kumar · Updated {DATE_EN}</p>',
           f'      <div class="try"><p>Free, private, and nothing is uploaded.</p><a class="btn" href="{url}">Open {html.escape(name)}</a></div>\n']
    hi = [g["title"][1], f"लेखक: आनंद कुमार · अपडेट: {DATE_HI}", "मुफ़्त, प्राइवेट, और कुछ भी अपलोड नहीं होता।"]
    faq = []
    for b in g["blocks"]:
        kind = b[0]
        if kind == "lead":
            out.append(f'      <p class="lead">{b[1]}</p>\n'); hi.append(b[2])
        elif kind == "h2":
            out.append(f"      <h2>{b[1]}</h2>"); hi.append(b[2])
        elif kind == "p":
            out.append(f"      <p>{b[1]}</p>"); hi.append(b[2])
        elif kind == "tip":
            out.append(f'      <p class="tip">{b[1]}</p>'); hi.append(b[2])
        elif kind in ("ol", "ul"):
            cls = ' class="steps"' if kind == "ol" else ""
            out.append(f"      <{kind}{cls}>\n" + "\n".join(f"        <li>{en}</li>" for en, _ in b[1]) + f"\n      </{kind}>\n")
            hi += [h for _, h in b[1]]
        elif kind == "faq":
            faq = b[1]
            out.append('      <section class="faq"><h2>Frequently asked questions</h2>\n' +
                       "\n".join(f"        <h3>{q}</h3>\n        <p>{a}</p>" for q, _, a, _ in faq) + "\n      </section>")
            hi.append("अक्सर पूछे जाने वाले सवाल")
            for _, qh, _, ah in faq:
                hi += [qh, ah]
    out.append(f'      <div class="try"><p>Ready? It takes less than a minute.</p><a class="btn" href="{url}">Open {html.escape(name)}</a></div>\n    </article>')
    hi.append("तैयार हैं? एक मिनट से भी कम लगता है।")
    return "\n".join(out), hi, faq


def plain(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h))


def page(slug, g):
    s = open(TEMPLATE, encoding="utf-8").read()
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n', "", s)
    url = f"{SITE}/guides/{slug}/"
    e = lambda x: html.escape(x, quote=True)
    s = re.sub(r"<title>.*?</title>", f"<title>{e(g['seo'])}</title>", s, count=1)
    for k in ('name="description"', 'property="og:description"'):
        s = re.sub(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{e(g["desc"][0])}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(g["seo"])}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s, count=1)
    art, hi, faq = article(slug, g)
    s = re.sub(r"<article>.*?</article>", lambda m: art, s, count=1, flags=re.S)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": g["title"][0], "description": g["desc"][0], "url": url, "datePublished": DATE, "dateModified": DATE,
         "author": {"@type": "Person", "name": "Anand Kumar"}, "publisher": {"@type": "Organization", "name": "SaralPDF", "url": SITE}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, _, a, _ in faq]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>", s, count=1)
    os.makedirs(f"guides/{slug}", exist_ok=True)
    open(f"guides/{slug}/index.html", "w", encoding="utf-8").write(s)
    return hi


def card(slug, g):
    return (f'    <a class="card" href="/guides/{slug}/">\n      <span class="kicker">{html.escape(g["kicker"][0])}</span>\n'
            f'      <h2>{html.escape(g["title"][0])}</h2>\n      <p>{html.escape(g["card"][0])}</p>\n      <span class="more">Read guide →</span>\n    </a>\n')


def all_guides():
    out = []
    for f in sorted(os.listdir("guides")):
        p = f"guides/{f}/index.html"
        if os.path.exists(p):
            h1 = re.search(r"<h1>(.*?)</h1>", open(p, encoding="utf-8").read(), re.S).group(1).strip()
            out.append((f, h1))
    return out


def asides():
    """Every English guide lists the others: the newest first, then the rest."""
    guides = all_guides()
    order = list(G) + [s for s, _ in guides if s not in G]
    titles = dict(guides)
    for slug, _ in guides:
        p = f"guides/{slug}/index.html"
        s = open(p, encoding="utf-8").read()
        items = "\n".join(f'          <li><a href="/guides/{o}/">{titles[o]}</a></li>' for o in order if o != slug)
        s2 = re.sub(r'(<h2>More guides</h2>\s*<ul>\n).*?(\n\s*</ul>)', lambda m: m.group(1) + items + m.group(2), s, count=1, flags=re.S)
        if s2 != s:
            open(p, "w", encoding="utf-8").write(s2)


if __name__ == "__main__":
    data = json.load(open("tools/hi_guides.json", encoding="utf-8"))
    ix = open("guides/index.html", encoding="utf-8").read()
    sm = open("sitemap.xml", encoding="utf-8").read()
    for slug, g in G.items():
        hi = page(slug, g)
        data["guides"][slug] = {"blocks": hi, "description": g["desc"][1], "kicker": g["kicker"][1], "card": g["card"][1]}
        if f'href="/guides/{slug}/"' not in ix:
            ix = ix.replace("  </main>", card(slug, g) + "  </main>", 1)
        for u in (f"{SITE}/guides/{slug}/", f"{SITE}/hi/guides/{slug}/"):
            if f"<loc>{u}</loc>" not in sm:
                sm = sm.replace("</urlset>", f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{DATE}</lastmod>\n    <priority>0.6</priority>\n  </url>\n</urlset>")
        print("guides/" + slug)
    open("guides/index.html", "w", encoding="utf-8").write(ix)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    json.dump(data, open("tools/hi_guides.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    asides()
    guide_figures.put_all()
