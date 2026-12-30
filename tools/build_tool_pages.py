"""Build the stand-alone tool pages that have their own script (not assets/app.js): Age Calculator,
Sign PDF and Image to Text. Each page reuses the header and footer of /krutidev-to-unicode/.

    python3 tools/build_tool_pages.py
then tools/gen_tool_guides.py (long help), tools/gen_hindi_tools.py (Hindi pages) and tools/prerender.py.
"""
import html
import json
import re

SITE = "https://saralpdf.in"
TEMPLATE = "krutidev-to-unicode/index.html"
LOCK = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="7" width="10" height="7" rx="1.5"/><path d="M5.5 7V5a2.5 2.5 0 0 1 5 0v2"/></svg>'
TICK = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 8.5l3 3 7-7"/></svg>'
UP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/></svg>'

PAGES = {}

PAGES["age-calculator"] = dict(
    tool="age", name="Age Calculator", script="age-page.js",
    title="Age Calculator for Exam Forms – Age on Cut-off Date, Free | SaralPDF",
    desc="Find your exact age in years, months and days on any date, like an exam's cut-off date. Check a minimum and maximum age limit with relaxation. Free and private.",
    h1="Age Calculator: your age on the cut-off date",
    lede="Enter your date of birth and the date the form counts age on. You get your exact age in years, months and days, and can check it against the age limit.",
    trust=["Nothing is sent anywhere", "Free, no sign-up", "Works on mobile"],
    panel='''<section class="panel ag" aria-labelledby="ag-h">
    <div class="panel-h"><h2 id="ag-h">Your dates</h2></div>
    <div class="panel-b">
      <div class="two">
        <div class="field"><label for="ag-dob">Date of birth</label><input type="date" id="ag-dob" min="1940-01-01"></div>
        <div class="field"><label for="ag-on">Age on</label><input type="date" id="ag-on"></div>
      </div>
      <div class="chips ag-chips" role="group" aria-label="Common cut-off dates"><button type="button" class="chip" data-on="today">Today</button><button type="button" class="chip" data-on="01-01">1 January</button><button type="button" class="chip" data-on="08-01">1 August</button></div>
      <p class="help">Most forms count age on a fixed cut-off date given in the notification, not on the day you apply. Enter that date in “Age on”.</p>
      <div class="ag-out" id="ag-out" aria-live="polite" hidden>
        <p class="ag-big" id="ag-age"></p>
        <dl class="ag-facts"><div><dt>In months</dt><dd id="ag-months"></dd></div><div><dt>In days</dt><dd id="ag-days"></dd></div><div><dt>Next birthday</dt><dd id="ag-next"></dd></div></dl>
      </div>
      <p class="ag-err" id="ag-err" role="alert" hidden></p>
      <details class="ag-limit" id="ag-limit">
        <summary>Check an age limit</summary>
        <div class="ag-limit-b">
          <div class="three">
            <div class="field"><label for="ag-min">Minimum age</label><input type="number" id="ag-min" inputmode="numeric" min="0" max="99" placeholder="e.g. 18"></div>
            <div class="field"><label for="ag-max">Maximum age</label><input type="number" id="ag-max" inputmode="numeric" min="0" max="99" placeholder="e.g. 32"></div>
            <div class="field"><label for="ag-rel">Extra years (relaxation)</label><input type="number" id="ag-rel" inputmode="numeric" min="0" max="20" placeholder="0"></div>
          </div>
          <p class="ag-verdict" id="ag-verdict" aria-live="polite" hidden></p>
          <p class="help">Relaxation for reserved categories, ex-servicemen and others is listed in the notification. Some notifications count the upper limit differently, for example “must not have attained 32 years”. If you are close to a limit, compare with the exact “born between” dates in the notification.</p>
        </div>
      </details>
    </div>
  </section>''',
    steps=["Enter your date of birth.", "Enter the date the form counts age on, or tap Today, 1 January or 1 August.",
           "Your exact age appears straight away, in years, months and days.",
           "To check eligibility, open Check an age limit and type the minimum and maximum age, and any relaxation."],
    faq=[("How is age calculated for exams?", "Exams count your completed age on a cut-off date given in the notification, often 1 January or 1 August of the exam year. Someone born on 2 August 2000 is 25 years old on 1 August 2026, not 26."),
         ("What is age relaxation?", "Many government exams allow extra years above the maximum age for some groups, such as reserved categories, persons with disabilities and ex-servicemen. The number of years is given in each notification."),
         ("Is my date of birth saved or sent anywhere?", "No. The calculation runs in your browser and nothing is stored or sent.")],
    related=["exam-photo-signature", "photo-checker", "passport-photo-sheet", "compress-pdf"],
)

PAGES["sign-pdf"] = dict(
    tool="signpdf", name="Sign PDF", script="sign-page.js",
    title="Sign PDF Online – Add Your Signature Image to a PDF, Free | SaralPDF",
    desc="Put your signature on a PDF: add a photo of your signature, remove its white background, drag it into place and save. Works on mobile. Free, nothing is uploaded.",
    h1="Sign PDF: put your signature on a PDF",
    lede="Add a PDF and a photo of your signature. The white paper is removed, so only the ink shows. Drag it into place, then save the signed PDF.",
    trust=["Your files never leave your device", "Free, no sign-up", "Works on mobile"],
    panel=f'''<section class="panel sg" aria-labelledby="sg-h">
    <div class="panel-h"><h2 id="sg-h">Your files</h2></div>
    <div class="panel-b">
      <div class="two sg-picks">
        <div class="field"><span class="lbl">1. PDF</span><label class="btn sg-pick" for="sg-pdf">{UP}<span id="sg-pdf-name">Choose PDF</span></label><input type="file" id="sg-pdf" accept="application/pdf,.pdf" class="sr"></div>
        <div class="field"><span class="lbl">2. Signature</span><label class="btn sg-pick" for="sg-img">{UP}<span id="sg-img-name">Choose signature image</span></label><input type="file" id="sg-img" accept="image/*" class="sr"></div>
      </div>
      <label class="check"><input type="checkbox" id="sg-clear" checked><span>Remove the white paper around the signature</span></label>
      <p class="help" id="sg-help">Sign with a dark pen on white paper and take a photo in daylight. Clean Signature can tidy it first.</p>
      <div class="sg-work" id="sg-work" hidden>
        <div class="sg-bar">
          <button type="button" class="icon-btn" id="sg-prev" aria-label="Previous page"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M10 3L5 8l5 5"/></svg></button>
          <span id="sg-page" aria-live="polite"></span>
          <button type="button" class="icon-btn" id="sg-next" aria-label="Next page"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 3l5 5-5 5"/></svg></button>
        </div>
        <div class="sg-stage" id="sg-stage"><canvas id="sg-canvas"></canvas><img id="sg-sig" alt="Your signature" hidden draggable="false"></div>
        <p class="help" id="sg-tip">Drag the signature to move it, or tap the page where it should go.</p>
        <div class="field"><label for="sg-size">Signature size</label><input type="range" id="sg-size" min="6" max="60" value="24"></div>
        <div class="field"><span class="lbl" id="sg-where-l">Sign</span>
          <div class="seg" role="radiogroup" aria-labelledby="sg-where-l">
            <label><input type="radio" name="sg-where" value="this" checked><span>This page</span></label>
            <label><input type="radio" name="sg-where" value="all"><span>Every page</span></label>
          </div></div>
        <button type="button" class="btn primary big wide" id="sg-save" disabled>Save signed PDF</button>
        <p class="sg-msg" id="sg-msg" role="status" aria-live="polite"></p>
      </div>
    </div>
  </section>''',
    steps=["Choose your PDF. Its first page appears.", "Choose a photo or scan of your signature. The white paper around it is removed.",
           "Drag the signature into place and set its size. Use the arrows to go to another page.",
           "Choose This page or Every page, then tap Save signed PDF."],
    faq=[("Is this a digital signature?", "No. It places a picture of your handwritten signature on the page, like signing a printout. Some documents need a certified digital signature (DSC) or a handwritten signature instead. Check what the receiver accepts."),
         ("Can I sign several pages?", "Yes. Choose Every page to put the signature in the same place on every page, or sign one page, save, and sign the saved file again for a different spot."),
         ("Is my PDF uploaded?", "No. The PDF and your signature are handled in your browser and never leave your device.")],
    related=["clean-signature", "merge-pdf", "compress-pdf", "split-pdf"],
)

PAGES["image-to-text"] = dict(
    tool="ocr", name="Image to Text", script="ocr-page.js",
    title="Image to Text (OCR) – Copy Hindi and English Text from a Photo, Free | SaralPDF",
    desc="Get the text out of a photo, screenshot or scanned page, in Hindi, English or both. Copy it or save it as a .txt file. Free, and your image is read in your browser.",
    h1="Image to Text: copy text from a photo",
    lede="Add a photo, screenshot or scan. SaralPDF reads the Hindi and English text in it, so you can copy, edit or save it. The image is read on your device.",
    trust=["Your image never leaves your device", "Hindi and English", "Free, no sign-up"],
    panel=f'''<section class="panel oc" aria-labelledby="oc-h">
    <div class="panel-h"><h2 id="oc-h">Your images</h2>
      <div class="seg" role="radiogroup" aria-label="Language">
        <label><input type="radio" name="oc-lang" value="hin+eng" checked><span>Hindi + English</span></label>
        <label><input type="radio" name="oc-lang" value="eng"><span>English</span></label>
        <label><input type="radio" name="oc-lang" value="hin"><span>Hindi</span></label>
      </div>
    </div>
    <div class="panel-b">
      <div class="drop oc-drop" id="oc-drop">
        <p class="big" id="oc-drop-t">Drop images here</p>
        <div class="drop-actions"><label class="btn primary big" for="oc-picker">Choose images</label><button type="button" class="btn link" id="oc-example">Try an example</button></div>
        <p class="small">JPG, PNG or WebP. You can also paste a screenshot with <span class="kbd">Ctrl</span> + <span class="kbd">V</span>. For a PDF, turn its pages into images with PDF to Image first.</p>
        <input type="file" id="oc-picker" accept="image/jpeg,image/png,image/webp,image/bmp" multiple class="sr">
      </div>
      <ul class="oc-files" id="oc-files"></ul>
      <div class="oc-prog" id="oc-prog" hidden><progress id="oc-bar" max="100" value="0"></progress><span id="oc-status" aria-live="polite"></span></div>
      <div class="kd-box oc-res" id="oc-res" hidden>
        <label class="lbl" for="oc-out">Text</label>
        <textarea id="oc-out" rows="12" spellcheck="false"></textarea>
        <div class="kd-row"><button type="button" class="btn primary" id="oc-copy">Copy</button><button type="button" class="btn" id="oc-dl">Download .txt</button><button type="button" class="btn quiet" id="oc-clear">Clear</button></div>
      </div>
      <p class="help" id="oc-help">The first time, about 8 MB of reading data downloads. After that your browser keeps it, so it starts faster.</p>
    </div>
  </section>''',
    steps=["Pick the language of the text: Hindi + English, English or Hindi.", "Add one or more images, or paste a screenshot.",
           "Wait while the text is read. It takes a few seconds per image.", "Check the text, correct any mistakes, then tap Copy or Download .txt."],
    faq=[("How accurate is it?", "Printed text in a clear, straight photo is usually read well. Handwriting, very small print, decorative fonts and blurry or tilted photos give more mistakes, so always read through the result."),
         ("Can it read a PDF?", "Turn the PDF pages into images with PDF to Image first, then add those images here."),
         ("Is my image uploaded?", "No. The reading engine and the language data download to your browser, and your image is read there. It never leaves your device.")],
    related=["pdf-to-image", "krutidev-to-unicode", "enhance", "crop-image"],
)


def tool_li(slug, src):
    m = re.search(r'<li><a class="tool" href="/%s/".*?</li>' % re.escape(slug), src, re.S)
    assert m, slug
    return re.sub(r'<span class="t-new">New</span>', "", m.group(0))


def build(slug, P, tpl):
    e = lambda x: html.escape(x, quote=True)
    url = f"{SITE}/{slug}/"
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">\n', "", tpl)
    s = re.sub(r"<title>.*?</title>", f"<title>{e(P['title'])}</title>", s, count=1)
    for k in ('name="description"', 'property="og:description"'):
        s = re.sub(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{e(P["desc"])}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(P["title"])}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s, count=1)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": f"{P['name']} – SaralPDF", "url": url, "applicationCategory": "UtilitiesApplication",
         "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "description": P["desc"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in P["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                                                       {"@type": "ListItem", "position": 2, "name": P["name"], "item": url}]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld) + "</script>", s, count=1)
    ico = re.search(r'<li><a class="tool" href="/%s/".*?<span class="t-ico">(<svg.*?</svg>)' % slug, s, re.S).group(1)
    trust = "".join(f"<li>{LOCK if i == 0 else TICK}<span>{e(x)}</span></li>" for i, x in enumerate(P["trust"]))
    hero = (f'<section class="tool-hero">\n    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span>{e(P["name"])}</span></nav>\n'
            f'    <div class="th-row"><span class="hero-ico" data-tool="{P["tool"]}" aria-hidden="true">{ico}</span><h1>{e(P["h1"])}</h1></div>\n'
            f'    <p class="lede">{e(P["lede"])}</p>\n    <ul class="trust">{trust}</ul>\n  </section>')
    s = re.sub(r'<section class="tool-hero">.*?</section>', lambda m: hero, s, count=1, flags=re.S)
    s = re.sub(r'<section class="panel kd".*?\n  </section>', lambda m: P["panel"], s, count=1, flags=re.S)
    steps = "".join(f"<li>{e(x)}</li>" for x in P["steps"])
    qa = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in P["faq"])
    info = (f'<section class="tool-info" data-tool-content="{P["tool"]}">\n    <div><h2>How to use it</h2><ol>{steps}</ol></div>\n'
            f'    <div><h2>Questions</h2>{qa}</div>\n  </section>')
    s = re.sub(r'<section class="tool-info"[^>]*>.*?</section>', lambda m: info, s, count=1, flags=re.S)
    s = re.sub(r'\n  <section class="tool-guide".*?</section>', "", s, flags=re.S)
    rel = "".join(tool_li(r, s) for r in P["related"])
    s = re.sub(r'<section class="related" aria-labelledby="rel-h-kruti">.*?</section>',
               lambda m: f'<section class="related" aria-labelledby="rel-h-{P["tool"]}">\n    <h2 id="rel-h-{P["tool"]}">Related tools</h2>\n    <ul class="tlist">{rel}</ul>\n  </section>',
               s, count=1, flags=re.S)
    s = s.replace('<script src="/assets/krutidev.js?v=2"></script>\n', "")
    s = re.sub(r'<script src="/assets/kruti-page.js\?v=\d+"></script>', f'<script src="/assets/{P["script"]}?v=1"></script>', s)
    assert P["script"] in s and 'kd-in' not in s, slug
    import os
    os.makedirs(slug, exist_ok=True)
    open(f"{slug}/index.html", "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    tpl = open(TEMPLATE, encoding="utf-8").read()
    for slug, P in PAGES.items():
        build(slug, P, tpl)
        print(slug)
