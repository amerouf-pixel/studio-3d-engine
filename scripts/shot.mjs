// Capture d'une page (écran ou page entière).
// Usage (depuis <projet>/tools) : node shot.mjs url sortie.png [largeur=1440] [hauteur=900] [pleine_page]
// Sortie : sortie.png.
import puppeteer from 'puppeteer-core';
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
const [, , url, out, w = 1440, h = 900, full] = process.argv;
const b = await puppeteer.launch({ executablePath: cheminChrome(), headless: 'new', args: [...argsGPU(), '--enable-gpu', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
const p = await b.newPage(); await p.setViewport({ width: +w, height: +h, deviceScaleFactor: 1 });
p.on('pageerror', e => console.error('pageerror:', e.message));
await p.goto(url, { waitUntil: 'networkidle0' }); await new Promise(r => setTimeout(r, 1200));
await p.screenshot({ path: out, fullPage: !!full }); await b.close();
