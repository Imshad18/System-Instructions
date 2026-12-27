// GitHub Pages cannot send two headers that a browser wants before it lets a page use all processor cores.
// This small worker adds them to the game's own files. It stores nothing and touches no other site.
addEventListener('install', () => skipWaiting());
addEventListener('activate', e => e.waitUntil(clients.claim()));
addEventListener('fetch', e => {
  const r = e.request;
  if (new URL(r.url).origin !== location.origin || (r.cache === 'only-if-cached' && r.mode !== 'same-origin')) return;
  e.respondWith(fetch(r).then(a => {
    if (!a.status) return a;
    const h = new Headers(a.headers);
    h.set('Cross-Origin-Opener-Policy', 'same-origin');
    h.set('Cross-Origin-Embedder-Policy', 'require-corp');
    h.set('Cross-Origin-Resource-Policy', 'same-origin');
    return new Response(a.body, { status: a.status, statusText: a.statusText, headers: h });
  }));
});
