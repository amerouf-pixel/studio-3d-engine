// Capture pleine page d'une page du projet servi en local (planches, maquettes, pages de contrôle).
// Usage (depuis <projet>/tools) : [URL=http://127.0.0.1:4496/] node produit_page_shot.mjs <chemin depuis la racine du projet> <sortie.png> [largeur=1600] [dpr=1]
// Sortie : sortie.png (page entière).
import puppeteer from 'puppeteer-core';
import { cheminChrome } from './chrome.mjs';   // navigateur installé (Chrome, Chromium ou Edge) selon le système
const SITE = process.env.URL || `http://127.0.0.1:${process.env.PORT || 4496}/`;   // adresse du site servi en local
const [, , pth, out, w = '1600', dpr = '1'] = process.argv;
const b = await puppeteer.launch({ executablePath: cheminChrome(), headless: 'new' });
const p = await b.newPage();
p.on('pageerror', (e) => console.error('pageerror', e.message));
await p.setViewport({ width: +w, height: 900, deviceScaleFactor: +dpr });
await p.goto(SITE + pth, { waitUntil: 'networkidle0' });
await p.evaluate(() => document.fonts.ready);
await p.screenshot({ path: out, fullPage: true });
await b.close();
console.log('ok', out);
