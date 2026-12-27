// Loaded first by the service worker (importScripts, see vite.config.ts): the old version, served under
// ./v1/, stays out of it. Its requests are not answered by the service worker, not even passed through:
// this listener runs before Workbox's and stops the event there, so the browser fetches them itself.
self.addEventListener('fetch', function (event) {
  var url = new URL(event.request.url);
  var v1 = new URL('v1/', self.registration.scope);
  if (url.origin === v1.origin && url.pathname.indexOf(v1.pathname) === 0) event.stopImmediatePropagation();
});

// The last answers, sent to the account while the page is closing (src/account/engine.ts, leave): a request that a
// service worker lets pass dies with the page, so this one is carried by the worker, which outlives it. Nothing is
// kept: like every exchange of the account, it never enters a cache.
self.addEventListener('fetch', function (event) {
  var request = event.request;
  if (!request.keepalive || request.method !== 'POST' || new URL(request.url).origin === self.location.origin) return;
  event.stopImmediatePropagation();
  event.respondWith(fetch(request));
});
