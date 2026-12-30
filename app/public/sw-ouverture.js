// A new version of the app takes its place as soon as it is ready, unless a window is busy: a lesson, a practice, a quiz, reviews,
// a program, a form. Loaded by the service worker (vite.config.ts, importScripts); the page does the rest (src/ui/pwa.ts).
//
// Each window says whether it can be interrupted. One of an older version does not know how to answer: its address tells.
(function () {
  var QUIET = /^#\/(?:$|carte$|cours(?:\/|$)|carnet(?:\/|$)|langues(?:\/[a-z]+)?$)/;
  var EVERY_MS = 250, FOR_MS = 60000, ANSWER_MS = 500;

  function free(client) {
    return new Promise(function (resolve) {
      var channel = new MessageChannel();
      var hash = new URL(client.url).hash || '#/';
      var late = setTimeout(function () { resolve(QUIET.test(hash)); }, ANSWER_MS);
      channel.port1.onmessage = function (event) { clearTimeout(late); resolve(event.data === true); };
      client.postMessage({ type: 'QA_FREE' }, [channel.port2]);
    });
  }

  self.addEventListener('install', function () {
    var start = Date.now();
    (function look() {
      var waiting = self.registration.waiting;
      if (!waiting) {                                    // still installing, refused, or the first version of all
        if (Date.now() - start < FOR_MS) setTimeout(look, EVERY_MS);
        return;
      }
      self.clients.matchAll({ type: 'window', includeUncontrolled: true })
        .then(function (windows) { return Promise.all(windows.map(free)); })
        .then(function (answers) { if (answers.every(Boolean)) return self.skipWaiting(); })
        .catch(function () {});                          // it waits, and the page offers it later
    })();
  });
})();
