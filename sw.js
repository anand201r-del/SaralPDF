/* SaralPDF service worker: lets the site be installed and open offline after a first visit.
   Pages: network first (so updates show at once), the saved copy when offline.
   Site files and the PDF libraries: saved on first use, then served from the saved copy.
   The background-removal AI model and the visit counter are never stored here. */
const VERSION = "v1";
const PAGES = "saral-pages-" + VERSION;
const FILES = "saral-files-" + VERSION;
const START = ["/", "/compress-pdf/", "/compress-image/", "/exam-photo-signature/", "/image-to-pdf/", "/merge-pdf/"];

self.addEventListener("install", e => {
  // the home page and the most used tools, so the app opens offline straight after installing
  e.waitUntil(caches.open(PAGES).then(c => c.addAll(START)).catch(() => {}).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith("saral-") && k !== PAGES && k !== FILES).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

const storable = url =>
  (url.origin === location.origin && (url.pathname.startsWith("/assets/") || /\.(png|ico|webmanifest)$/.test(url.pathname))) ||
  url.hostname === "cdnjs.cloudflare.com" ||
  url.hostname === "fonts.googleapis.com" || url.hostname === "fonts.gstatic.com" ||
  (url.hostname === "cdn.jsdelivr.net" && url.pathname.includes("/heic2any"));

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);

  if (req.mode === "navigate" && url.origin === location.origin) {
    e.respondWith(
      fetch(req).then(res => {
        if (res.ok) { const copy = res.clone(); caches.open(PAGES).then(c => c.put(url.pathname, copy)); }
        return res;
      }).catch(() => caches.match(url.pathname, { cacheName: PAGES })
        .then(hit => hit || caches.match("/", { cacheName: PAGES }))
        .then(hit => hit || new Response("You are offline. Open SaralPDF once while online, then it works offline.", { headers: { "Content-Type": "text/plain; charset=utf-8" } })))
    );
    return;
  }

  if (storable(url)) {
    e.respondWith(
      caches.open(FILES).then(c => c.match(req).then(hit => hit || fetch(req).then(res => {
        if (res.ok || res.type === "opaque") {
          c.put(req, res.clone());
          // PDF.js loads its worker only when a PDF is opened: save it now so PDF tools also work offline
          if (url.pathname.endsWith("/pdf.min.js")) c.add(url.href.replace(/pdf\.min\.js$/, "pdf.worker.min.js")).catch(() => {});
        }
        return res;
      })))
    );
  }
});
