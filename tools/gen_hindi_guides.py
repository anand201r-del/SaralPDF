"""Build the Hindi guides (/hi/guides/...) from the English guides and tools/hi_guides.json.

Run from the repo root after changing an English guide or a translation:
    python3 tools/gen_hindi_guides.py
Each paragraph, heading, list item and table cell of the English article is replaced, in order,
by its Hindi version from hi_guides.json, so the two languages keep the same structure.
Both versions get hreflang links to each other and a visible language link.
"""
import json
import os
import re

SITE = "https://saralpdf.in"
DATA = json.load(open("tools/hi_guides.json", encoding="utf-8"))
BLOCK = re.compile(r"<(h1|h2|h3|p|li|th|td|dt|dd)((?: [^>]*)?)>(.*?)</\1>", re.S)
UI = {  # header, aside and footer words (the same Hindi the tools use)
    "Home": "होम", "Compress PDF": "PDF छोटा करें", "Compress Image": "इमेज छोटी करें", "Exam Photo": "परीक्षा फ़ोटो",
    "Image to PDF": "इमेज से PDF", "Merge PDF": "PDF जोड़ें", "Guides": "गाइड", "All tools": "सभी टूल्स", "Contact": "संपर्क",
    "Install app": "ऐप इंस्टॉल करें", "Free PDF &amp; photo tools": "मुफ़्त PDF और फ़ोटो टूल्स",
    "PDF tools": "PDF टूल्स", "Image tools": "इमेज टूल्स", "For exam and job forms": "परीक्षा और नौकरी फ़ॉर्म के लिए", "Company": "कंपनी",
    "Split PDF": "PDF के पेज अलग करें", "PDF to Image": "PDF से इमेज", "PDF to 300 KB": "PDF को 300 KB", "PDF to 1 MB": "PDF को 1 MB",
    "Resize Image": "इमेज का साइज़ बदलें", "Crop Image": "इमेज क्रॉप करें", "Convert Image": "इमेज फ़ॉर्मेट बदलें",
    "Enhance Quality": "क्वालिटी सुधारें", "Remove Background": "बैकग्राउंड हटाएँ", "Exam Photo &amp; Signature": "परीक्षा फ़ोटो और हस्ताक्षर",
    "Name &amp; Date on Photo": "फ़ोटो पर नाम और तारीख", "Join Photo &amp; Signature": "फ़ोटो और हस्ताक्षर जोड़ें",
    "Photo to 20 KB": "फ़ोटो को 20 KB", "Photo to 50 KB": "फ़ोटो को 50 KB", "Photo size in cm to pixels": "फ़ोटो साइज़: cm से पिक्सेल",
    "Passport Photo Sheet": "पासपोर्ट फ़ोटो शीट", "Kruti Dev to Unicode": "कृतिदेव से यूनिकोड", "All guides": "सभी गाइड", "About": "हमारे बारे में", "Privacy Policy": "गोपनीयता नीति", "Terms": "नियम",
    "More guides": "और गाइड", "Your privacy": "आपकी गोपनीयता", "PDF": "PDF", "Exam forms": "परीक्षा फ़ॉर्म", "Photos": "फ़ोटो",
    "Exam &amp; job forms": "परीक्षा और नौकरी फ़ॉर्म", "Hindi typing": "हिंदी टाइपिंग",
    "Free PDF and photo tools for exam and job forms. Everything runs in your browser, so your files are never uploaded.":
        "परीक्षा और नौकरी फ़ॉर्म के लिए मुफ़्त PDF और फ़ोटो टूल्स। सब कुछ आपके ब्राउज़र में चलता है, इसलिए आपकी फ़ाइलें कभी अपलोड नहीं होतीं।",
    "© 2026 SaralPDF. Made in India.": "© 2026 SaralPDF. भारत में बना।", "© 2026 SaralPDF · Made in India": "© 2026 SaralPDF · भारत में बना",
    "Not affiliated with any exam board or government body. Always follow your official notification.":
        "किसी परीक्षा बोर्ड या सरकारी संस्था से संबद्ध नहीं। हमेशा अपनी आधिकारिक अधिसूचना का पालन करें।",
}
OPEN = {"Merge PDF": "PDF जोड़ें", "Compress PDF": "PDF छोटा करें", "Compress Image": "इमेज छोटी करें", "Image to PDF": "इमेज से PDF",
        "Resize Image": "इमेज का साइज़ बदलें", "Remove Background": "बैकग्राउंड हटाएँ", "Enhance Quality": "क्वालिटी सुधारें",
        "Convert Image": "इमेज फ़ॉर्मेट बदलें", "PDF to Image": "PDF से इमेज", "Exam Photo &amp; Signature": "परीक्षा फ़ोटो और हस्ताक्षर",
        "Passport Photo Sheet": "पासपोर्ट फ़ोटो शीट", "Kruti Dev to Unicode": "कृतिदेव से यूनिकोड", "Clean Signature": "हस्ताक्षर साफ़ करें",
        "Crop Image": "इमेज क्रॉप करें", "Photo Checker": "फ़ोटो चेकर", "Split PDF": "PDF के पेज अलग करें",
        "Age Calculator": "उम्र कैलकुलेटर", "Sign PDF": "PDF पर हस्ताक्षर करें", "Image to Text": "इमेज से टेक्स्ट"}
FONT = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;600;700&display=optional">\n'
        '<style>:root{--f-body:"Hanken Grotesk","Noto Sans Devanagari",system-ui,sans-serif;--f-display:"Bricolage Grotesque","Noto Sans Devanagari",system-ui,sans-serif}</style>\n')


def plain(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).replace("&amp;", "&").replace("&#x27;", "'").strip()


TOOLS = {"compress-pdf", "compress-image", "image-to-pdf", "merge-pdf", "pdf-to-image", "resize-image", "crop-image",
         "exam-photo-signature", "convert-image", "enhance", "remove-background", "photo-name-date", "join-photo-signature",
         "split-pdf", "delete-pdf-pages", "rotate-pdf", "clean-signature", "photo-checker", "passport-photo-sheet",
         "krutidev-to-unicode", "age-calculator", "sign-pdf", "image-to-text"}


def hi_links(h):
    """tool links open the tool in Hindi; guide links go to the Hindi guide"""
    # only guides that have a Hindi version; the others stay English
    h = re.sub(r'href="/guides/([^"]*)"', lambda m: f'href="/hi/guides/{m.group(1)}"' if m.group(1) == "" or m.group(1).rstrip("/") in DATA["guides"] else m.group(0), h)
    h = re.sub(r'href="/((?:compress-pdf|compress-image)-to-[a-z0-9]+/)"', r'href="/\1?lang=hi"', h)
    return re.sub(r'href="/([a-z0-9-]+)/"', lambda m: f'href="{hi_tool(m.group(1))}"' if m.group(1) in TOOLS else m.group(0), h)


def hi_tool(slug):
    """the Hindi tool page (tools/gen_hindi_tools.py) when there is one, else the English page opened in Hindi"""
    return f"/hi/{slug}/" if os.path.exists(f"hi/{slug}/index.html") else f"/{slug}/?lang=hi"


def chrome(s):
    """translate header, aside and footer words that sit alone between tags"""
    return re.sub(r">([^<>]+)<", lambda m: ">" + UI.get(m.group(1).strip(), m.group(1)) + "<", s)


def alternates(path):
    return (f'<link rel="alternate" hreflang="en" href="{SITE}/{path}">\n'
            f'<link rel="alternate" hreflang="hi" href="{SITE}/hi/{path}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}/{path}">\n')


def add_alternates_to_english(path):
    f = f"{path}index.html"
    s = open(f, encoding="utf-8").read()
    if 'hreflang="hi"' not in s:
        s = re.sub(r'(<link rel="canonical" href="[^"]*">\n)', lambda m: m.group(1) + alternates(path), s, count=1)
    link = f'<p class="lang-switch"><a href="/hi/{path}" hreflang="hi" lang="hi">हिंदी में पढ़ें</a></p>'
    if "lang-switch" not in s:
        s = re.sub(r'(<p class="meta">.*?</p>|</h1>)', lambda m: m.group(1) + "\n      " + link, s, count=1, flags=re.S)
    open(f, "w", encoding="utf-8").write(s)


def head(s, path, title, desc):
    s = s.replace('<html lang="en">', '<html lang="hi">', 1)
    s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">\n(?:<link rel="alternate"[^>]*>\n)*',
               f'<link rel="canonical" href="{SITE}/hi/{path}">\n' + alternates(path), s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{SITE}/hi/{path}">', s, count=1)
    return s.replace("</head>", FONT + "</head>", 1)


def guide(slug, g):
    path = f"guides/{slug}/"
    add_alternates_to_english(path)
    s = open(f"{path}index.html", encoding="utf-8").read()
    a0, a1 = s.index("<article"), s.index("</article>")
    art, blocks = s[a0:a1], iter(g["blocks"])
    pairs = []

    def swap(m):
        if "lang-switch" in m.group(2):
            return m.group(0)
        hi = next(blocks)
        pairs.append((plain(m.group(3)), plain(hi)))
        return f"<{m.group(1)}{m.group(2)}>{hi_links(hi)}</{m.group(1)}>"

    art = BLOCK.sub(swap, art)
    assert next(blocks, None) is None, f"{slug}: more Hindi blocks than English ones"
    art = re.sub(r'<p class="lang-switch">.*?</p>', f'<p class="lang-switch"><a href="/{path}" hreflang="en" lang="en">Read in English</a></p>', art, flags=re.S)
    art = re.sub(r">Open ([^<]+)</a>", lambda m: f">{OPEN.get(m.group(1), m.group(1))} खोलें</a>", art)
    art = re.sub(r'<a class="btn" href="/([a-z0-9-]+)/"', lambda m: f'<a class="btn" href="{hi_tool(m.group(1))}"', art)
    art = art.replace('<a href="/guides/">Guides</a>', '<a href="/hi/guides/">गाइड</a>')
    s = s[:a0] + chrome(art) + s[a1:]
    # aside: Hindi guide titles and links
    for other, og in DATA["guides"].items():
        s = s.replace(f'href="/guides/{other}/">', f'href="/hi/guides/{other}/">')
        en_title = plain(re.search(r"<h1>(.*?)</h1>", open(f"guides/{other}/index.html", encoding="utf-8").read(), re.S).group(1))
        s = s.replace(f">{en_title}</a>", f">{og['blocks'][0]}</a>")
    s = s.replace("Every SaralPDF tool runs in your browser. Your files are never uploaded.",
                  "SaralPDF का हर टूल आपके ब्राउज़र में चलता है। आपकी फ़ाइलें कभी अपलोड नहीं होतीं।")
    before, after = s[:s.index("<body>")], s[s.index("<body>"):]
    after = hi_links(after).replace('href="/hi/{0}" hreflang="en"'.format(path), 'href="/{0}" hreflang="en"'.format(path))
    s = head(before, path, f"{g['blocks'][0]} | SaralPDF", g["description"]) + chrome(after)
    # structured data in Hindi
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    ld = json.loads(m.group(1))
    swap_text = dict(pairs)

    def tr(o):
        if isinstance(o, dict):
            return {k: (tr(v) if k not in ("url", "@type", "@context", "datePublished", "dateModified") else v) for k, v in o.items()}
        if isinstance(o, list):
            return [tr(x) for x in o]
        if isinstance(o, str):
            return swap_text.get(o, o)
        return o
    ld = tr(ld)
    for item in ld.get("@graph", [ld]):
        if item.get("@type") == "Article":
            item.update(headline=g["blocks"][0], description=g["description"], url=f"{SITE}/hi/{path}", inLanguage="hi")
    s = s[:m.start(1)] + json.dumps(ld, ensure_ascii=False) + s[m.end(1):]
    import os
    os.makedirs(f"hi/{path}", exist_ok=True)
    open(f"hi/{path}index.html", "w", encoding="utf-8").write(s)
    return path


def index():
    path = "guides/"
    add_alternates_to_english(path)
    s = open("guides/index.html", encoding="utf-8").read()
    ix = DATA["index"]
    s = s.replace("<h1>Guides</h1>", f"<h1>{ix['title']}</h1>", 1)
    s = re.sub(r'(<h1>.*?</h1>.*?<p>)(.*?)(</p>)', lambda m: m.group(1) + ix["lede"] + m.group(3), s, count=1, flags=re.S)
    s = re.sub(r'<p class="lang-switch">.*?</p>', '<p class="lang-switch"><a href="/guides/" hreflang="en" lang="en">Read in English</a></p>', s, flags=re.S)
    for slug, g in DATA["guides"].items():
        s = re.sub(r'<a class="card" href="/guides/%s/">.*?</a>' % slug,
                   f'<a class="card" href="/hi/guides/{slug}/">\n        <span class="kicker">{g["kicker"]}</span>\n        <h2>{g["blocks"][0]}</h2>\n'
                   f'        <p>{g["card"]}</p>\n        <span class="more">{ix["more"]}</span>\n      </a>', s, count=1, flags=re.S)
    before, after = s[:s.index("<body>")], s[s.index("<body>"):]
    after = hi_links(after).replace('href="/hi/guides/" hreflang="en"', 'href="/guides/" hreflang="en"')
    s = head(before, path, "हिंदी गाइड: फ़ॉर्म के लिए फ़ोटो और PDF | SaralPDF", ix["description"]) + chrome(after)
    import os
    os.makedirs("hi/guides", exist_ok=True)
    open("hi/guides/index.html", "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    for slug, g in DATA["guides"].items():
        print("hi/" + guide(slug, g))
    index()
    print("hi/guides/")
    import guide_figures
    guide_figures.put_all()
