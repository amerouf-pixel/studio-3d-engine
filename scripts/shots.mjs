// Captures d'une page à des positions de défilement (en écrans, ou en px avec le suffixe « px »), défilement progressif
// pour déclencher les animations ; « masquer_film » cache les images et vidéos du film (la page doit tenir sans elles).
// Usage (depuis <projet>/tools) : node shots.mjs url dossier_sortie largeur hauteur pos1,pos2,... [masquer_film]
// Sorties : s_<pos>.png dans dossier_sortie ; erreurs de la page dans la console.
import puppeteer from 'puppeteer-core';
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
import fs from 'node:fs';
const [, , url, out, w = 1440, h = 900, list = '0,1,2', hide] = process.argv;
fs.mkdirSync(out, { recursive: true });
const b = await puppeteer.launch({ executablePath: cheminChrome(), headless: 'new',
  args: [...argsGPU(), '--enable-gpu', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required', '--hide-scrollbars'] });
const p = await b.newPage();
await p.setViewport({ width: +w, height: +h, deviceScaleFactor: 1, isMobile: +w < 600, hasTouch: +w < 600 });
p.on('pageerror', (e) => console.error('pageerror:', e.message));
p.on('console', (m) => { if (m.type() === 'error') console.error('console:', m.text()); });
await p.goto(url, { waitUntil: 'networkidle0' });
if (hide) await p.addStyleTag({ content: '.film__layer img,.film__layer video{visibility:hidden!important}' });
await new Promise((r) => setTimeout(r, 2600));
const H = await p.evaluate(() => document.documentElement.scrollHeight);
console.log('hauteur page', H, 'px =', (H / h).toFixed(1), 'écrans');
for (const s of list.split(',')) {
  const y = s.endsWith('px') ? parseFloat(s) : Math.round(parseFloat(s) * h);
  // défilement progressif pour que les animations « une fois » se déclenchent
  await p.evaluate(async (y) => { const st = scrollY; const n = 12; for (let i = 1; i <= n; i++) { scrollTo(0, st + (y - st) * i / n); await new Promise((r) => requestAnimationFrame(r)); } }, y);
  await new Promise((r) => setTimeout(r, 1600));
  await p.screenshot({ path: `${out}/s_${s.replace('.', '_')}.png` });
  console.log('ok', s);
}
await b.close();
