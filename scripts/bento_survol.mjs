// Gabarit marque — capture de la grille de projets de index.html : état normal (noir et blanc) puis survol de la
// grande case (la couleur revient).
// Usage (depuis <projet>/tools, site servi en local) : node bento_survol.mjs [dossier_sortie=../work/exp-check] [url=http://127.0.0.1:4599/index.html]
// Sorties : bento-nb.png et bento-survol.png dans dossier_sortie.
import puppeteer from 'puppeteer-core';
import { cheminChrome } from './chrome.mjs';   // navigateur installé (Chrome, Chromium ou Edge) selon le système
const [, , out = '../work/exp-check', url = 'http://127.0.0.1:4599/index.html'] = process.argv;
const b = await puppeteer.launch({ executablePath: cheminChrome(), headless: 'new' });
const p = await b.newPage(); await p.setViewport({ width: 1440, height: 900 });
await p.goto(url, { waitUntil: 'networkidle0' });
await p.evaluate(() => { const e = document.querySelector('.bento'); scrollTo(0, e.getBoundingClientRect().top + scrollY - 40); });
await new Promise((r) => setTimeout(r, 1500));
await p.screenshot({ path: `${out}/bento-nb.png` });
await p.hover('.bento__i--a'); await new Promise((r) => setTimeout(r, 1200));
await p.screenshot({ path: `${out}/bento-survol.png` });
await b.close(); console.log('ok');
