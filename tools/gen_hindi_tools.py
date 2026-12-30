"""Hindi tool pages (/hi/<tool>/): each English tool page with its text already in Hindi, so Google
can index the Hindi page and Hindi users see Hindi from the first paint.

Run from the repo root after changing a tool page or assets/hi.js:
    python3 tools/gen_hindi_tools.py
The Hindi comes from assets/hi.js, the same dictionary the language button uses, plus the
titles and descriptions below. Text with no Hindi in hi.js stays in English (the script lists it).
"""
import html
import os
import json
import re
import subprocess

import prerender
import gen_tool_guides

SITE = "https://saralpdf.in"
PAGES = {
    "image-to-pdf": ("इमेज से PDF – JPG, PNG फ़ोटो को PDF में बदलें, मुफ़्त | SaralPDF",
                     "फ़ोटो और स्कैन को एक PDF में बदलें। पेज का साइज़ चुनें, क्रम बदलें और PDF को KB सीमा में रखें। मुफ़्त, कुछ भी अपलोड नहीं होता।"),
    "merge-pdf": ("PDF जोड़ें – कई PDF फ़ाइलों को एक में मिलाएँ, मुफ़्त | SaralPDF",
                  "सर्टिफ़िकेट और दस्तावेज़ों की कई PDF को अपने क्रम में एक PDF में जोड़ें। मुफ़्त और प्राइवेट, फ़ाइलें आपके डिवाइस से बाहर नहीं जातीं।"),
    "compress-pdf": ("PDF कंप्रेस करें – PDF साइज़ 1 MB, 500 KB, 200 KB तक कम करें | SaralPDF",
                     "स्कैन की हुई PDF का साइज़ फ़ॉर्म की अपलोड सीमा जैसे 1 MB, 500 KB या 200 KB तक कम करें। मुफ़्त, कुछ भी अपलोड नहीं होता।"),
    "pdf-to-image": ("PDF से JPG – PDF पेज को इमेज में बदलें, मुफ़्त | SaralPDF",
                     "PDF के हर पेज को JPG या PNG इमेज के रूप में सेव करें। मुफ़्त और प्राइवेट, सब कुछ आपके ब्राउज़र में होता है।"),
    "compress-image": ("इमेज कंप्रेस करें – फ़ोटो 20 KB, 50 KB, 100 KB में, मुफ़्त | SaralPDF",
                       "परीक्षा और नौकरी फ़ॉर्म के लिए JPG और PNG फ़ोटो को 20 KB, 50 KB या 100 KB जैसे सही साइज़ में कंप्रेस करें। मुफ़्त और प्राइवेट।"),
    "resize-image": ("इमेज का साइज़ बदलें – पिक्सेल, cm या इंच में, मुफ़्त | SaralPDF",
                     "फ़ोटो को सही पिक्सेल, cm, mm या इंच में बदलें, DPI के साथ। फ़ॉर्म के लिए KB सीमा भी रखें। मुफ़्त, कुछ भी अपलोड नहीं होता।"),
    "crop-image": ("इमेज क्रॉप करें – पासपोर्ट साइज़, स्क्वेयर या फ़्री क्रॉप | SaralPDF",
                   "फ़ोटो को पासपोर्ट साइज़, स्क्वेयर या किसी भी आकार में काटें। मुफ़्त और प्राइवेट, फ़ोटो आपके डिवाइस से बाहर नहीं जाती।"),
    "exam-photo-signature": ("परीक्षा फ़ोटो और हस्ताक्षर रिसाइज़र – SSC, IBPS, NEET, UPSC | SaralPDF",
                             "IBPS, SSC, NEET और UPSC फ़ॉर्म के लिए फ़ोटो और हस्ताक्षर को सही पिक्सेल और KB सीमा में बनाएँ। मुफ़्त और प्राइवेट।"),
    "convert-image": ("HEIC से JPG, PNG से JPG, JPG से PNG कन्वर्टर, मुफ़्त | SaralPDF",
                      "iPhone की HEIC फ़ोटो को JPG में बदलें, या JPG, PNG और WebP के बीच बदलें। मुफ़्त, कुछ भी अपलोड नहीं होता।"),
    "enhance": ("फ़ोटो और स्कैन की क्वालिटी सुधारें – दस्तावेज़ से छाया हटाएँ | SaralPDF",
                "अंधेरे और छाया वाले स्कैन और फ़ोटो को साफ़ करें, ताकि दस्तावेज़ पढ़ने में आसान हों। मुफ़्त और प्राइवेट।"),
    "remove-background": ("फ़ोटो का बैकग्राउंड हटाएँ – सफ़ेद बैकग्राउंड पासपोर्ट फ़ोटो | SaralPDF",
                          "AI से फ़ोटो का बैकग्राउंड हटाकर पासपोर्ट फ़ोटो के लिए सफ़ेद या ट्रांसपेरेंट बनाएँ। सब कुछ आपके ब्राउज़र में होता है, फ़ोटो अपलोड नहीं होती।"),
    "photo-name-date": ("फ़ोटो पर नाम और तारीख लिखें – मुफ़्त | SaralPDF",
                        "परीक्षा फ़ॉर्म के लिए पासपोर्ट फ़ोटो के नीचे या ऊपर अपना नाम और फ़ोटो की तारीख लिखें, KB सीमा के साथ। मुफ़्त, कुछ भी अपलोड नहीं होता।"),
    "join-photo-signature": ("फ़ोटो और हस्ताक्षर को एक इमेज में जोड़ें – मुफ़्त | SaralPDF",
                             "फ़ोटो और हस्ताक्षर को एक JPG में जोड़ें, ऊपर-नीचे या अगल-बगल, उन फ़ॉर्म के लिए जो एक ही अपलोड माँगते हैं। मुफ़्त और प्राइवेट।"),
    "clean-signature": ("हस्ताक्षर की फ़ोटो साफ़ करें – सफ़ेद बैकग्राउंड, गहरी स्याही, मुफ़्त | SaralPDF",
                        "हस्ताक्षर की फ़ोन फ़ोटो को साफ़ सफ़ेद कागज़ पर गहरी स्याही में बदलें। छाया और धूसर कागज़ हटाएँ, किनारे काटें। परीक्षा और नौकरी फ़ॉर्म के लिए। मुफ़्त, कुछ भी अपलोड नहीं होता।"),
    "photo-checker": ("परीक्षा फ़ॉर्म के लिए फ़ोटो चेकर – क्या मेरी फ़ोटो स्वीकार होगी? | SaralPDF",
                      "अपलोड से पहले फ़ोटो या हस्ताक्षर जाँचें: JPG, KB साइज़, पिक्सेल, आकार, बैकग्राउंड और रोशनी, IBPS, SSC, NEET और UPSC फ़ॉर्म के लिए। एक टैप में ठीक करें। मुफ़्त।"),
    "passport-photo-sheet": ("पासपोर्ट साइज़ फ़ोटो शीट – एक A4 पेज पर कई फ़ोटो प्रिंट करें, मुफ़्त | SaralPDF",
                             "पासपोर्ट साइज़ (3.5 × 4.5 cm) फ़ोटो की A4 या 4 × 6 इंच की प्रिंट वाली शीट बनाएँ, काटने की लाइनों के साथ। कॉपी की संख्या चुनें और PDF या JPG में सेव करें। मुफ़्त, फ़ोटो आपके फ़ोन से बाहर नहीं जाती।"),
    "krutidev-to-unicode": ("कृतिदेव से यूनिकोड कन्वर्टर – Kruti Dev से मंगल, मुफ़्त | SaralPDF",
                            "कृतिदेव 010 हिंदी टेक्स्ट को यूनिकोड (मंगल) में और वापस बदलें, टाइप करते ही। Word, WhatsApp या किसी भी ऑनलाइन फ़ॉर्म में कॉपी करें। मुफ़्त, आपका टेक्स्ट ब्राउज़र से बाहर नहीं जाता।"),
    "age-calculator": ("उम्र कैलकुलेटर – परीक्षा फ़ॉर्म की कट-ऑफ़ तारीख पर उम्र, मुफ़्त | SaralPDF",
                       "किसी भी तारीख पर, जैसे परीक्षा की कट-ऑफ़ तारीख पर, अपनी ठीक उम्र साल, महीने और दिन में जानें। छूट के साथ न्यूनतम और अधिकतम उम्र सीमा जाँचें। मुफ़्त और प्राइवेट।"),
    "sign-pdf": ("PDF पर हस्ताक्षर करें – अपने हस्ताक्षर की इमेज PDF पर लगाएँ, मुफ़्त | SaralPDF",
                 "PDF पर अपने हस्ताक्षर लगाएँ: हस्ताक्षर की फ़ोटो जोड़ें, उसका सफ़ेद बैकग्राउंड हटाएँ, सही जगह खींचें और सेव करें। मोबाइल पर चलता है। मुफ़्त, कुछ भी अपलोड नहीं होता।"),
    "image-to-text": ("इमेज से टेक्स्ट (OCR) – फ़ोटो से हिंदी और अंग्रेज़ी टेक्स्ट कॉपी करें, मुफ़्त | SaralPDF",
                      "फ़ोटो, स्क्रीनशॉट या स्कैन किए पेज से हिंदी, अंग्रेज़ी या दोनों में टेक्स्ट निकालें। कॉपी करें या .txt फ़ाइल में सेव करें। मुफ़्त, इमेज आपके ब्राउज़र में ही पढ़ी जाती है।"),
    "split-pdf": ("PDF अलग करें – पेज निकालें, हटाएँ या घुमाएँ, मुफ़्त | SaralPDF",
                  "PDF से चुने हुए पेज नई फ़ाइल में सेव करें, बेकार पेज हटाएँ या टेढ़े पेज घुमाएँ। टेक्स्ट साफ़ रहता है। मुफ़्त, कुछ भी अपलोड नहीं होता।"),
}
# the same elements the language switch leaves alone (assets/i18n-core.js SKIP)
SKIP_IDS = {"files", "res-list", "summary", "res-foot", "lede", "errors", "toast", "ptxt", "ed-name", "ex-summary", "ex-note",
            "drop-title", "run", "pc-help", "en-mode-help", "rs-help", "fb-email", "lang-btn", "ex-preset", "pick-label", "mrun",
            "chain", "file-count", "pp-help", "pp-grid", "pp-count"}
SKIP_CLASSES = {"crop-dims", "wordmark"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
TOKEN = re.compile(r"<!--.*?-->|<(script|style)\b[^>]*>.*?</\1\s*>|<[^>]+>|[^<]+", re.S)
ATTR = lambda name, tag: (re.search(r'\s%s="([^"]*)"' % name, tag) or [None, None])[1]


def dictionary():
    out = subprocess.run(["node", "-e", "global.window={};require('./assets/hi.js');console.log(JSON.stringify(window.SARAL_HI))"],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def translate(body, HI, missing):
    """Swap each text node, placeholder and aria-label that hi.js knows, like i18n-core.js walk() does in the browser."""
    out, stack = [], []  # stack of (tag, skipped)
    for m in TOKEN.finditer(body):
        tok = m.group(0)
        skipped = bool(stack) and stack[-1][1]
        if tok.startswith("<!--") or m.group(1):
            out.append(tok)
        elif tok.startswith("</"):
            name = tok[2:-1].strip().lower()
            while stack:
                if stack.pop()[0] == name:
                    break
            out.append(tok)
        elif tok.startswith("<"):
            name = re.match(r"<([a-zA-Z0-9-]+)", tok).group(1).lower()
            cls = set((ATTR("class", tok) or "").split())
            skip = skipped or ATTR("id", tok) in SKIP_IDS or bool(cls & SKIP_CLASSES) or " data-noi18n" in tok
            if not skip:
                for a in ("placeholder", "aria-label"):
                    v = ATTR(a, tok)
                    if v is not None and html.unescape(v) in HI:
                        tok = tok.replace(f'{a}="{v}"', f'{a}="{html.escape(HI[html.unescape(v)], quote=True)}"', 1)
            if name not in VOID and not tok.endswith("/>"):
                stack.append((name, skip))
            out.append(tok)
        else:
            k = html.unescape(tok).strip()
            if k and not skipped:
                if k in HI:
                    tok = tok.replace(tok.strip(), html.escape(HI[k], quote=False), 1)
                elif re.search(r"[A-Za-z]{3}", k):
                    missing.add(k)
            out.append(tok)
    return "".join(out)


def alternates(slug):
    return (f'<link rel="alternate" hreflang="en" href="{SITE}/{slug}/">\n'
            f'<link rel="alternate" hreflang="hi" href="{SITE}/hi/{slug}/">\n'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}/{slug}/">\n')


def make(slug, HI, missing):
    title, desc = PAGES[slug]
    e = lambda x: html.escape(x, quote=True)
    en = open(f"{slug}/index.html", encoding="utf-8").read()
    # English page: point to its Hindi twin
    en2 = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n', "", en)
    en2 = en2.replace('<link rel="canonical"', alternates(slug) + '<link rel="canonical"', 1)
    if en2 != en:
        open(f"{slug}/index.html", "w", encoding="utf-8").write(en2)
    s = en2.replace('<html lang="en">', '<html lang="hi">', 1)
    url = f"{SITE}/hi/{slug}/"
    s = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", s, count=1)
    for k in ('name="description"', 'property="og:description"'):
        s = re.sub(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{e(desc)}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(title)}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s, count=1)
    s = s.replace('<meta property="og:image"', '<meta property="og:locale" content="hi_IN">\n<meta property="og:image"', 1)

    def ld(m):
        d = json.loads(m.group(1))
        for node in d["@graph"]:
            if node["@type"] == "WebApplication":
                node.update(url=url, description=desc, inLanguage="hi")
                node["name"] = HI.get(node["name"].replace(" – SaralPDF", ""), node["name"].replace(" – SaralPDF", "")) + " – SaralPDF"
            elif node["@type"] == "FAQPage":
                for q in node["mainEntity"]:
                    q["name"] = HI.get(q["name"], q["name"])
                    q["acceptedAnswer"]["text"] = HI.get(q["acceptedAnswer"]["text"], q["acceptedAnswer"]["text"])
            elif node["@type"] == "BreadcrumbList":
                for it in node["itemListElement"]:
                    it["name"] = HI.get(it["name"], it["name"])
                node["itemListElement"][-1]["item"] = url
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, count=1, flags=re.S)

    head, body = s.split("<body>", 1)
    body = translate(body, HI, missing)
    if slug in gen_tool_guides.GUIDES:  # the long help, written in Hindi in tools/guide_text_*.py
        body = gen_tool_guides.put(body, slug, "hi")
    # links to tools and guides stay in Hindi
    body = re.sub(r'href="/(%s)/"' % "|".join(map(re.escape, PAGES)), r'href="/hi/\1/"', body)
    body = body.replace('href="/guides/"', 'href="/hi/guides/"')
    # guide links go to the Hindi guide, with its Hindi title, when there is one
    def hi_guide(m):
        path = f"hi/guides/{m.group(1)}/index.html"
        if not os.path.exists(path):
            return m.group(0)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", open(path, encoding="utf-8").read(), re.S).group(1).strip()
        return f'href="/hi/guides/{m.group(1)}/" data-noi18n>{h1}</a>'
    body = re.sub(r'href="/guides/([a-z0-9-]+)/" data-noi18n>[^<]*</a>', hi_guide, body)
    body = re.sub(r'href="/guides/([a-z0-9-]+)/"', lambda m: f'href="/hi/guides/{m.group(1)}/"' if os.path.exists(f"hi/guides/{m.group(1)}/index.html") else m.group(0), body)
    # the language button leads back to the English page
    body = re.sub(r'(<button type="button" class="hbtn outline" id="lang-btn") lang="hi">(.*?)<span>हिंदी</span>',
                  r'\1 lang="en" aria-label="Switch to English" data-href="/%s/">\2<span>English</span>' % slug, body, count=1, flags=re.S)
    assert 'data-href="/%s/"' % slug in body, slug
    s = prerender.bake(head + "<body>" + body, prerender.tools(), HI)  # first screen in Hindi, as app.js will draw it
    os.makedirs(f"hi/{slug}", exist_ok=True)
    open(f"hi/{slug}/index.html", "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    HI = dictionary()
    missing = set()
    for slug in PAGES:
        make(slug, HI, missing)
        print("hi/" + slug)
    if missing:
        print(f"\n{len(missing)} texts have no Hindi yet:")
        for k in sorted(missing):
            print("  ", k[:110])
