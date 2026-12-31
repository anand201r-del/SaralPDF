"""Screenshots of the real tools inside the guides, English and Hindi.

    node tools/guide_shots.js                 # take them (see that file)
    python3 tools/guide_figures.py --images   # shrink to assets/guides/*.webp
    python3 tools/guide_figures.py            # put them into the guides

build_guides.py and gen_hindi_guides.py call put_all() themselves, so rebuilding keeps the pictures.
"""
import glob
import html
import os
import re
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "guides")

# guide -> [(caption en, caption hi)], one per screenshot, in order
CAPTIONS = {
    "compress-photo-to-20kb-50kb": [
        ("Choose “Max file size” and enter 20 KB.", "“अधिकतम साइज़” चुनें और 20 KB लिखें।"),
        ("The result with two example files: both now fit under 20 KB.", "दो उदाहरण फ़ाइलों का नतीजा: दोनों अब 20 KB से कम हैं।")],
    "documents-for-online-forms": [
        ("Add all the pages and put them in order.", "सारे पेज जोड़ें और उन्हें क्रम में रखें।"),
        ("Two example images joined into one PDF.", "दो उदाहरण इमेज एक PDF में जुड़ गईं।")],
    "exam-form-photo-signature-upload": [
        ("Pick your exam: the pixel size and KB range fill in. Check them against your notification.", "अपनी परीक्षा चुनें: पिक्सेल साइज़ और KB सीमा अपने आप भर जाती है। इन्हें अपने notification से मिला लें।"),
        ("An example photo made at exactly 200 × 230 px, inside the KB range.", "उदाहरण फ़ोटो ठीक 200 × 230 px में, KB सीमा के अंदर।")],
    "fix-invalid-file-size-error": [
        ("Photo Checker shows which rule fails. Here the example photo has the wrong shape.", "फ़ोटो चेकर बताता है कि कौन-सा नियम पूरा नहीं हुआ। यहाँ उदाहरण फ़ोटो का आकार गलत है।")],
    "heic-to-jpg": [
        ("Choose JPG under “Convert to”.", "“किसमें बदलें” में JPG चुनें।"),
        ("Each converted file has its own download button (shown with example files).", "हर बदली हुई फ़ाइल का अपना डाउनलोड बटन है (उदाहरण फ़ाइलों के साथ)।")],
    "kb-mb-pixels-dpi-explained": [
        ("The KB gets smaller while the pixel size stays the same.", "KB घटता है, पर पिक्सेल साइज़ वही रहता है।")],
    "kruti-dev-vs-unicode": [
        ("Kruti Dev text on top, the same words in Unicode below.", "ऊपर कृतिदेव टेक्स्ट, नीचे वही शब्द यूनिकोड में।")],
    "merge-pdf-files": [
        ("Add the PDFs and arrange them in the order you want.", "PDF जोड़ें और अपने मनचाहे क्रम में लगाएँ।"),
        ("Two example certificates joined into one file.", "दो उदाहरण सर्टिफ़िकेट एक फ़ाइल में जुड़ गए।")],
    "pdf-to-jpg-for-forms": [
        ("Choose JPG and the resolution.", "JPG और रिज़ॉल्यूशन चुनें।"),
        ("A two-page example PDF gives two JPG files.", "दो पेज की उदाहरण PDF से दो JPG फ़ाइलें बनती हैं।")],
    "phone-photos-to-pdf": [
        ("Page size, margin and an optional size limit.", "पेज साइज़, मार्जिन और चाहें तो साइज़ की सीमा।"),
        ("Two example images saved as a two-page A4 PDF.", "दो उदाहरण इमेज दो पेज की A4 PDF में सेव हुईं।")],
    "photo-signature-size-cm-to-pixels": [
        ("Enter the size in cm and the DPI; the pixel size is worked out for you.", "साइज़ cm में और DPI डालें; पिक्सेल साइज़ अपने आप निकल आता है।"),
        ("With aspect ratio kept, each image fits inside the box without being stretched.", "आकार का अनुपात बनाए रखने पर इमेज बिना खिंचे बॉक्स के अंदर बैठती है।")],
    "print-passport-photos-at-home": [
        ("Photo size, paper and cut lines.", "फ़ोटो साइज़, कागज़ और काटने की लाइनें।"),
        ("30 passport photos on one A4 sheet. Print at actual size.", "एक A4 शीट पर 30 पासपोर्ट फ़ोटो। असली साइज़ में प्रिंट करें।")],
    "reduce-pdf-size": [
        ("Choose “Target size” and the limit your form gives.", "“टारगेट साइज़” चुनें और फ़ॉर्म वाली सीमा डालें।"),
        ("A two-page example scan brought under 200 KB.", "दो पेज का उदाहरण स्कैन 200 KB से कम हो गया।")],
    "signature-for-online-forms": [
        ("Ink colour and background settings.", "स्याही का रंग और बैकग्राउंड की सेटिंग।"),
        ("Before and after: grey, shadowed paper becomes white.", "पहले और बाद में: धूसर, छाया वाला कागज़ सफ़ेद हो जाता है।")],
    "white-background-photo": [
        ("Choose “White” as the new background.", "नए बैकग्राउंड में “सफ़ेद” चुनें।")],
}
ALT = {"en": "Screenshot: ", "hi": "स्क्रीनशॉट: "}
FIG = re.compile(r'\n[ \t]*<div class="shots">.*?</div><!--/shots-->', re.S)


def webp_size(path):
    """Width and height from a WebP header, without needing Pillow."""
    b = open(path, "rb").read(30)
    kind = b[12:16]
    if kind == b"VP8 ":
        w, h = struct.unpack("<HH", b[26:30])
        return w & 0x3FFF, h & 0x3FFF
    if kind == b"VP8L":
        n = struct.unpack("<I", b[21:25])[0]
        return (n & 0x3FFF) + 1, ((n >> 14) & 0x3FFF) + 1
    return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1


def block(slug, lang):
    figs = []
    for i, caps in enumerate(CAPTIONS[slug], 1):
        name = f"{slug}-{i}-{lang}.webp"
        w, h = webp_size(os.path.join(IMG, name))
        cap = html.escape(caps[0 if lang == "en" else 1], quote=False)
        figs.append(f'<figure><img src="/assets/guides/{name}" width="{w // 2}" height="{h // 2}" loading="lazy" '
                    f'alt="{html.escape(ALT[lang] + caps[0 if lang == "en" else 1], quote=True)}"><figcaption>{cap}</figcaption></figure>')
    return '\n      <div class="shots">' + "".join(figs) + "</div><!--/shots-->"


def put(page, slug, lang):
    """After the numbered steps; in a guide without steps, before its questions."""
    page = FIG.sub("", page)
    m = re.search(r'<ol class="steps">.*?</ol>', page, re.S)
    if m:
        return page[:m.end()] + block(slug, lang) + page[m.end():]
    i = page.index('<section class="faq">')
    return page[:i].rstrip() + block(slug, lang) + "\n\n      " + page[i:]


def put_all():
    for slug in CAPTIONS:
        for lang, path in (("en", f"guides/{slug}/index.html"), ("hi", f"hi/guides/{slug}/index.html")):
            p = os.path.join(ROOT, path)
            if not os.path.exists(p):
                continue
            s = open(p, encoding="utf-8").read()
            s2 = put(s, slug, lang)
            if s2 != s:
                open(p, "w", encoding="utf-8").write(s2)


def images():
    from PIL import Image
    os.makedirs(IMG, exist_ok=True)
    for f in glob.glob(os.path.join(ROOT, ".shots", "*.png")):
        im = Image.open(f).convert("RGB")
        if im.width > 720:
            im = im.resize((720, round(im.height * 720 / im.width)), Image.LANCZOS)
        im.save(os.path.join(IMG, os.path.basename(f)[:-4] + ".webp"), "WEBP", quality=80, method=6)


if __name__ == "__main__":
    images() if "--images" in sys.argv else put_all()
