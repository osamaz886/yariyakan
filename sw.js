const CACHE = "matches-v4";
const FILES = ["./", "index.html", "manifest.webmanifest", "matches.json", "icon-192.png", "icon-512.png", "logo.svg"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith("matches-") && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
// سەرەتا ئینتەرنێت، ئەگەر نەبوو کاشی پاشەکەوتکراو
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(
    fetch(e.request).then(res => {
      if (res.ok) {
        const copy = res.clone();
        e.waitUntil(caches.open(CACHE).then(c => c.put(e.request, copy)));
      }
      return res;
    }).catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || Response.error()))
  );
});
