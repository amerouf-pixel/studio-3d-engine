// Gabarit produit — filme la section « Sur le terrain » (photos qui montent par le bas, un mot par étape) au
// défilement régulier, pour la regarder image par image.
// Usage (depuis <projet>/tools, site servi en local) : [URL=http://127.0.0.1:4496/] [DUREE=15000] node produit_video_terrain.mjs dossier_sortie [mobile]
// Sortie : une vidéo .webm dans dossier_sortie (bureau 1440×900, ou 390×844 avec « mobile »).
import { chromium } from 'playwright-core';   // pilote le navigateur installé (chrome.mjs) : aucun navigateur à télécharger
import { cheminChrome } from './chrome.mjs';   // navigateur installé (Chrome, Chromium ou Edge) selon le système
const SITE = process.env.URL || `http://127.0.0.1:${process.env.PORT || 4496}/`;   // adresse du site servi en local
const [out, mob] = process.argv.slice(2);
if (!out) { console.error('usage : node produit_video_terrain.mjs dossier_sortie [mobile]'); process.exit(1); }
const mobile = mob === 'mobile';
const vp = mobile ? { width: 390, height: 844 } : { width: 1440, height: 900 };
const b = await chromium.launch({ executablePath: cheminChrome(), headless: true });
const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: mobile, hasTouch: mobile, recordVideo: { dir: out, size: vp } });
const p = await ctx.newPage();
await p.goto(SITE, { waitUntil: 'load' });
await p.waitForTimeout(1500);
await p.evaluate(() => window.scrollTo(0, document.querySelector('#terrain').offsetTop - innerHeight * 0.2));
await p.waitForTimeout(2500);
await p.mouse.move(vp.width / 2, vp.height / 2);
const t0 = Date.now();
while (Date.now() - t0 < +(process.env.DUREE || 15000)) { await p.mouse.wheel(0, 24); await p.waitForTimeout(16); }
await p.waitForTimeout(800);
await ctx.close(); await b.close();
