/* Takes the screenshots shown in the guides, from the real tools with sample files.
   Serve the repo on :8765, then: node tools/guide_shots.js   (writes PNGs to .shots/, then tools/guide_figures.py --images)
   LOCAL_LIBS=<node_modules> serves the PDF libraries from disk on machines without internet. */
"use strict";
const { chromium } = require("playwright"); const path = require("path"), fs = require("fs");
const BASE = "http://localhost:8765", OUT = path.join(__dirname, "..", ".shots");
const LIBS = { "pdf-lib.min.js": "pdf-lib/dist/pdf-lib.min.js", "pdf.min.js": "pdfjs-dist/build/pdf.min.js", "pdf.worker.min.js": "pdfjs-dist/build/pdf.worker.min.js", "jszip.min.js": "jszip/dist/jszip.min.js" };
const HIDE = "#toast,#chain,#again,.rate,.share-row,#res-foot ~ *{display:none!important}";

const sample = async pg => { await pg.click("#try-example"); await pg.waitForFunction(() => !document.querySelector("#run").disabled); };
const run = async pg => { await pg.click("#run"); await pg.waitForSelector("#results:not([hidden])", { timeout: 60000 }); await pg.waitForTimeout(600); };
const radio = (pg, id) => pg.click(`label:has(#${id})`);
/* a few "scanned" pages, made here so the PDF tools have something real to work on */
async function pdfs(pg, names, pages) {
  await pg.addScriptTag({ url: "https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js" });
  const files = [];
  for (const name of names) {
    const bytes = await pg.evaluate(async ([title, n]) => {
      const d = await PDFLib.PDFDocument.create();
      for (let p = 1; p <= n; p++) {
        const c = document.createElement("canvas"); c.width = 1240; c.height = 1754; const x = c.getContext("2d");
        x.fillStyle = "#f4f1ea"; x.fillRect(0, 0, 1240, 1754); x.fillStyle = "#222"; x.font = "700 56px sans-serif"; x.fillText(title + " - page " + p, 90, 150); x.font = "30px sans-serif";
        for (let i = 0; i < 34; i++) x.fillText("Sample line " + (i + 1) + ": this page is an example made for this guide.", 90, 260 + i * 40);
        for (let i = 0; i < 9000; i++) { x.fillStyle = "rgba(0,0,0," + ((i % 7) / 40) + ")"; x.fillRect((i * 937) % 1240, (i * 613) % 1754, 2, 2); }
        const img = await d.embedJpg(c.toDataURL("image/jpeg", .95)); d.addPage([595, 842]).drawImage(img, { x: 0, y: 0, width: 595, height: 842 });
      }
      return Array.from(await d.save());
    }, [name, pages]);
    files.push({ name: name.toLowerCase().replace(/ /g, "-") + ".pdf", mimeType: "application/pdf", buffer: Buffer.from(bytes) });
  }
  await pg.setInputFiles("#picker", files); await pg.waitForFunction(() => !document.querySelector("#run").disabled);
}
const SET = "section.settings", RES = "#results", FILES = "section.files-panel";

/* guide slug -> [tool path, steps, [elements to photograph]] */
const SHOTS = {
  "compress-photo-to-20kb-50kb": ["/compress-image/", async pg => { await sample(pg); await radio(pg, "cp-m-t"); await pg.fill("#cp-kb", "20"); await run(pg); }, [SET, RES]],
  "documents-for-online-forms": ["/image-to-pdf/", async pg => { await sample(pg); await run(pg); }, [FILES, RES]],
  "exam-form-photo-signature-upload": ["/exam-photo-signature/", async pg => { await pg.selectOption("#ex-preset", "ibps_photo"); await sample(pg); await run(pg); }, [SET, RES]],
  "fix-invalid-file-size-error": ["/photo-checker/", async pg => { await pg.selectOption("#ex-preset", "ibps_photo"); await sample(pg); await run(pg); }, [RES]],
  "heic-to-jpg": ["/convert-image/", async pg => { await sample(pg); await run(pg); }, [SET, RES]],
  "kb-mb-pixels-dpi-explained": ["/compress-image/", async pg => { await sample(pg); await radio(pg, "cp-m-t"); await pg.fill("#cp-kb", "50"); await run(pg); }, [RES]],
  "kruti-dev-vs-unicode": ["/krutidev-to-unicode/", async pg => { await pg.click("#kd-example"); }, ["section.kd"]],
  "merge-pdf-files": ["/merge-pdf/", async pg => { await pdfs(pg, ["Class 10 certificate", "Class 12 certificate"], 1); await run(pg); }, [FILES, RES]],
  "pdf-to-jpg-for-forms": ["/pdf-to-image/", async pg => { await pdfs(pg, ["Mark sheet"], 2); await run(pg); }, [SET, RES]],
  "phone-photos-to-pdf": ["/image-to-pdf/", async pg => { await sample(pg); await run(pg); }, [SET, RES]],
  "photo-signature-size-cm-to-pixels": ["/resize-image/", async pg => { await sample(pg); await radio(pg, "rs-u-cm"); await pg.fill("#rs-w", "3.5"); await pg.fill("#rs-h", "4.5"); await run(pg); }, [SET, RES]],
  "print-passport-photos-at-home": ["/passport-photo-sheet/", async pg => { await sample(pg); await run(pg); }, [SET, RES]],
  "reduce-pdf-size": ["/compress-pdf/", async pg => { await pdfs(pg, ["Mark sheet"], 2); await pg.fill("#pc-kb", "200"); await run(pg); }, [SET, RES]],
  "signature-for-online-forms": ["/clean-signature/", async pg => { await sample(pg); await run(pg); }, [SET, RES]],
  "white-background-photo": ["/remove-background/", async pg => { await sample(pg); await radio(pg, "bg-o-white"); }, [SET]],
};

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  let bad = 0;
  for (const lang of ["en", "hi"]) for (const [slug, [url, steps, els]] of Object.entries(SHOTS)) {
    const ctx = await b.newContext({ viewport: { width: 430, height: 900 }, deviceScaleFactor: 2 });
    await ctx.route(/googlesyndication|goatcounter|gc\.zgo/, r => r.abort());
    if (process.env.LOCAL_LIBS) await ctx.route(/cdnjs\.cloudflare\.com/, r => r.fulfill({ path: path.join(process.env.LOCAL_LIBS, LIBS[r.request().url().split("/").pop()]), contentType: "text/javascript" }));
    const pg = await ctx.newPage();
    try {
      await pg.goto(BASE + url + "?lang=" + lang); await steps(pg);
      await pg.addStyleTag({ content: HIDE }); await pg.evaluate(() => document.fonts.ready);
      for (let i = 0; i < els.length; i++) await pg.locator(els[i]).first().screenshot({ path: path.join(OUT, `${slug}-${i + 1}-${lang}.png`) });
      console.log("ok", lang, slug);
    } catch (e) { bad++; console.log("FAIL", lang, slug, e.message.split("\n")[0]); }
    await ctx.close();
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
