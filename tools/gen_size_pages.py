"""Generate target-size landing pages (e.g. /compress-pdf-to-300kb/) from the main tool pages.

Run from the repo root after changing compress-pdf/ or compress-image/:
    python3 tools/gen_size_pages.py
Each page is the normal tool with the target size preset (window.SARAL_PAGE.kb).
"""
import json, re, html

import gen_tool_guides

SITE = "https://saralpdf.in"
PDF_SIZES = [50, 100, 200, 300, 500, 1024, 2048]
IMG_SIZES = [10, 20, 50, 100, 200]


def label(kb):
    return f"{kb // 1024} MB" if kb >= 1024 else f"{kb} KB"


def compact(kb):
    return label(kb).replace(" ", "")


def slug(kb):
    return f"{kb // 1024}mb" if kb >= 1024 else f"{kb}kb"


def links(prefix, sizes, current=None):
    out = []
    for kb in sizes:
        cls = "chip on" if kb == current else "chip"
        out.append(f'<a class="{cls}" href="/{prefix}-to-{slug(kb)}/" data-noi18n>{label(kb)}</a>')
    return '<div class="size-links"><span class="help">Popular sizes:</span>' + "".join(out) + "</div>"


TOOLS = {
    "pdfcompress": {
        "base": "compress-pdf", "name": "Compress PDF", "sizes": PDF_SIZES,
        "title": "Compress PDF to {s} – Reduce PDF Under {c} Free | SaralPDF",
        "desc": "Compress PDF to {s} online. Reduce PDF size under {c} for forms and email, with the best quality that fits. Free, no upload, works on mobile.",
        "h1": "Compress PDF to {s}",
        "steps": ["Add your PDF.", "The size is already set to {s}. Change it if your form asks for a different limit.",
                  "For scanned text, tick black and white for even smaller files.", "Tap Compress PDFs, check the new size, and save."],
        "faq": [("How do I reduce a PDF to {s}?", "Add the PDF and tap Compress PDFs. SaralPDF tries different resolutions and qualities and keeps the sharpest version that is still under {s}."),
                ("Will my text still be selectable?", "No. Compressed pages are saved as images. This is ideal for scans and form uploads."),
                ("Is my PDF uploaded?", "No. Everything runs in your browser, so the file never leaves your device.")],
        "guide": ('/guides/reduce-pdf-size/', 'How to reduce PDF size for upload'),
    },
    "compress": {
        "base": "compress-image", "name": "Compress Image", "sizes": IMG_SIZES,
        "title": "Compress Image to {s} – JPG Photo Under {c} Free | SaralPDF",
        "desc": "Compress a photo or signature to {s} online. Make a JPG under {c} for exam and job forms with the best quality that fits. Free, no upload.",
        "h1": "Compress image to {s}",
        "steps": ["Add your photos.", "The size is already set to {s}. Change it if your form asks for a different limit.",
                  "Pick JPG as the format for forms.", "Tap Compress images and save."],
        "faq": [("How do I compress a photo to {s}?", "Add the photo and tap Compress images. SaralPDF finds the best quality that fits under {s}, and makes the image smaller only if it has to."),
                ("My form also has a minimum size. What do I do?", "Tick “Make smaller files bigger to reach this size”, or use Exam Photo & Signature to set a KB range and exact pixels."),
                ("Is my photo uploaded?", "No. Everything runs in your browser, so the photo never leaves your device.")],
        "guide": ('/guides/compress-photo-to-20kb-50kb/', 'How to compress a photo to 20 KB or 50 KB for online forms'),
    },
}


def make(tool, kb):
    cfg = TOOLS[tool]
    s = label(kb)
    path = f"{cfg['base']}-to-{slug(kb)}"
    url = f"{SITE}/{path}/"
    src = open(f"{cfg['base']}/index.html", encoding="utf-8").read()
    src = gen_tool_guides.strip(src)  # the base tool's long help is not this page's
    src = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n', "", src)  # the base page's Hindi twin is not this page's
    f = lambda x: x.replace("{s}", s).replace("{c}", compact(kb))
    title, desc = f(cfg["title"]), f(cfg["desc"])
    e = lambda x: html.escape(x, quote=True)

    src = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", src, count=1)
    src = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(desc)}">', src, count=1)
    src = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(title)}">', src, count=1)
    src = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(desc)}">', src, count=1)
    src = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', src, count=1)
    src = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', src, count=1)

    about, extra = ABOUT[(tool, kb)]
    faq = [extra] + [(f(q), f(a)) for q, a in cfg["faq"]]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": f"{f(cfg['h1'])} – SaralPDF", "url": url, "applicationCategory": "UtilitiesApplication",
         "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "description": desc},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": cfg["name"], "item": f"{SITE}/{cfg['base']}/"},
            {"@type": "ListItem", "position": 3, "name": s, "item": url}]}]}
    src = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld) + "</script>", src, count=1)

    src = re.sub(r'<nav class="crumbs" aria-label="Breadcrumb">.*?</nav>',
                 f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/{cfg["base"]}/">{cfg["name"]}</a><span>/</span><span data-noi18n>{s}</span></nav>', src, count=1)
    src = re.sub(r"<h1>.*?</h1>", f"<h1>{e(f(cfg['h1']))}</h1>", src, count=1)
    src = src.replace(f'window.SARAL_PAGE={{tool:"{tool}"}};', f'window.SARAL_PAGE={{tool:"{tool}",kb:{kb}}};')

    steps = "".join(f"<li>{e(f(x))}</li>" for x in cfg["steps"])
    qa = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq)
    info = (f'<section class="tool-info" data-tool-content="{tool}">\n'
            f'    <div><p class="size-about">{e(about)}</p><h2>How to use it</h2><ol>{steps}</ol>{links(cfg["base"], cfg["sizes"], kb)}'
            f'<p class="guide-link">Step-by-step guide: <a href="{cfg["guide"][0]}" data-noi18n>{cfg["guide"][1]}</a></p></div>\n'
            f'    <div><h2>Questions</h2>{qa}</div>\n  </section>')
    src = re.sub(r'<section class="tool-info" data-tool-content="%s">.*?</section>' % tool, lambda m: info, src, count=1, flags=re.S)

    import os
    os.makedirs(path, exist_ok=True)
    open(f"{path}/index.html", "w", encoding="utf-8").write(src)
    return path


# A short intro and one extra question per size, so each page says something of its own.
ABOUT = {
    ("pdfcompress", 50): ("A 50 KB PDF is very small. It suits one or two pages, like a single certificate or ID card scan. Tick black and white: grey pages shrink much more than colour ones. If a long PDF can't reach 50 KB, keep only the pages the form needs.",
                          ("Can a 10-page PDF fit in 50 KB?", "Usually not with readable text. 50 KB is about right for 1–2 pages. Remove extra pages with Delete PDF Pages or Split PDF first.")),
    ("pdfcompress", 100): ("Many online forms ask for mark sheets and certificates under 100 KB. SaralPDF shrinks each page and keeps the text readable. For 1–3 page scans, tick black and white to get well under 100 KB.",
                           ("My PDF is still above 100 KB. What now?", "Tick black and white, or remove pages the form doesn't need with Delete PDF Pages. Every page adds size, so fewer pages fit better.")),
    ("pdfcompress", 200): ("200 KB is a common limit for scanned certificates and ID proofs on government portals. It is enough for 2–4 clear pages.",
                           ("How many pages fit in 200 KB?", "About 2–4 scanned pages stay clear in colour, and more in black and white. Text pages compress better than photos.")),
    ("pdfcompress", 300): ("Need to convert a PDF to 300 KB? This page is already set to 300 KB, a usual limit for exam forms, job applications and university uploads. It suits about 3–6 scanned pages.",
                           ("How do I make a PDF 300 KB without losing quality?", "SaralPDF starts at high quality and lowers it step by step only until the file fits under 300 KB, so you get the sharpest result possible at that size.")),
    ("pdfcompress", 500): ("500 KB gives room for longer documents: 5–10 scanned pages, experience letters, or PDFs with photos. Text stays sharp at this size for most documents.",
                           ("Should I pick 500 KB or a smaller size?", "Use the largest size your form allows. A bigger limit keeps text sharper. Go smaller only if the form rejects the file.")),
    ("pdfcompress", 1024): ("1 MB suits long scanned documents, project reports and application bundles for portals and email.",
                            ("Is 1 MB the same as 1024 KB?", "SaralPDF counts 1 MB as 1024 KB. If a form says 1 MB and still rejects the file, set the size to 1000 KB instead.")),
    ("pdfcompress", 2048): ("2 MB is a common limit for email attachments and for uploading long reports, theses and scanned books. Most PDFs fit in 2 MB with very little visible change.",
                            ("Why is my PDF so big?", "Scanned pages and phone photos are stored as large images. SaralPDF saves each page again at a sensible resolution, which is why a 10 MB scan can drop under 2 MB.")),
    ("compress", 10): ("10 KB is a very small limit, usually for signatures. A signature on white paper fits easily. A colour photo has to be small in pixels to fit.",
                       ("Is 10 KB enough for a photo?", "Only at a small pixel size. For a signature, use Clean Signature first: a pure white background makes the file much smaller.")),
    ("compress", 20): ("Many exam forms ask for the signature under 20 KB, and some for the photo too. Crop tightly first, so the space goes to your face or signature and not the background.",
                       ("How do I reduce a signature to 20 KB?", "Use Clean Signature to make the paper pure white, then compress to 20 KB. A clean background takes far less space.")),
    ("compress", 50): ("50 KB is the most common photo limit on exam and job forms. A passport-style photo fits under 50 KB with clear face detail, so the pixel size rarely needs to change.",
                       ("How do I make a JPG under 50 KB on my phone?", "Open this page in your phone browser, add the photo from your gallery or camera, and tap Compress images. The size is already set to 50 KB. Save the new photo and upload it.")),
    ("compress", 100): ("100 KB suits forms with a looser limit, profile pictures, and documents photographed with a phone. Colour stays good at this size.",
                        ("Can I reduce a 5 MB phone photo to 100 KB?", "Yes. SaralPDF lowers the quality first and makes the image smaller in pixels only if it has to.")),
    ("compress", 200): ("200 KB keeps photos sharp for email, WhatsApp, and forms that allow larger files, such as documents saved as JPG.",
                        ("Is a 200 KB photo good enough to print?", "For passport-size prints, usually yes. For bigger prints, keep the original file.")),
}

# Hindi for the landing-page text, written into a marked block of assets/hi.js
HI = {
    "Compress PDF to {s}": "PDF को {s} में छोटा करें",
    "Compress image to {s}": "इमेज को {s} में छोटा करें",
    "The size is already set to {s}. Change it if your form asks for a different limit.": "साइज़ पहले से {s} पर सेट है। अगर फ़ॉर्म में अलग सीमा है तो इसे बदलें।",
    "How do I reduce a PDF to {s}?": "PDF को {s} का कैसे करें?",
    "Add the PDF and tap Compress PDFs. SaralPDF tries different resolutions and qualities and keeps the sharpest version that is still under {s}.": "PDF जोड़ें और “PDF छोटा करें” दबाएँ। SaralPDF अलग-अलग रिज़ॉल्यूशन और क्वालिटी आज़माकर वह सबसे साफ़ रूप रखता है जो {s} से कम हो।",
    "How do I compress a photo to {s}?": "फ़ोटो को {s} का कैसे करें?",
    "Add the photo and tap Compress images. SaralPDF finds the best quality that fits under {s}, and makes the image smaller only if it has to.": "फ़ोटो जोड़ें और “इमेज छोटी करें” दबाएँ। SaralPDF {s} के अंदर सबसे अच्छी क्वालिटी ढूँढता है, और ज़रूरत होने पर ही इमेज का आकार घटाता है।",
}
HI_FIXED = {
    "Is my PDF uploaded?": "क्या मेरी PDF अपलोड होती है?",
    "No. Everything runs in your browser, so the file never leaves your device.": "नहीं। सब कुछ आपके ब्राउज़र में चलता है, इसलिए फ़ाइल आपके डिवाइस से बाहर नहीं जाती।",
    "Is my photo uploaded?": "क्या मेरी फ़ोटो अपलोड होती है?",
    "No. Everything runs in your browser, so the photo never leaves your device.": "नहीं। सब कुछ आपके ब्राउज़र में चलता है, इसलिए फ़ोटो आपके डिवाइस से बाहर नहीं जाती।",
    "My form also has a minimum size. What do I do?": "मेरे फ़ॉर्म में न्यूनतम साइज़ भी है। क्या करूँ?",
    "Tick “Make smaller files bigger to reach this size”, or use Exam Photo & Signature to set a KB range and exact pixels.": "“छोटी फ़ाइलों का साइज़ बढ़ाकर इस साइज़ के पास लाएँ” पर टिक करें, या KB सीमा और सही पिक्सेल के लिए “परीक्षा फ़ोटो और हस्ताक्षर” टूल इस्तेमाल करें।",
    "Enter the size you need, like 300 KB or 1 MB, or tap one of the sizes. You can also choose a compression level instead.": "ज़रूरी साइज़ डालें, जैसे 300 KB या 1 MB, या किसी साइज़ पर टैप करें। चाहें तो कम्प्रेशन लेवल भी चुन सकते हैं।",
}

# Hindi for ABOUT, in the same order: (intro, question, answer)
HI_ABOUT = {
    ("pdfcompress", 50): ("50 KB की PDF बहुत छोटी होती है। यह एक या दो पेज के लिए ठीक है, जैसे एक सर्टिफ़िकेट या ID कार्ड का स्कैन। ब्लैक एंड व्हाइट चुनें: ग्रे पेज रंगीन पेज से कहीं ज़्यादा छोटे होते हैं। अगर लंबी PDF 50 KB तक नहीं पहुँचती, तो सिर्फ़ वही पेज रखें जो फ़ॉर्म में चाहिए।",
                          "क्या 10 पेज की PDF 50 KB में आ सकती है?", "पढ़ने लायक टेक्स्ट के साथ आमतौर पर नहीं। 50 KB लगभग 1–2 पेज के लिए सही है। पहले “PDF पेज हटाएँ” या “PDF के पेज अलग करें” से फ़ालतू पेज हटा दें।"),
    ("pdfcompress", 100): ("कई ऑनलाइन फ़ॉर्म मार्कशीट और सर्टिफ़िकेट 100 KB से कम माँगते हैं। SaralPDF हर पेज छोटा करता है और टेक्स्ट पढ़ने लायक रखता है। 1–3 पेज के स्कैन के लिए ब्लैक एंड व्हाइट चुनें, फ़ाइल 100 KB से काफ़ी कम हो जाएगी।",
                           "मेरी PDF अब भी 100 KB से बड़ी है। क्या करूँ?", "ब्लैक एंड व्हाइट चुनें, या “PDF पेज हटाएँ” से वे पेज हटाएँ जिनकी फ़ॉर्म में ज़रूरत नहीं है। हर पेज साइज़ बढ़ाता है, इसलिए कम पेज आसानी से फ़िट होते हैं।"),
    ("pdfcompress", 200): ("सरकारी पोर्टल पर स्कैन किए सर्टिफ़िकेट और ID प्रूफ़ के लिए 200 KB आम सीमा है। इसमें 2–4 साफ़ पेज आ जाते हैं।",
                           "200 KB में कितने पेज आते हैं?", "रंगीन में लगभग 2–4 स्कैन पेज साफ़ रहते हैं, और ब्लैक एंड व्हाइट में इससे ज़्यादा। टेक्स्ट वाले पेज फ़ोटो से बेहतर छोटे होते हैं।"),
    ("pdfcompress", 300): ("PDF को 300 KB का बनाना है? यह पेज पहले से 300 KB पर सेट है, जो परीक्षा फ़ॉर्म, नौकरी के आवेदन और यूनिवर्सिटी अपलोड की आम सीमा है। इसमें लगभग 3–6 स्कैन पेज आ जाते हैं।",
                           "क्वालिटी खोए बिना PDF को 300 KB का कैसे करें?", "SaralPDF ऊँची क्वालिटी से शुरू करता है और उसे धीरे-धीरे तभी तक घटाता है जब तक फ़ाइल 300 KB से कम न हो जाए, ताकि उस साइज़ में सबसे साफ़ नतीजा मिले।"),
    ("pdfcompress", 500): ("500 KB में लंबे दस्तावेज़ आ जाते हैं: 5–10 स्कैन पेज, अनुभव पत्र, या फ़ोटो वाली PDF। ज़्यादातर दस्तावेज़ों में इस साइज़ पर टेक्स्ट साफ़ रहता है।",
                           "500 KB चुनूँ या इससे छोटा साइज़?", "फ़ॉर्म जितना बड़ा साइज़ अनुमति दे, वही चुनें। बड़ी सीमा में टेक्स्ट ज़्यादा साफ़ रहता है। छोटा साइज़ तभी चुनें जब फ़ॉर्म फ़ाइल न ले।"),
    ("pdfcompress", 1024): ("लंबे स्कैन दस्तावेज़, प्रोजेक्ट रिपोर्ट और पोर्टल या ईमेल के लिए आवेदन के सेट के लिए 1 MB ठीक है।",
                            "क्या 1 MB और 1024 KB एक ही हैं?", "SaralPDF 1 MB को 1024 KB गिनता है। अगर फ़ॉर्म में 1 MB लिखा है और फिर भी फ़ाइल नहीं ले रहा, तो साइज़ 1000 KB रखें।"),
    ("pdfcompress", 2048): ("ईमेल अटैचमेंट और लंबी रिपोर्ट, थीसिस या स्कैन की गई किताब अपलोड करने के लिए 2 MB आम सीमा है। ज़्यादातर PDF 2 MB में बिना ज़्यादा फ़र्क़ दिखे आ जाती हैं।",
                            "मेरी PDF इतनी बड़ी क्यों है?", "स्कैन पेज और फ़ोन की फ़ोटो बड़ी इमेज के रूप में सेव होती हैं। SaralPDF हर पेज को सही रिज़ॉल्यूशन पर दोबारा सेव करता है, इसलिए 10 MB का स्कैन 2 MB से कम हो सकता है।"),
    ("compress", 10): ("10 KB बहुत छोटी सीमा है, आमतौर पर हस्ताक्षर के लिए। सफ़ेद कागज़ पर हस्ताक्षर आसानी से आ जाता है। रंगीन फ़ोटो के लिए पिक्सेल साइज़ छोटा करना पड़ता है।",
                       "क्या 10 KB फ़ोटो के लिए काफ़ी है?", "सिर्फ़ छोटे पिक्सेल साइज़ पर। हस्ताक्षर के लिए पहले “हस्ताक्षर साफ़ करें” इस्तेमाल करें: पूरी तरह सफ़ेद बैकग्राउंड से फ़ाइल बहुत छोटी हो जाती है।"),
    ("compress", 20): ("कई परीक्षा फ़ॉर्म हस्ताक्षर 20 KB से कम माँगते हैं, और कुछ फ़ोटो भी। पहले अच्छे से क्रॉप करें, ताकि जगह आपके चेहरे या हस्ताक्षर को मिले, बैकग्राउंड को नहीं।",
                       "हस्ताक्षर को 20 KB का कैसे करें?", "“हस्ताक्षर साफ़ करें” से कागज़ पूरी तरह सफ़ेद करें, फिर 20 KB पर छोटा करें। साफ़ बैकग्राउंड बहुत कम जगह लेता है।"),
    ("compress", 50): ("परीक्षा और नौकरी के फ़ॉर्म में फ़ोटो की सबसे आम सीमा 50 KB है। पासपोर्ट जैसी फ़ोटो चेहरे की साफ़ डिटेल के साथ 50 KB में आ जाती है, इसलिए पिक्सेल साइज़ शायद ही बदलना पड़ता है।",
                       "फ़ोन पर JPG को 50 KB से कम कैसे करें?", "यह पेज फ़ोन के ब्राउज़र में खोलें, गैलरी या कैमरा से फ़ोटो जोड़ें, और “इमेज छोटी करें” दबाएँ। साइज़ पहले से 50 KB पर सेट है। नई फ़ोटो सेव करें और अपलोड करें।"),
    ("compress", 100): ("ढीली सीमा वाले फ़ॉर्म, प्रोफ़ाइल फ़ोटो, और फ़ोन से खींचे गए दस्तावेज़ों के लिए 100 KB ठीक है। इस साइज़ पर रंग अच्छे रहते हैं।",
                        "क्या 5 MB की फ़ोन फ़ोटो 100 KB की हो सकती है?", "हाँ। SaralPDF पहले क्वालिटी घटाता है, और ज़रूरत होने पर ही पिक्सेल साइज़ छोटा करता है।"),
    ("compress", 200): ("ईमेल, WhatsApp, और बड़ी फ़ाइल लेने वाले फ़ॉर्म के लिए 200 KB फ़ोटो को साफ़ रखता है, जैसे JPG में सेव किए दस्तावेज़।",
                        "क्या 200 KB की फ़ोटो प्रिंट के लिए ठीक है?", "पासपोर्ट साइज़ प्रिंट के लिए आमतौर पर हाँ। बड़े प्रिंट के लिए असली फ़ाइल रखें।"),
}


def write_hi():
    entries = dict(HI_FIXED)
    for key, (about, (q, a)) in ABOUT.items():
        hab, hq, ha = HI_ABOUT[key]
        entries.update({about: hab, q: hq, a: ha})
    for cfg in TOOLS.values():
        texts = [cfg["h1"]] + cfg["steps"] + [x for qa in cfg["faq"] for x in qa]
        for kb in cfg["sizes"]:
            for en in texts:
                if en in HI:
                    entries[en.replace("{s}", label(kb))] = HI[en].replace("{s}", label(kb))
    start, end = "/* size pages: generated by tools/gen_size_pages.py */\n", "/* end size pages */\n"
    block = start + "".join(json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False) + ",\n" for k, v in entries.items()) + end
    p = "assets/hi.js"
    src = open(p, encoding="utf-8").read()
    if start in src:
        src = src[:src.index(start)] + block + src[src.index(end) + len(end):]
    else:
        i = src.rindex("};")
        src = src[:i] + block + src[i:]
    open(p, "w", encoding="utf-8").write(src)


if __name__ == "__main__":
    for tool, cfg in TOOLS.items():
        for kb in cfg["sizes"]:
            print(make(tool, kb))
    write_hi()
