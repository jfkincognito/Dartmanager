// Trainings-Zähler: offline-fähig. Seite zuerst aus dem Netz (für Updates), sonst aus dem Speicher.
const C = 'tz-v10';
const F = ['./', './index.html', './manifest.webmanifest', './icon-180.png', './icon-192.png', './icon-512.png', './fonts/barlow-latin-400-normal.woff2', './fonts/barlow-latin-500-normal.woff2', './fonts/barlow-latin-600-normal.woff2', './fonts/barlow-condensed-latin-500-normal.woff2', './fonts/barlow-condensed-latin-600-normal.woff2', './fonts/barlow-condensed-latin-700-normal.woff2'];
self.addEventListener('install', e => { e.waitUntil(caches.open(C).then(c => c.addAll(F))); self.skipWaiting(); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== C).map(x => caches.delete(x)))));
  self.clients.claim();
});
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET') return;
  const u = new URL(r.url);
  // Nur eigene App-Dateien zwischenspeichern: keine GitHub-Daten, keine Autodarts-Würfe
  if (u.origin !== self.location.origin || u.pathname.startsWith('/ad/') || r.headers.has('Authorization')) return;
  const put = res => { if (res && (res.ok || res.type === 'opaque')) { const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); } return res; };
  if (r.mode === 'navigate') {
    e.respondWith(fetch(r).then(put).catch(() => caches.match(r).then(x => x || caches.match('./index.html'))));
    return;
  }
  e.respondWith(caches.match(r).then(x => x || fetch(r).then(put)));
});
