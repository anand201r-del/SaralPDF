/* SaralPDF smoke tests: page checks for every page, then the main tools in a real browser.
   Run from the repo root:  node tests/smoke.js
   Needs the `playwright` package and its Chromium (GitHub Actions installs both, see .github/workflows/tests.yml).
   LOCAL_LIBS=<node_modules dir> serves pdf-lib, PDF.js and JSZip from disk instead of cdnjs (for machines without internet),
   and Tesseract.js with its Hindi and English data instead of jsDelivr, if they are installed there.
   Exits with code 1 if anything fails. */
"use strict";
const fs = require("fs"), path = require("path"), http = require("http");
const { chromium } = require("playwright");

const ROOT = path.resolve(__dirname, "..");
const SITE = "https://saralpdf.in";
const fails = [];
const fail = (where, what) => { fails.push(where + ": " + what); console.log("  ✗ " + where + ": " + what); };
const pass = what => console.log("  ✓ " + what);

/* ---------- 1. page checks (no browser) ---------- */
function pages() {
  const out = [];
  (function walk(dir) {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      if (e.name.startsWith(".") || e.name === "node_modules" || e.name === "tests") continue;
      const p = path.join(dir, e.name);
      if (e.isDirectory()) walk(p);
      else if (e.name === "index.html") out.push("/" + path.relative(ROOT, dir).split(path.sep).join("/") + (dir === ROOT ? "" : "/"));
    }
  })(ROOT);
  return out.map(u => u.replace(/^\/\/$/, "/")).sort();
}
const fileFor = u => path.join(ROOT, u, "index.html");
const exists = u => fs.existsSync(fileFor(u));

function pageChecks(urls) {
  console.log("Page checks (" + urls.length + " pages)");
  const titles = new Map();
  for (const u of urls) {
    const s = fs.readFileSync(fileFor(u), "utf8");
    const h1 = (s.match(/<h1[\s>]/g) || []).length;
    if (h1 !== 1) fail(u, h1 + " <h1> elements");
    const title = (s.match(/<title>([^<]*)<\/title>/) || [])[1];
    if (!title) fail(u, "no <title>"); else titles.set(title, (titles.get(title) || []).concat(u));
    if (!/<meta name="description" content="[^"]{50,}">/.test(s)) fail(u, "missing or short meta description");
    const canon = (s.match(/<link rel="canonical" href="([^"]*)">/) || [])[1];
    if (canon !== SITE + u) fail(u, "canonical is " + canon);
    if (!s.includes("adsbygoogle.js?client=ca-pub-3433291044155300")) fail(u, "no AdSense code");
    for (const m of s.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) {
      try { JSON.parse(m[1]); } catch (e) { fail(u, "JSON-LD doesn't parse"); }
    }
    const ids = [...s.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]);
    const dup = [...new Set(ids.filter((x, i) => ids.indexOf(x) !== i))];
    if (dup.length) fail(u, "duplicate ids: " + dup.join(", "));
    for (const m of new Set([...s.matchAll(/href="(\/[^"#?]*)/g)].map(m => m[1]))) {
      const last = m.split("/").pop();
      const ok = last.includes(".") ? fs.existsSync(path.join(ROOT, m)) : exists(m.endsWith("/") ? m : m + "/");
      if (!ok) fail(u, "broken link " + m);
    }
    for (const m of s.matchAll(/<link rel="alternate" hreflang="([^"]+)" href="https:\/\/saralpdf\.in([^"]*)">/g)) {
      if (!exists(m[2])) fail(u, "hreflang " + m[1] + " points to missing " + m[2]);
      else if (m[1] !== "x-default" && !fs.readFileSync(fileFor(m[2]), "utf8").includes('href="' + SITE + u + '"')) fail(u, "hreflang " + m[2] + " doesn't point back");
    }
  }
  for (const [t, us] of titles) if (us.length > 1) fail(us.join(", "), "same title “" + t + "”");
  // every tool page has its own long help (tools/gen_tool_guides.py), in Hindi on Hindi pages, and no two pages share it
  const guides = new Map();
  for (const u of urls) {
    const s = fs.readFileSync(fileFor(u), "utf8");
    if (!(s.includes("window.SARAL_PAGE") || s.includes('<section class="tool-hero">')) || u.includes("krutidev") || u.includes("passport-photo-sheet")) continue;
    const g = s.match(/<section class="tool-guide"[\s\S]*?<\/section>/g) || [];
    if (g.length !== 1) { fail(u, g.length + " long-help sections (run tools/gen_tool_guides.py)"); continue; }
    const text = g[0].replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
    if (u.startsWith("/hi/") !== /[\u0900-\u097F]{20}/.test(text.replace(/\s/g, ""))) fail(u, "long help is in the wrong language");
    if (guides.has(text)) fail(u, "same long help as " + guides.get(text)); else guides.set(text, u);
  }
  const sm = new Set([...fs.readFileSync(path.join(ROOT, "sitemap.xml"), "utf8").matchAll(/<loc>https:\/\/saralpdf\.in([^<]*)<\/loc>/g)].map(m => m[1]));
  for (const u of urls) if (!sm.has(u)) fail(u, "not in sitemap.xml");
  for (const u of sm) if (!urls.includes(u)) fail(u, "in sitemap.xml but no page");
  if (!fails.length) pass("titles, descriptions, canonicals, JSON-LD, ids, links, hreflang, sitemap, long help");
}

/* ---------- 2. a small static server, like GitHub Pages ---------- */
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".png": "image/png", ".ico": "image/x-icon", ".xml": "application/xml", ".webmanifest": "application/manifest+json", ".txt": "text/plain" };
function serve() {
  const server = http.createServer((req, res) => {
    let p = decodeURIComponent(new URL(req.url, "http://x").pathname);
    let f = path.join(ROOT, p);
    if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
    if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, "index.html");
    if (!fs.existsSync(f)) { res.writeHead(404, { "content-type": TYPES[".html"] }); return res.end(fs.readFileSync(path.join(ROOT, "404.html"))); }
    res.writeHead(200, { "content-type": TYPES[path.extname(f)] || "application/octet-stream" });
    res.end(fs.readFileSync(f));
  });
  return new Promise(r => server.listen(0, "127.0.0.1", () => r(server)));
}

/* ---------- 3. browser tests ---------- */
async function browserTests(urls) {
  const server = await serve();
  const base = "http://127.0.0.1:" + server.address().port;
  const browser = await chromium.launch(process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY, bypass: "localhost,127.0.0.1" } } : {});
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
  await ctx.route(/fonts\.(googleapis|gstatic)\.com|gc\.zgo\.at|googlesyndication\.com/, r => r.fulfill({ body: "" }));
  if (process.env.LOCAL_LIBS) {
    const L = process.env.LOCAL_LIBS;
    const map = { "pdf-lib.min.js": "pdf-lib/dist/pdf-lib.min.js", "jszip.min.js": "jszip/dist/jszip.min.js", "pdf.min.js": "pdfjs-dist/build/pdf.min.js", "pdf.worker.min.js": "pdfjs-dist/build/pdf.worker.min.js" };
    await ctx.route(/cdnjs\.cloudflare\.com/, r => r.fulfill({ path: path.join(L, map[r.request().url().split("/").pop()]), contentType: "text/javascript" }));
    if (fs.existsSync(path.join(L, "tesseract.js")))
      await ctx.route(/cdn\.jsdelivr\.net\/npm\//, r => {
        const f = path.join(L, r.request().url().split("/npm/")[1].replace(/^(tesseract\.js(?:-core)?)@[^/]+/, "$1"));
        return fs.existsSync(f) ? r.fulfill({ path: f, contentType: f.endsWith(".js") ? "text/javascript" : "application/octet-stream" }) : r.abort();
      });
  }
  const pg = await ctx.newPage();
  let errors = [];
  pg.on("pageerror", e => errors.push(e.message));
  const step = async (name, fn) => {
    errors = [];
    try { await fn(); if (errors.length) fail(name, "page error: " + errors[0]); else pass(name); }
    catch (e) { fail(name, e.message.split("\n")[0]); }
  };
  const go = u => pg.goto(base + u);
  const ready = () => pg.waitForFunction(() => !document.querySelector("#run").disabled, null, { timeout: 15000 });
  const runTool = async () => { await pg.click("#run"); await pg.waitForSelector("#results:not([hidden])", { timeout: 30000 }); };
  const text = async sel => (await pg.textContent(sel)).replace(/\s+/g, " ").trim();
  const expect = (cond, msg) => { if (!cond) throw new Error(msg); };

  console.log("Browser tests");
  await step("every page fits a 320 px phone, with no page errors", async () => {
    await pg.setViewportSize({ width: 320, height: 700 });
    const wide = [];
    for (const u of urls) {
      await go(u + (u.startsWith("/hi/") ? "" : "?lang=en"));
      const w = await pg.evaluate(() => document.documentElement.scrollWidth);
      if (w > 320) wide.push(u + " (" + w + " px)");
      if (errors.length) throw new Error(u + ": " + errors[0]);
    }
    await pg.setViewportSize({ width: 390, height: 844 });
    expect(!wide.length, "scrolls sideways: " + wide.join(", "));
  });

  await step("tool pages don't move when the tool script starts (tools/prerender.py is up to date)", async () => {
    // one page per tool and language; app.js is held back so the page first draws from its HTML alone
    const seen = new Set(), pages = [];
    for (const u of urls) {
      const m = fs.readFileSync(fileFor(u), "utf8").match(/SARAL_PAGE=\{tool:"([a-z0-9]+)"/);
      const key = m && m[1] + (u.startsWith("/hi/") ? "-hi" : "");
      if (m && !seen.has(key)) { seen.add(key); pages.push(u); }
    }
    const c2 = await browser.newContext({ viewport: { width: 390, height: 844 } });
    await c2.route(/fonts\.(googleapis|gstatic)\.com|gc\.zgo\.at|googlesyndication\.com|cdnjs\.cloudflare\.com/, r => r.fulfill({ body: "" }));
    await c2.route(/\/assets\/app\.js/, async r => { await new Promise(t => setTimeout(t, 700)); r.continue(); });
    await c2.addInitScript(() => { window.__cls = 0; new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: "layout-shift", buffered: true }); });
    const p2 = await c2.newPage(), moved = [];
    for (const u of pages) {
      await p2.goto(base + u + (u.startsWith("/hi/") ? "" : "?lang=en"), { waitUntil: "load" });
      await p2.waitForTimeout(250);
      const cls = await p2.evaluate(() => window.__cls);
      if (cls > 0.02) moved.push(u + " (" + cls.toFixed(3) + ")");
    }
    await c2.close();
    expect(!moved.length, "layout shift: " + moved.join(", ") + ". Run python3 tools/prerender.py");
  });

  await step("Compress Image makes a smaller file; Start over frees its previews", async () => {
    await go("/compress-image/?lang=en"); await pg.click("#try-example"); await ready();
    await pg.click("label:has(#cp-m-t)"); await pg.click('#cp-chips [data-kb="50"]'); await runTool();
    expect((await text("#summary")).includes("Fits under 50 KB"), "summary: " + await text("#summary"));
    const urlsBefore = await pg.$$eval("#res-list img", a => a.map(i => i.src).filter(s => s.startsWith("blob:")));
    expect(urlsBefore.length, "no previews");
    await pg.click("#again");
    const alive = await pg.evaluate(async us => { let n = 0; for (const u of us) { try { await fetch(u); n++; } catch (_) {} } return n; }, urlsBefore);
    expect(alive === 0, alive + " preview images still in memory");
  });

  await step("Image to PDF makes a PDF", async () => {
    await go("/image-to-pdf/?lang=en"); await pg.click("#try-example"); await ready(); await runTool();
    expect(/\.pdf/.test(await text("#res-foot")), "no PDF download");
  });

  await step("Exam tool: the IBPS page opens with IBPS photo and makes 200 × 230 px", async () => {
    await go("/ibps-photo-signature-size/?lang=en");
    expect(await pg.inputValue("#ex-preset") === "ibps_photo", "preset " + await pg.inputValue("#ex-preset"));
    await pg.click("#try-example"); await ready(); await runTool();
    expect((await text("#summary")).includes("200 × 230 px"), await text("#summary"));
  });

  await step("Exam tool: photo and signature together", async () => {
    await go("/ibps-photo-signature-size/?lang=en"); await pg.check("#ex-both"); await pg.click("#try-example"); await ready();
    expect(JSON.stringify(await pg.$$eval("#files .badge.role", a => a.map(x => x.textContent))) === '["Photo","Signature"]', "file labels");
    await runTool();
    const list = await text("#res-list");
    expect(list.includes("ibps-photo-200x230.jpg") && list.includes("ibps-sign-140x60.jpg"), list.slice(0, 120));
  });

  await step("Clean Signature makes a white JPG", async () => {
    await go("/clean-signature/?lang=en"); await pg.click("#try-example"); await ready(); await runTool();
    expect((await text("#res-foot")).includes("-clean.jpg"), await text("#res-foot"));
  });

  await step("Passport Photo Sheet puts 30 photos on an A4 PDF, and 8 on 4 × 6 inch paper", async () => {
    await go("/passport-photo-sheet/?lang=en"); await pg.click("#try-example"); await ready(); await runTool();
    expect((await text("#summary")).includes("30 photos on one sheet"), await text("#summary"));
    expect((await text("#res-foot")).includes("passport-photo-sheet.pdf"), await text("#res-foot"));
    await pg.click('label:has(input[name="ps-paper"][value="4x6"])');
    expect((await text("#ps-help")).includes("8 photos"), await text("#ps-help"));
  });

  await step("Kruti Dev converter: example converts both ways, and swap carries the text over", async () => {
    await go("/krutidev-to-unicode/?lang=en"); await pg.click("#kd-example");
    const uni = "भारत एक विशाल देश है। यहाँ कई भाषाएँ बोली जाती हैं। आवेदन पत्र ध्यान से भरें।";
    expect(await pg.inputValue("#kd-out") === uni, await pg.inputValue("#kd-out"));
    await pg.click("#kd-swap");
    expect(await pg.inputValue("#kd-in") === uni, "swap didn't move the result");
    expect((await pg.inputValue("#kd-out")).startsWith("Hkkjr ,d fo'kky"), await pg.inputValue("#kd-out"));
    expect(await pg.textContent("#kd-out-l") === "Kruti Dev text", "label didn't follow the direction");
  });

  await step("Age Calculator: exact age on the cut-off date, and the age-limit check", async () => {
    await go("/age-calculator/?lang=en");
    await pg.fill("#ag-dob", "2000-08-02"); await pg.fill("#ag-on", "2026-08-01");
    expect(await text("#ag-age") === "25 years, 11 months, 30 days", await text("#ag-age"));
    await pg.click("#ag-limit summary"); await pg.fill("#ag-min", "18"); await pg.fill("#ag-max", "25");
    expect((await text("#ag-verdict")).startsWith("✓"), await text("#ag-verdict"));
    await pg.fill("#ag-max", "24");
    expect((await text("#ag-verdict")).startsWith("✗"), await text("#ag-verdict"));
    await pg.fill("#ag-rel", "3");
    expect((await text("#ag-verdict")).startsWith("✓"), "relaxation not added: " + await text("#ag-verdict"));
  });

  await step("Sign PDF: signature is placed and the signed PDF downloads", async () => {
    await go("/sign-pdf/?lang=en");
    const [pdf, sig] = await pg.evaluate(async () => {
      await new Promise(r => { const s = document.createElement("script"); s.src = "https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js"; s.onload = r; document.head.appendChild(s); });
      const d = await PDFLib.PDFDocument.create(); d.addPage([595, 842]); d.addPage([595, 842]).setRotation(PDFLib.degrees(90));
      const c = document.createElement("canvas"); c.width = 500; c.height = 200; const x = c.getContext("2d");
      x.fillStyle = "#ebe9e2"; x.fillRect(0, 0, 500, 200); x.strokeStyle = "#123"; x.lineWidth = 6; x.beginPath(); x.moveTo(40, 150); x.bezierCurveTo(150, 10, 250, 190, 460, 60); x.stroke();
      return [Array.from(await d.save()), c.toDataURL("image/jpeg").split(",")[1]];
    });
    await pg.setInputFiles("#sg-pdf", { name: "form.pdf", mimeType: "application/pdf", buffer: Buffer.from(pdf) });
    await pg.waitForSelector("#sg-work:not([hidden])");
    await pg.setInputFiles("#sg-img", { name: "sig.jpg", mimeType: "image/jpeg", buffer: Buffer.from(sig, "base64") });
    await pg.waitForSelector("#sg-sig:not([hidden])");
    // the paper around the ink is see-through
    const corner = await pg.evaluate(() => new Promise(r => { const i = new Image(); i.onload = () => { const c = document.createElement("canvas"); c.width = i.width; c.height = i.height; const x = c.getContext("2d"); x.drawImage(i, 0, 0); r(x.getImageData(1, 1, 1, 1).data[3]); }; i.src = document.querySelector("#sg-sig").src; }));
    expect(corner === 0, "paper not removed (alpha " + corner + ")");
    await pg.check('input[name="sg-where"][value="all"]');
    const [dl] = await Promise.all([pg.waitForEvent("download"), pg.click("#sg-save")]);
    expect(dl.suggestedFilename() === "form-signed.pdf", dl.suggestedFilename());
    const bytes = fs.readFileSync(await dl.path());
    expect(bytes.length > pdf.length + 1000 && bytes.slice(0, 5).toString() === "%PDF-", "signed PDF looks wrong (" + bytes.length + " bytes)");
  });

  await step("Image to Text: reads Hindi and English from the example", async () => {
    await go("/image-to-text/?lang=en"); await pg.click("#oc-example");
    await pg.waitForFunction(() => document.querySelector("#oc-out").value.length > 10, null, { timeout: 120000 });
    const out = await pg.inputValue("#oc-out");
    // the Hindi line needs a Devanagari font on this machine to be drawn, so only the English line is required
    expect(/application form/i.test(out), JSON.stringify(out));
    if (!out.includes("आवेदन")) console.log("    (Hindi line not read: no Devanagari font here?)");
  });

  await step("Photo Checker reports, and Fix it for me opens the exam tool", async () => {
    await go("/photo-checker/?lang=en"); await pg.selectOption("#ex-preset", "ibps_photo"); await pg.click("#try-example"); await ready(); await runTool();
    expect(await pg.$$eval(".chk li", l => l.length) >= 5, "too few checks");
    await pg.click("#fix-exam");
    expect(pg.url().endsWith("/exam-photo-signature/"), "went to " + pg.url());
    expect(await pg.inputValue("#ex-preset") === "ibps_photo", "preset lost");
  });

  await step("Hindi page is Hindi, and its English button opens the English page", async () => {
    await go("/hi/compress-image/");
    expect(await pg.evaluate(() => document.documentElement.lang) === "hi", "lang");
    expect(/[ऀ-ॿ]/.test(await text("h1")), "h1 not Hindi");
    await Promise.all([pg.waitForNavigation(), pg.click("#lang-btn")]);
    expect(new URL(pg.url()).pathname === "/compress-image/", pg.url());
    expect(await pg.evaluate(() => document.documentElement.lang) === "en", "still Hindi");
  });

  await step("Home search: list opens, Escape and leaving close it, Enter after Escape stays", async () => {
    await go("/?lang=en"); const q = "#tool-search", pop = "#search-pop";
    await pg.fill(q, "merge");
    expect(await pg.isVisible(pop) && await pg.getAttribute(q, "aria-expanded") === "true", "list didn't open");
    expect(await pg.getAttribute(q, "role") === "combobox", "no combobox role");
    await pg.press(q, "Escape");
    expect(!(await pg.isVisible(pop)) && await pg.getAttribute(q, "aria-expanded") === "false", "Escape didn't close");
    await pg.press(q, "Enter"); await pg.waitForTimeout(300);
    expect(new URL(pg.url()).pathname === "/", "Enter after Escape navigated to " + pg.url());
    await pg.fill(q, "photo"); await pg.focus("#lang-btn"); await pg.waitForTimeout(100);
    expect(!(await pg.isVisible(pop)), "moving focus away didn't close it");
    await pg.fill(q, "merge"); await pg.press(q, "ArrowDown");
    expect(await pg.getAttribute(q, "aria-activedescendant") === "sp-0", "no active option");
    const first = await pg.getAttribute("#sp-0", "href");
    await Promise.all([pg.waitForNavigation(), pg.press(q, "Enter")]);
    expect(new URL(pg.url()).pathname === first, "went to " + pg.url() + ", not " + first);
  });

  await browser.close(); server.close();
}

(async () => {
  const urls = pages();
  pageChecks(urls);
  try { await browserTests(urls); } catch (e) { fail("browser", e.message); }
  console.log(fails.length ? "\n" + fails.length + " failed" : "\nAll passed");
  process.exit(fails.length ? 1 : 0);
})();
