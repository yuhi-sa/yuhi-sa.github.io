const CACHE = "pomodoro-v2";
const APP_SHELL = "/pomodoro/";

self.addEventListener("install", () => {
  self.skipWaiting();
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)),
        ),
      )
      .then(() => self.clients.claim()),
  );
});

self.addEventListener("fetch", (e) => {
  const { request } = e;
  if (request.method !== "GET" || !request.url.startsWith(self.location.origin))
    return;

  e.respondWith(
    fetch(request)
      .then((res) => {
        // Only cache successful, non-opaque responses; caching 404s or
        // error pages would serve them again while offline.
        if (res.ok && res.type === "basic") {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(request, copy));
        }
        return res;
      })
      .catch(async () => {
        const cached = await caches.match(request);
        if (cached) return cached;
        // Offline navigation fallback: serve the app shell.
        if (request.mode === "navigate") {
          const shell = await caches.match(APP_SHELL);
          if (shell) return shell;
        }
        return Response.error();
      }),
  );
});
