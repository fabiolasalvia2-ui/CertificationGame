// CertLegend — Service Worker (PWA + Offline Podcast Audio & HD WebP Art Cache)
const CACHE_VERSION = 'certlegend-v2026-10';
const AUDIO_CACHE = 'certgame-audio-v1';

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_VERSION).then((cache) =>
      cache.addAll(['/manifest.webmanifest', '/icons/icon-192.png', '/icons/icon-512.png', '/icons/apple-touch-icon.png']).catch(() => {})
    )
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys
          .filter((k) => k !== CACHE_VERSION && k !== AUDIO_CACHE)
          .map((k) => caches.delete(k))
      )
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  // Never intercept Firebase Hosting reserved auth/init routes or Admin console
  if (url.pathname.startsWith('/__/')) return;
  if (url.pathname === '/admin' || url.pathname.startsWith('/admin/') || url.pathname === '/admin.html') return;

  // Cache-first for Mestre Orion MP3s, HD WebP artworks & icons so Podcast Mode & Arenas work instantly and offline!
  if (url.pathname.startsWith('/audio/') || url.pathname.startsWith('/assets/') || url.pathname.startsWith('/icons/')) {
    event.respondWith(
      caches.open(AUDIO_CACHE).then(async (cache) => {
        const cached = await cache.match(req);
        if (cached) return cached;
        const net = await fetch(req);
        if (net && net.ok && net.status === 200) {
          cache.put(req, net.clone()).catch(() => {});
        }
        return net;
      })
    );
    return;
  }

  // Network-first for HTML & app shell so live deploys always take effect immediately
  if (req.mode === 'navigate' || url.pathname.endsWith('.html') || url.pathname === '/') {
    event.respondWith(
      fetch(req)
        .then((res) => {
          if (res && res.ok) {
            const copy = res.clone();
            caches.open(CACHE_VERSION).then((c) => c.put('/', copy)).catch(() => {});
          }
          return res;
        })
        .catch(() => caches.match('/') || caches.match('/gail_empires_aoe_preview.html'))
    );
  }
});
