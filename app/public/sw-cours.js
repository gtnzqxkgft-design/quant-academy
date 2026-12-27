// Loaded by the service worker after sw-hors-v1.js (importScripts, see vite.config.ts): the figures of the courses kept
// on the device, the page of the app opened with something after its address, and every file of the app checked before it
// is installed.

// A figure on screen: the one kept with this version of the lesson (`?e=<fingerprint>`, src/content/loader.ts), else
// the network, which has a few seconds and is believed only when it answers with an image, else any version kept.
// Without a fingerprint, the app does not know which version it wants: the one kept will do. Nothing is written here:
// src/offline/kept.ts keeps the files. `qa-figures`: the figures of the app before this one, until kept.ts takes them over.
self.addEventListener('fetch', function (event) {
  var request = event.request;
  var url = new URL(request.url);
  if (request.method !== 'GET' || request.destination !== 'image' || url.origin !== self.location.origin
    || !/\/content\/figures\/.+\.svg$/.test(url.pathname)) return;
  event.stopImmediatePropagation();
  event.respondWith(figure(request.url, url.searchParams.get('e')));
});

var silentAt = 0;                                  // the last time the network did not give a figure
var SILENT_MS = 60000;                             // since then, no figure waits for it when another version is here

async function figure(url, print) {
  var kept = async function (name, options) {
    var response = await caches.has(name) ? await (await caches.open(name)).match(url, options) : undefined;
    return response && /svg/.test(response.headers.get('content-type') || '') ? response : undefined;
  };
  var none = function () { return undefined; };
  var any = { ignoreSearch: true };
  var exact = await kept('qa-cours', print === null ? any : undefined).catch(none);
  if (exact) return exact;
  var former = await kept('qa-figures', any).catch(none);
  if (former && (print === null || await fingerprint(former.clone()).catch(none) === print)) return former;
  var older = await kept('qa-cours', any).catch(none) || former;
  if (older && Date.now() - silentAt < SILENT_MS) return older;
  var abort = new AbortController();
  var timer = setTimeout(function () { abort.abort(); }, older ? 4000 : 8000);
  try {
    var response = await fetch(url, { cache: 'no-cache', redirect: 'error', signal: abort.signal });
    if (response.ok && /svg/.test(response.headers.get('content-type') || '')) return response;
  } catch (error) {
    // No network, or nobody at the other end.
  } finally {
    clearTimeout(timer);
  }
  silentAt = Date.now();
  return older || Response.error();
}

async function fingerprint(response) {
  var digest = new Uint8Array(await crypto.subtle.digest('SHA-256', await response.arrayBuffer()));
  return Array.from(digest.subarray(0, 8)).map(function (byte) { return byte.toString(16).padStart(2, '0'); }).join('');
}

// The app opened with something after its address (`?…`: a link shared by the host, a favorite): it comes from the device
// like any other opening (ignoreURLParametersMatching, vite.config.ts), but the site is still told, because the host may
// have something to note with it (the right to see a protected preview). Nobody waits for its answer.
self.addEventListener('fetch', function (event) {
  var url = new URL(event.request.url);
  if (event.request.mode !== 'navigate' || url.search === '' || !isPage(url)) return;
  event.waitUntil(attempt(url.href, { credentials: 'include', cache: 'no-store' }).catch(function () { return undefined; }));
});

function isPage(url) {
  var scope = new URL(self.registration.scope);
  return url.origin === scope.origin && (url.pathname === scope.pathname || url.pathname === scope.pathname + 'index.html');
}

// While a version is being installed, one file lost on the way would refuse it whole: each one is asked up to three times.
// And the page of the app is read: anything else in its place (a page to sign in, a site said to be blocked) refuses the
// installation, and the version in place goes on.
var installing = false;
self.addEventListener('install', function () { installing = true; });
self.addEventListener('activate', function () { installing = false; });

var fetchNow = self.fetch.bind(self);
var ANSWER_MS = 30000;

/** One request, given up when no answer begins in time. */
async function attempt(input, init) {
  var abort = new AbortController();
  var timer = setTimeout(function () { abort.abort(); }, ANSWER_MS);
  try {
    return await fetchNow(input, Object.assign({}, init, { signal: abort.signal }));
  } finally {
    clearTimeout(timer);
  }
}

self.fetch = async function (input, init) {
  if (!installing) return fetchNow(input, init);
  for (var pause = 1000; ; pause *= 3) {
    try {
      var response = await attempt(typeof input === 'string' ? input : input.clone(), init);
      if (response.status >= 500) throw new TypeError('panne');
      if (isPage(new URL(typeof input === 'string' ? input : input.url || String(input), self.location.href))) {
        var text = await response.clone().text();
        if (!response.ok || text.indexOf('<div id="root">') < 0 || text.indexOf('<title>Quant Academy</title>') < 0) throw new TypeError('page inattendue');
      }
      return response;
    } catch (error) {
      if (pause > 3000) throw error;
      await new Promise(function (resolve) { setTimeout(resolve, pause); });
    }
  }
};
