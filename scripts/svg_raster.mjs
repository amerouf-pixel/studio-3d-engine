// Rastérise un logo SVG en PNG haute définition (fond transparent) via Chrome, pour passer ensuite par logo_vectorise.py.
// Usage (depuis <projet>/tools) : node svg_raster.mjs ../sources/ref/logo.svg ../sources/ref/logo-raster.png [hauteur_px=2400]
// Sortie : un PNG transparent avec 40 px de marge.
// Pour un PDF ou un EPS : l'ouvrir dans Aperçu (macOS), Inkscape ou Illustrator et l'exporter en PNG 2400 px de haut, fond transparent.
import puppeteer from 'puppeteer-core';
import { cheminChrome } from './chrome.mjs';   // navigateur installé (Chrome, Chromium ou Edge) selon le système
import fs from 'node:fs';
const [, , src, out, hpx = 2400] = process.argv;
const svg = fs.readFileSync(src, 'utf8');
const b = await puppeteer.launch({ executablePath: cheminChrome(), headless: 'new' });
const p = await b.newPage();
await p.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
const box = await p.evaluate((h) => {
  const s = document.querySelector('svg');
  const vb = s.viewBox && s.viewBox.baseVal && s.viewBox.baseVal.width ? s.viewBox.baseVal : s.getBBox();
  const w = Math.round(h * vb.width / vb.height);
  s.setAttribute('width', w); s.setAttribute('height', h); s.style.display = 'block';
  return { w, h };
}, +hpx);
await p.setViewport({ width: box.w + 80, height: box.h + 80 });
await p.evaluate(() => { document.body.style.padding = '40px'; });
const el = await p.$('body');
await el.screenshot({ path: out, omitBackground: true });
await b.close();
console.log('ok', out, box.w + 80, '×', box.h + 80);
