// Gabarit marque — contrôle de l'entrée : captures à des instants donnés après le chargement (cadre qui s'ouvre, texte,
// en-tête en fondu), plus l'opacité et la position de l'en-tête à chaque instant (il ne doit jamais bouger verticalement).
// Usage (depuis <projet>/tools, site servi en local) : node entree.mjs dossier_sortie [url=http://127.0.0.1:4599/index.html]
// Sorties : captures PNG dans dossier_sortie ; relevé de l'en-tête dans la console.
import puppeteer from 'puppeteer-core';
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
import fs from 'node:fs';
const [, , out, url = 'http://127.0.0.1:4599/index.html'] = process.argv;
fs.mkdirSync(out, { recursive: true });
const b = await puppeteer.launch({ executablePath: cheminChrome(), headless: 'new',
  args: [...argsGPU(), '--enable-gpu', '--ignore-gpu-blocklist', '--hide-scrollbars'] });
const p = await b.newPage();
await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1 });
p.on('pageerror', (e) => console.error('pageerror:', e.message));
const t0 = Date.now();
await p.goto(url, { waitUntil: 'domcontentloaded' });
const shots = (process.env.T || "300,900,1300,1600,2000,2400").split(",").map(Number);
for (const t of shots) {
  const wait = t - (Date.now() - t0); if (wait > 0) await new Promise((r) => setTimeout(r, wait));
  const st = await p.evaluate(() => { const h = document.getElementById('hdr'), cs = getComputedStyle(h);
    return { op: cs.opacity, vis: cs.visibility, top: h.getBoundingClientRect().top, clip: getComputedStyle(document.querySelector('.film__stage')).clipPath }; });
  await p.screenshot({ path: `${out}/t${t}.png` });
  console.log(t, JSON.stringify(st));
}
await b.close();
