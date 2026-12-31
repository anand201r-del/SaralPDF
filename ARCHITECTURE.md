# SaralPDF Architecture

SaralPDF is a static website. There is no backend server and no database. Every PDF and image operation runs inside the visitor's browser, so files never leave their device.

Live site: https://saralpdf.in

## Contents

1. [System overview](#1-system-overview)
2. [Repository structure](#2-repository-structure)
3. [Page model](#3-page-model)
4. [Application design](#4-application-design)
5. [Processing pipelines](#5-processing-pipelines)
6. [Key algorithms](#6-key-algorithms)
7. [Language switch (English / Hindi)](#7-language-switch-english--hindi)
8. [Privacy and security](#8-privacy-and-security)
9. [Deployment](#9-deployment)
10. [SEO](#10-seo)
11. [Design decisions and trade-offs](#11-design-decisions-and-trade-offs)

---

## 1. System overview

```mermaid
flowchart LR
    U["User's browser"]
    subgraph Hosting
        DNS["Hostinger DNS<br/>saralpdf.in"]
        GH["GitHub Pages<br/>HTML, CSS, JS"]
    end
    subgraph CDNs["Public CDNs (code only)"]
        CDNJS["cdnjs<br/>pdf-lib, PDF.js, JSZip"]
        JSD["jsDelivr<br/>heic2any, background-removal"]
        GF["Google Fonts"]
    end
    U -- "1. resolve domain" --> DNS
    U -- "2. load pages" --> GH
    U -- "3. load libraries" --> CDNJS
    U -. "loaded only when needed" .-> JSD
    U --> GF
    F[("User's files")] -- "processed locally,<br/>never uploaded" --> U
```

| Layer | Technology |
|---|---|
| Hosting | GitHub Pages (free, HTTPS) |
| Domain | saralpdf.in, registered at Hostinger, A and CNAME records point to GitHub Pages |
| Front end | Plain HTML, CSS and JavaScript (no framework, no build step needed to run) |
| PDF engine | pdf-lib 1.17.1 (create and merge), PDF.js 3.11.174 (read and render) |
| Image engine | Canvas API, heic2any (iPhone photos) |
| AI | @imgly/background-removal 1.5.8 (ONNX IS-Net model on WebAssembly) |
| Packaging | JSZip 3.10.1 |

---

## 2. Repository structure

```
SaralPDF/
├── index.html                  Home page: searchable tool directory
├── image-to-pdf/index.html     ┐
├── merge-pdf/index.html        │
├── compress-pdf/index.html     │
├── pdf-to-image/index.html     │
├── compress-image/index.html   │  One page per tool.
├── resize-image/index.html     │  Same app, different title, description,
├── crop-image/index.html       │  heading, how-to steps and FAQ.
├── exam-photo-signature/...    │
├── convert-image/index.html    │
├── enhance/index.html          │
├── remove-background/index.html│
├── photo-name-date/  join-photo-signature/  split-pdf/  passport-photo-sheet/ ┘
├── krutidev-to-unicode/  Kruti Dev ⇄ Unicode text converter (own script, not app.js)
├── delete-pdf-pages/  rotate-pdf/   Split PDF with Delete or Rotate preselected
├── assets/
│   ├── app.js          The application (all tools)
│   ├── app.css         Styles for tool pages
│   ├── i18n-core.js    Language switch engine
│   ├── ui.js           Tools menu, home search, feedback dialog
│   ├── hi.js           Hindi translations
│   ├── krutidev.js     Kruti Dev 010 ⇄ Unicode conversion (tested by tests/krutidev.js)
│   ├── kruti-page.js   The Kruti Dev page: two text boxes, copy, download
│   ├── age-page.js     Age Calculator: age on a cut-off date, age-limit check
│   ├── sign-page.js    Sign PDF: signature image on a PDF (PDF.js shows, pdf-lib writes)
│   ├── ocr-page.js     Image to Text: Tesseract.js from jsDelivr, Hindi and English
│   ├── site.css        Styles for content pages
│   ├── chrome.css      Shared navy header, banners and footer (matches TechFresher Jobs)
│   └── tfj-logo.png    TechFresher Jobs logo for the banner and footer
├── compress-pdf-to-300kb/ ...   Target-size landing pages (12), made by tools/gen_size_pages.py
├── guides/             Ten how-to articles + index
├── tools/              Page generators; prerender.py writes each tool page's first screen into its HTML
├── about/  privacy/  terms/  contact/
├── sitemap.xml  robots.txt  site.webmanifest
├── favicon.ico  favicon-48.png  apple-touch-icon.png  icon-192.png  icon-512.png
├── README.md
└── ARCHITECTURE.md
```

---

## 3. Page model

Every tool page loads the **same** `app.js`. The only difference is a one-line setting that tells the app which tool to open first.

The page's first screen (intro line, drop-area text, which settings show) is also written into its HTML by `tools/prerender.py`, so nothing moves when `app.js` starts. Run it after changing a tool page or the `TOOLS` list. A browser test fails if a page is out of date.

Under each tool there is a longer help section ("Everything you need to know": when you need the tool, common problems, tips, how it works). Its text lives in `tools/guide_text_pdf.py` and `tools/guide_text_img.py` (English and Hindi) and `tools/guide_text_pages.py` (size, exam and Delete/Rotate pages, English only). `tools/gen_tool_guides.py` writes it into the pages. The Hindi is written straight into the Hindi pages, not into `hi.js`, so the language file stays small. After editing the text, run:

```
python3 tools/gen_size_pages.py && python3 tools/gen_exam_pages.py
python3 tools/gen_tool_guides.py
python3 tools/gen_hindi_tools.py && python3 tools/prerender.py
```

The page checks fail if a tool page has no help section, if a Hindi page shows the English one, or if two pages have the same text.

Age Calculator, Sign PDF and Image to Text have their own script instead of `app.js`. `tools/build_tool_pages.py` writes their English pages (header and footer copied from the Kruti Dev page); their help text is in `tools/guide_text_new.py`. Run it first, then the three commands above.

Guides: most are hand-written HTML in `guides/`. The newer ones are written in `tools/new_guides_text.py`, English and Hindi side by side, and `tools/build_guides.py` builds them, their cards and the "More guides" lists. The Hindi guides in `hi/guides/` come from `tools/hi_guides.json`:

```
python3 tools/build_guides.py && python3 tools/gen_hindi_guides.py
```

The screenshots in the guides come from the real tools: `node tools/guide_shots.js`, then `python3 tools/guide_figures.py --images`. Retake them when a tool's screen changes.

```mermaid
flowchart TB
    subgraph Pages["12 HTML pages"]
        H["/ (home)"]
        T1["/compress-image/"]
        T2["/merge-pdf/"]
        T3["... 9 more"]
    end
    subgraph Shared["Shared assets (cached once)"]
        CSS["app.css"]
        HI["hi.js"]
        I18N["i18n-core.js"]
        APP["app.js"]
    end
    H --> Shared
    T1 -- "SARAL_PAGE = {tool: 'compress'}" --> Shared
    T2 -- "SARAL_PAGE = {tool: 'merge'}" --> Shared
    T3 --> Shared
```

Script load order on each page:

1. `hi.js` (the Hindi dictionary) is loaded only for Hindi users: `i18n-core.js` writes it in before the other scripts when Hindi is already chosen, or fetches it when someone taps the Hindi button.
2. `i18n-core.js` exposes `SaralI18n.t()` and the language button.
3. `ui.js` wires the tools menu, the home search and the feedback dialog.
4. On tool pages only: `window.SARAL_PAGE = {tool: "..."}`, then `app.js`. pdf-lib, PDF.js and JSZip are not in the page: `app.js` loads them from cdnjs only when a tool needs them (`need()`), and in the background on PDF tool pages.

The home page is a lightweight tool directory with search (English and Hindi keywords) and loads no PDF libraries at all.

**Switching tools without reloading.** Tool links in the header menu and the Related tools list are real links (`<a href="/merge-pdf/">`), so they work without JavaScript and search engines can follow them. When JavaScript is running, a click is intercepted: the app switches tool in place, keeps compatible files, and updates the address bar with `history.pushState`. The browser Back button is handled through `popstate`.

---

## 4. Application design

`app.js` is a single module (an IIFE) organised around one state object and a render function.

```mermaid
flowchart LR
    subgraph Input
        D["Drag and drop"]
        P["File picker"]
        C["Paste Ctrl+V"]
    end
    D & P & C --> ADD["addFiles()<br/>type and size checks"]
    ADD --> PREP["prepare()<br/>HEIC to JPEG if needed"]
    PREP --> THUMB["makeThumb()<br/>preview, size, pages"]
    THUMB --> ST[("State st<br/>tool, files, results, busy, sel")]
    UI["Settings panel"] --> RUN
    ST --> RUN["run()<br/>calls RUN[tool]"]
    RUN --> RES["results<br/>blob, name, before/after"]
    RES --> ST
    ST --> R["render()"]
    R --> V["Tool tiles, file list,<br/>editor, results"]
    RES --> SAVE["save() / saveZip()"]
```

### State

```js
st = {
  tool:    "compress",   // active tool key
  files:   [ { id, file, name, size, kind, img, w, h, pages,
               rot, flip, crop, sample, bad, converted } ],
  results: { items: [ { name, blob, before, dims, note, preview } ],
             label, compare, zipName },
  busy:    false,        // true while processing
  sel:     12            // file shown in the crop editor
}
```

### Tool registry

Each tool is one entry in `TOOLS` (name, accepted file kind, button text, minimum files, whether it supports reordering or the crop editor) and one function in `RUN`. Adding a new tool means adding one entry, one function and one settings panel.

| Key | Accepts | Runner | Output |
|---|---|---|---|
| `img2pdf` | images | `runImg2Pdf` | 1 PDF |
| `merge` | PDFs | `runMerge` | 1 PDF |
| `pdfcompress` | PDFs | `runPdfCompress` | PDF per input |
| `pdf2img` | PDFs | `runPdf2Img` | JPG/PNG per page |
| `compress` | images | `runCompress` | image per input |
| `resize` | images | `runResize` | image per input |
| `crop` | images | `runCrop` | image per input |
| `exam` | images | `runExam` | JPG per input |
| `convert` | images | `runConvert` | image per input |
| `enhance` | images + PDFs | `runEnhance` | image or PDF per input |
| `bgremove` | images | `runBgRemove` | PNG/JPG per input |
| `namedate` | images | `runNameDate` | JPG per input, name and date added |
| `joinps` | images (2+) | `runJoin` | 1 JPG, images stacked or side by side |
| `photosheet` | images | `runPhotoSheet` | 1 PDF (A4 or 4 × 6 in, exact print size) or JPG per sheet at 300 DPI |
| `pdfpages` | PDFs | `runPdfPages` | PDF per input (kept, deleted or rotated pages), or 1 PDF per page |

### User flow

```mermaid
flowchart LR
    E["Empty state<br/>large drop area,<br/>Try with an example"] --> F["Files added<br/>drop area shrinks to<br/>Add more files"]
    F --> S["Settings + main button<br/>(fixed bottom bar on phones)"]
    S --> R["Result card<br/>stamp, big Download"]
    R -- "Do more with this file" --> F2["Next tool,<br/>same file, no re-upload"]
    R -- "Start over" --> E
```

- Example files load only when the user asks for them.
- On phones a bottom action bar appears when the main button is scrolled out of view (IntersectionObserver).
- Dragging files anywhere over the page shows a full-page drop target.
- **Tool chaining:** result blobs are turned back into `File` objects and handed to the next tool, so a user can make a PDF and compress it without downloading and re-uploading.

### Error handling

- Wrong file type, files over 50 MB and unreadable or password-protected PDFs are rejected with a plain message instead of failing silently.
- One bad file in a batch is skipped and reported; the rest are still processed.
- Heavy loops yield to the browser (`await tick()`) between pages and files, so the progress bar keeps updating.

---

## 5. Processing pipelines

### Image tools

```mermaid
flowchart LR
    A["File"] --> B{"HEIC?"}
    B -- yes --> C["heic2any<br/>to JPEG"]
    B -- no --> D["Image element"]
    C --> D
    D --> E["Canvas<br/>rotate, flip, crop, resize"]
    E --> F["toBlob<br/>JPEG / PNG / WebP"]
    F --> G["Result + preview"]
```

### PDF tools

```mermaid
flowchart LR
    A["PDF file"] --> B["PDF.js<br/>getDocument"]
    B --> C["Render each page<br/>to canvas at chosen DPI"]
    C --> D{"Tool"}
    D -- "PDF to Image" --> E["JPEG / PNG per page"]
    D -- "Compress PDF" --> F["Optional grayscale,<br/>JPEG at lower quality"]
    D -- "Enhance" --> G["Enhance pixels"]
    F & G --> H["pdf-lib<br/>new PDF, same page sizes"]
    A2["PDF files"] -- "Merge" --> I["pdf-lib copyPages"] --> H2["1 merged PDF"]
```

### Exam Photo & Signature

```mermaid
flowchart LR
    A["Photo"] --> B["Crop box locked to<br/>preset ratio W/H"]
    B --> C["Draw at exact<br/>W × H pixels"]
    C --> D["Binary search JPEG quality<br/>largest file ≤ max KB"]
    D --> E{"≥ min KB?"}
    E -- yes --> G["Done"]
    E -- no --> F["Try quality 1.0,<br/>then pad with JPEG<br/>comment bytes"]
    F --> G
```

### Remove Background

The AI library (about 40 MB for the fast model, 80 MB for the best) is imported only when this tool runs. The browser caches the model after the first download. Inference runs on WebAssembly on the user's device.

---

## 6. Key algorithms

### Compress to an exact KB size

JPEG file size grows with quality, so the app binary-searches the quality value:

```
lo = 0.05, hi = 0.95
repeat 7 times:
    q = (lo + hi) / 2
    size = encode(canvas, q)
    if size ≤ target: best = q; lo = q     # try higher quality
    else:             hi = q               # too big, go lower
```

Seven steps narrow quality to within about 1%. If even the lowest quality is too big, the image is scaled down by 20% and the search repeats (up to 10 rounds). For exam files the pixel size is fixed, so only quality changes.

### Compress a PDF to a target size

Compress PDF (Target size) and Image to PDF (Max PDF size) share `fitPdf()`:

1. Each page is rendered once at 150 DPI (or each image capped at 2400 px) and kept as a high-quality JPEG.
2. `jpegsUnder()` walks down a ladder of scales (100%, 80%, 66% … 15%). At each scale it first checks quality 0.35; if the pages still don't fit, it moves to the next scale. Otherwise it binary-searches quality between 0.35 and 0.92. Quality is preferred over resolution, so text stays readable.
3. The PDF is built with pdf-lib. If PDF structure pushes it over the limit, the budget is lowered by the excess and the search runs again.
4. A PDF that is already under the target is returned unchanged.

Landing pages such as `/compress-pdf-to-300kb/` are normal tool pages with `SARAL_PAGE.kb` set; `?kb=300` in the URL does the same on any compress page.

### Resize in cm, mm or inches

Physical sizes are converted with the chosen DPI (`px = cm / 2.54 × DPI`), and the DPI is written into the JPEG JFIF header so the file reports the right print size.

### Reaching a minimum KB (exam forms)

Some forms reject files that are too small (for example under 20 KB). Very simple images can encode smaller than that even at the highest quality. The app inserts JPEG **comment segments** (marker `FF FE`) right after the start-of-image marker. Image viewers ignore comments, so the picture is unchanged but the file reaches the required size.

### Crop editor

- Crop rectangles are stored **normalised** (0 to 1) relative to the rotated image, so they stay correct at any screen size.
- With a fixed ratio, the stored ratio is converted to normalised units (`ratio × H / W`) and enforced while dragging corners.
- The darkened area outside the crop is a box shadow inside a clipped layer, while the handles sit in a separate unclipped layer so they remain grabbable at the image edges.
- Pointer events with pointer capture work the same for mouse, touch and pen.

### Enhance Quality (no AI)

| Step | Photo | Document |
|---|---|---|
| Shadow removal | – | Estimate background: downscale 24×, 3× max-filter, upscale; divide each pixel by it |
| Colour | Saturation boost | Grayscale (or keep colour) |
| Contrast | Percentile levels stretch | Stronger percentile stretch |
| Sharpen | Laplacian kernel | Laplacian kernel |
| Black and white | – | Otsu automatic threshold |

### Privacy side effect

Images are re-drawn from pixels onto a canvas before saving, so EXIF data such as GPS location is not copied to the output.

---

## 7. Language switch (English / Hindi)

```mermaid
flowchart TB
    BTN["Language button"] --> SET["SaralI18n.set(lang)<br/>saved in localStorage"]
    SET --> WALK["Static text<br/>walk text nodes, replace if in dictionary"]
    SET --> CB["onChange listeners"]
    CB --> RENDER["app.js re-renders dynamic text<br/>using t()"]
    DICT[("hi.js<br/>English text → Hindi")] --> WALK
    DICT --> T["t('Compressing {i} of {n}', {i, n})"]
    T --> RENDER
```

- **English text is the key.** There are no separate key names to maintain; untranslated text simply stays in English.
- **Static text** in the HTML is translated by walking the page's text nodes. The original English is kept in a `WeakMap`, so switching back restores it exactly.
- **Dynamic text** (progress, results, errors) is produced through `t()`, which also fills placeholders like `{name}` and `{n}`.
- Areas that the app redraws itself are excluded from the walker to avoid double work.
- The choice is remembered with `localStorage`; first-time visitors whose browser language is Hindi start in Hindi.
- A coverage check during development compares every visible string and every `t()` call against `hi.js`, and verifies that placeholders match.

---

## 8. Privacy and security

| Concern | Approach |
|---|---|
| User files | Read with the File API and processed in memory. No network request ever contains file data. |
| Third parties | Only code is loaded from CDNs (pinned versions). Google Fonts receives standard request data. |
| Tracking | SaralPDF sets no cookies. Anonymous page and tool counts with GoatCounter (`saralpdf.goatcounter.com`), never file data. |
| Ads | Google AdSense script (`ca-pub-3433291044155300`) in every page's `<head>`, and `/ads.txt`. Ads may set cookies, as the Privacy Policy explains. Ads never see file data, which stays in the browser. |
| Contact email | Assembled in JavaScript so simple scrapers can't read it from the HTML. |
| Untrusted file names | Escaped before being inserted into the page (`esc()`). |
| HTTPS | Enforced by GitHub Pages for saralpdf.in. |

---

## 9. Deployment

```mermaid
flowchart LR
    DEV["Local folder<br/>Desktop/Projects/SaralPDF"] -- "upload / commit" --> REPO["GitHub repo<br/>anand201r-del/SaralPDF"]
    REPO -- "pages build and deployment<br/>(about 1 minute)" --> PAGES["GitHub Pages"]
    DNSR["Hostinger DNS<br/>4 × A record @ → 185.199.108–111.153<br/>CNAME www → anand201r-del.github.io"] --> PAGES
    PAGES --> SITE["https://saralpdf.in"]
```

- The `CNAME` file in the repo holds `saralpdf.in`.
- Shared files are referenced with a version query (`app.js?v=3`); increasing it after an update makes browsers fetch the new file.
- To run locally: `python -m http.server 8000` in the project folder, then open http://localhost:8000.

---

## 10. SEO

- One page per tool with a unique `<title>`, meta description, H1, how-to steps and FAQ.
- Structured data (JSON-LD): `WebApplication`, `FAQPage` and `BreadcrumbList` on tool pages; `Article` on guides.
- `sitemap.xml` lists all 34 pages; `robots.txt` points to it. The site is verified in Google Search Console.
- Canonical URLs, Open Graph tags, favicon and web app manifest on every page.
- Guides link to the matching tool pages, and tool pages link back to guides.

---

## 11. Design decisions and trade-offs

| Decision | Why | Trade-off |
|---|---|---|
| Client-side processing only | Privacy, zero server cost, works for any number of users | Limited by the user's device memory; no text-preserving PDF compression (needs Ghostscript on a server) |
| No framework, no build step | Fast to load, easy to host anywhere, easy to read | More manual DOM code |
| One shared app for all tool pages | One codebase, browser caches assets once | Every page includes all settings panels (small extra HTML) |
| Links plus `pushState` for tool tiles | Crawlable URLs and instant switching that keeps files | Extra code for Back button handling |
| Libraries from CDNs, pinned versions | Smaller repo, shared browser cache | Site depends on CDN availability |
| Lazy-loading heavy libraries | Pages open fast on mobile data | First use of HEIC or background removal waits for a download |
| Compressed PDF pages saved as images | Big size savings on scans | Text is no longer selectable |

### Possible next steps

- Web Workers for heavy pixel work so the page never pauses on large files.
- PWA service worker so tools work offline after the first visit.
- Split, rotate and delete PDF pages.
- Hindi versions of the guides at `/hi/guides/...` with `hreflang` links.
- Optional backend (Ghostscript, LibreOffice) for text-preserving compression and Word ↔ PDF.
