// Network-First Service Worker for Paw & Prism PWA.
// Guarantees returning players always receive the latest deployed build online,
// while providing installability and cached offline fallback.
const CACHE_PREFIX = 'paw-and-prism-pwa-';
const CACHE_VERSION = '10fe703-1796230071';
const CACHE_NAME = CACHE_PREFIX + CACHE_VERSION;
const OFFLINE_URL = 'index.offline.html';

const PRECACHE_SHELL = [
	'./',
	'index.html',
	'index.js',
	'index.manifest.json',
	'index.offline.html',
	'index.icon.png',
	'index.apple-touch-icon.png',
	'index.144x144.png',
	'index.180x180.png',
	'index.192x192.png',
	'index.512x512.png',
	'index.maskable-512x512.png',
	'index.audio.worklet.js',
	'index.audio.position.worklet.js',
];

self.addEventListener('install', (event) => {
	self.skipWaiting();
	event.waitUntil((async () => {
		const cache = await caches.open(CACHE_NAME);
		await Promise.allSettled(PRECACHE_SHELL.map((asset) => cache.add(asset)));
	})());
});

self.addEventListener('activate', (event) => {
	event.waitUntil((async () => {
		const keys = await caches.keys();
		await Promise.all(
			keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))
		);
		await self.clients.claim();
	})());
});

self.addEventListener('fetch', (event) => {
	if (event.request.method !== 'GET') {
		return;
	}
	const reqUrl = new URL(event.request.url);
	if (reqUrl.origin !== self.location.origin) {
		return;
	}

	event.respondWith((async () => {
		const cache = await caches.open(CACHE_NAME);
		try {
			const response = await fetch(event.request);
			if (response && response.ok && response.status === 200 && response.type === 'basic') {
				cache.put(event.request, response.clone());
			}
			return response;
		} catch (_err) {
			const cached = await caches.match(event.request, { ignoreSearch: true });
			if (cached) {
				return cached;
			}
			if (event.request.mode === 'navigate') {
				const cachedIndex = await cache.match('index.html');
				if (cachedIndex) {
					return cachedIndex;
				}
				const cachedOffline = await cache.match(OFFLINE_URL);
				if (cachedOffline) {
					return cachedOffline;
				}
			}
			return new Response('Offline', { status: 503, statusText: 'Service Unavailable' });
		}
	})());
});
