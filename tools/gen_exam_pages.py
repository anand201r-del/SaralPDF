"""Exam pages (e.g. /ibps-photo-signature-size/): the exam's photo and signature rules, with the
Exam Photo & Signature tool already set to that exam's preset.

Run from the repo root after changing exam-photo-signature/ or the PRESETS in assets/app.js:
    python3 tools/gen_exam_pages.py
The sizes come from PRESETS in assets/app.js, so the page and the tool can never disagree.
"""
import html
import json
import os
import re
import subprocess

import gen_tool_guides

SITE = "https://saralpdf.in"
CHECKED = "October 2026"
# pixel sizes the form itself does not give (it states cm or KB only): SaralPDF's own choice, marked with *
OUR_PIXELS = {"neet_sign", "upsc_photo", "upsc_sign"}
EXAMS = [
    dict(path="ibps-photo-signature-size", exam="IBPS", presets=["ibps_photo", "ibps_sign"],
         title="IBPS Photo and Signature Size (200 × 230 px, 20–50 KB) – Free Resizer | SaralPDF",
         desc="IBPS photo 200 × 230 px, 20–50 KB and signature 140 × 60 px, 10–20 KB. Make both the exact size for your bank exam form, free and private."),
    dict(path="ssc-signature-size", exam="SSC", presets=["ssc_sign"],
         title="SSC Signature Size (4 × 2 cm, 10–20 KB) – Free Resizer | SaralPDF",
         desc="SSC signature 4 × 2 cm (315 × 157 px), 10–20 KB. Make your signature the exact size for SSC CGL, CHSL, MTS or GD forms, free and private."),
    dict(path="neet-photo-signature-size", exam="NEET", presets=["neet_photo", "neet_sign"],
         title="NEET Photo and Signature Size (10–200 KB, 4–30 KB) – Free Resizer | SaralPDF",
         desc="NEET passport photo 3.5 × 4.5 cm, 10–200 KB and signature 4–30 KB. Make both ready for the NTA form in one step, free and private."),
    dict(path="upsc-photo-signature-size", exam="UPSC", presets=["upsc_photo", "upsc_sign"],
         title="UPSC Photo and Signature Size (20–200 KB, 20–100 KB) – Free Resizer | SaralPDF",
         desc="UPSC photo 20–200 KB and signature 20–100 KB on a white background. Make both ready for your UPSC form in one step, free and private."),
]
# Hindi for the page text (the preset names and notes are already in assets/hi.js)
HI = {
    "{exam} photo and signature size": "{exam} फ़ोटो और हस्ताक्षर का साइज़",
    "{exam} signature size": "{exam} हस्ताक्षर का साइज़",
    "Sizes for the {exam} form": "{exam} फ़ॉर्म के साइज़",
    "File": "फ़ाइल", "Size in KB": "KB में साइज़", "Size in pixels": "पिक्सेल में साइज़", "Notes": "नोट",
    "Checked in {checked}. * marks a pixel size SaralPDF uses where the form gives only cm or KB. Always follow your latest official notification.":
        "{checked} में जाँचा गया। * वाला पिक्सेल साइज़ SaralPDF का है, जहाँ फ़ॉर्म सिर्फ़ cm या KB बताता है। हमेशा अपनी ताज़ा आधिकारिक अधिसूचना का पालन करें।",
    "How to make it": "कैसे बनाएँ",
    "The {exam} preset is already selected above. Pick photo or signature in Exam and file type.": "ऊपर {exam} प्रीसेट पहले से चुना है। “परीक्षा और फ़ाइल का प्रकार” में फ़ोटो या हस्ताक्षर चुनें।",
    "Add your photo, or a picture of your signature on white paper.": "अपनी फ़ोटो जोड़ें, या सफ़ेद कागज़ पर किए हस्ताक्षर की फ़ोटो।",
    "Move the box over your face or signature.": "बॉक्स को अपने चेहरे या हस्ताक्षर पर रखें।",
    "Tap Make exam file. You get the exact pixels and a file inside the KB range.": "“परीक्षा फ़ाइल बनाएँ” दबाएँ। आपको सही पिक्सेल और KB सीमा के अंदर फ़ाइल मिलेगी।",
    "Questions": "सवाल-जवाब",
    "Why does the form reject my file?": "फ़ॉर्म मेरी फ़ाइल क्यों अस्वीकार करता है?",
    "Usually the KB size is outside the range, or the photo is not a JPG. This tool fixes both. If it still fails, check the latest notification: sizes can change from year to year.":
        "आमतौर पर KB साइज़ सीमा से बाहर होता है, या फ़ोटो JPG नहीं होती। यह टूल दोनों ठीक करता है। फिर भी न चले तो ताज़ा अधिसूचना देखें: साइज़ हर साल बदल सकते हैं।",
    "Is my photo uploaded?": "क्या मेरी फ़ोटो अपलोड होती है?",
    "No. Everything runs in your browser, so the photo never leaves your device.": "नहीं। सब कुछ आपके ब्राउज़र में चलता है, इसलिए फ़ोटो आपके डिवाइस से बाहर नहीं जाती।",
    "Other exams": "दूसरी परीक्षाएँ",
}


def presets():
    js = open("assets/app.js", encoding="utf-8").read()
    src = re.search(r"const PRESETS=(\[[\s\S]*?\]);", js).group(1)
    out = subprocess.run(["node", "-e", f"console.log(JSON.stringify({src}))"], capture_output=True, text=True, check=True).stdout
    return {p["id"]: p for p in json.loads(out)}


def make(E, P):
    e = lambda x: html.escape(x, quote=True)
    ex = E["exam"]
    h1 = (f"{ex} signature size" if len(E["presets"]) == 1 else f"{ex} photo and signature size")
    path, url = E["path"], f"{SITE}/{E['path']}/"
    s = open("exam-photo-signature/index.html", encoding="utf-8").read()
    s = gen_tool_guides.strip(s)  # the exam tool's long help is not this page's
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n', "", s)  # the base page's Hindi twin is not this page's
    s = re.sub(r"<title>.*?</title>", f"<title>{e(E['title'])}</title>", s, count=1)
    for k in ('name="description"', 'property="og:description"'):
        s = re.sub(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{e(E["desc"])}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(E["title"])}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s, count=1)
    rows = []
    for pid in E["presets"]:
        p = P[pid]
        kb = f"{p['min']}–{p['max']} KB" if p["min"] else f"up to {p['max']} KB"
        px = f"{p['w']} × {p['h']}" + (" *" if pid in OUR_PIXELS else "")
        rows.append((p["name"], kb, px, p["note"]))
    table = "".join(f"<tr><td>{e(a)}</td><td class=\"num\">{e(b)}</td><td class=\"num\">{e(c)}</td><td>{e(d)}</td></tr>" for a, b, c, d in rows)
    steps = [f"The {ex} preset is already selected above. Pick photo or signature in Exam and file type.",
             "Add your photo, or a picture of your signature on white paper.",
             "Move the box over your face or signature.",
             "Tap Make exam file. You get the exact pixels and a file inside the KB range."]
    others = "".join(f'<a class="chip" href="/{o["path"]}/" data-noi18n>{o["exam"]}</a>' for o in EXAMS if o is not E)
    faq = [("Why does the form reject my file?", "Usually the KB size is outside the range, or the photo is not a JPG. This tool fixes both. If it still fails, check the latest notification: sizes can change from year to year."),
           ("Is my photo uploaded?", "No. Everything runs in your browser, so the photo never leaves your device.")]
    info = (f'<section class="tool-info exam-info" data-tool-content="exam">\n'
            f'    <div><h2>{e(f"Sizes for the {ex} form")}</h2><div class="table-scroll"><table class="exam-table"><thead><tr><th>File</th><th>Size in KB</th><th>Size in pixels</th><th>Notes</th></tr></thead><tbody>{table}</tbody></table></div>'
            f'<p class="help">{e(f"Checked in {CHECKED}. * marks a pixel size SaralPDF uses where the form gives only cm or KB. Always follow your latest official notification.")}</p>'
            f'<h2>How to make it</h2><ol>{"".join(f"<li>{e(x)}</li>" for x in steps)}</ol>'
            f'<div class="size-links"><span class="help">Other exams</span>{others}</div></div>\n'
            f'    <div><h2>Questions</h2>{"".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq)}</div>\n  </section>')
    s = re.sub(r'<section class="tool-info" data-tool-content="exam">.*?</section>', lambda m: info, s, count=1, flags=re.S)
    s = re.sub(r'<nav class="crumbs" aria-label="Breadcrumb">.*?</nav>',
               f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/exam-photo-signature/">Exam Photo &amp; Signature</a><span>/</span><span data-noi18n>{ex}</span></nav>', s, count=1)
    s = re.sub(r"<h1>.*?</h1>", f"<h1>{e(h1)}</h1>", s, count=1)
    s = s.replace('window.SARAL_PAGE={tool:"exam"};', f'window.SARAL_PAGE={{tool:"exam",preset:"{E["presets"][0]}"}};')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": f"{h1} – SaralPDF", "url": url, "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "description": E["desc"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Exam Photo & Signature", "item": f"{SITE}/exam-photo-signature/"},
            {"@type": "ListItem", "position": 3, "name": ex, "item": url}]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld) + "</script>", s, count=1)
    assert f'preset:"{E["presets"][0]}"' in s and "exam-table" in s
    os.makedirs(path, exist_ok=True)
    open(f"{path}/index.html", "w", encoding="utf-8").write(s)
    return path, h1, steps


def write_hi(pages):
    entries = {}
    for E, h1, steps in pages:
        ex = E["exam"]
        for en, hi in HI.items():
            k, v = en.replace("{exam}", ex).replace("{checked}", CHECKED), hi.replace("{exam}", ex).replace("{checked}", "अक्टूबर 2026")
            entries[k] = v
    start, end = "/* exam pages: generated by tools/gen_exam_pages.py */\n", "/* end exam pages */\n"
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
    P = presets()
    made = []
    for E in EXAMS:
        path, h1, steps = make(E, P)
        made.append((E, h1, steps))
        print(path)
    write_hi(made)
