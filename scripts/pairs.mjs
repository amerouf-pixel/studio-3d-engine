// Captures d'une page à des positions définies par sélecteur (pour comparer section à section avec un site de référence,
// ou vérifier la page avec le film masqué).
// Usage (depuis <projet>/tools) : node pairs.mjs url dossier_sortie largeur hauteur '[["nom","sélecteur",décalage_px], ...]' [masquer_film]
// Sorties : <nom>.png dans dossier_sortie.
import puppeteer from 'puppeteer-core';
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
import fs from 'node:fs';
const [, , url, out, w = 1440, h = 900, list, hide] = process.argv;
const items = JSON.parse(list);
fs.mkdirSync(out, { recursive: true });
const b = await puppeteer.launch({ executablePath: cheminChrome(), headless: 'new',
  args: [...argsGPU(), '--enable-gpu', '--ignore-gpu-blocklist', '--hide-scrollbars'] });
const p = await b.newPage();
await p.setViewport({ width: +w, height: +h, deviceScaleFactor: 1, isMobile: +w < 600, hasTouch: +w < 600 });
p.on('pageerror', (e) => console.error('pageerror:', e.message));
await p.goto(url, { waitUntil: 'networkidle0' });
if (hide) await p.addStyleTag({ content: '.film__layer img,.film__layer video{visibility:hidden!important}' });
await new Promise((r) => setTimeout(r, 2600));
for (const [name, sel, off] of items) {
  const y = await p.evaluate((sel, off) => {
    if (sel === 'top') return 0;
    if (sel === 'end') return document.documentElement.scrollHeight - innerHeight;
    if (sel.startsWith('chap:')) { const [, i, f] = sel.split(':'); const e = document.querySelectorAll('[data-scrub-band]')[+i]; return e.offsetTop + e.offsetHeight * +f; }
    const e = document.querySelector(sel); return e.getBoundingClientRect().top + scrollY + (off || 0);
  }, sel, off);
  await p.evaluate(async (y) => { const st = scrollY; const n = 14; for (let i = 1; i <= n; i++) { scrollTo(0, st + (y - st) * i / n); await new Promise((r) => requestAnimationFrame(r)); } }, y);
  await new Promise((r) => setTimeout(r, 1800));
  await p.screenshot({ path: `${out}/${name}.png` });
  console.log('ok', name, Math.round(y));
}
await b.close();
