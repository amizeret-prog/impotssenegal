/* Sama Kaye : fonctionne sans connexion. L'appli (page, script, police) est gardée sur le téléphone ;
 * la page est redemandée au réseau d'abord, pour recevoir les mises à jour dès qu'il y a de la connexion. */
const CACHE = 'sama-kaye-f7033208';
const BASE = ['/carnet/', '/carnet/app.js?v=f7033208', '/carnet/police/jakarta-latin.woff2?v=1', '/carnet/police/jakarta-latin-ext.woff2?v=1', '/carnet/manifest.webmanifest', '/carnet/icones/icone-192.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(BASE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('sama-kaye-') && n !== CACHE).map(n => caches.delete(n)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || !u.pathname.startsWith('/carnet/') || u.pathname.startsWith('/carnet/admin')) return;
  if (r.mode === 'navigate') {
    e.respondWith(fetch(r).then(x => { const c = x.clone(); caches.open(CACHE).then(k => k.put('/carnet/', c)); return x; }).catch(() => caches.match('/carnet/')));
    return;
  }
  e.respondWith(caches.match(r).then(m => m || fetch(r).then(x => { if (x.ok) { const c = x.clone(); caches.open(CACHE).then(k => k.put(r, c)); } return x; })));
});
