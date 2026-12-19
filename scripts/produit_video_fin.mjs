// Gabarit produit — filme la fin du film (vue du dessus → transition → section suivante) au défilement régulier.
// Usage (depuis <projet>/tools, site servi en local) : [URL=…] [DUREE=14000] node produit_video_fin.mjs dossier_sortie [mobile]
// Sortie : une vidéo .webm dans dossier_sortie (bureau 1440×900, ou 390×844 avec « mobile »).
import { chromium } from 'playwright-core';   // pilote le navigateur installé (chrome.mjs) : aucun navigateur à télécharger
import { cheminChrome } from './chrome.mjs';   // navigateur installé (Chrome, Chromium ou Edge) selon le système
const SITE = process.env.URL || `http://127.0.0.1:${process.env.PORT || 4496}/`;   // adresse du site servi en local
const [out, mob] = process.argv.slice(2);
const mobile = mob === 'mobile';
const vp = mobile ? { width: 390, height: 844 } : { width: 1440, height: 900 };
const b = await chromium.launch({ executablePath: cheminChrome(), headless: true });
const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: mobile, hasTouch: mobile, recordVideo: { dir: out, size: vp } });
const p = await ctx.newPage();
await p.goto(SITE, { waitUntil: 'load' });
await p.waitForFunction(() => !window.FILM || document.querySelector('#v').readyState >= 2, null, { timeout: 60000 });   // mode vidéo : attendre le film
await p.evaluate(() => window.scrollTo(0, window.__yDe(window.__film.FIN - 0.5)));
await p.waitForTimeout(2500);
await p.mouse.move(vp.width / 2, vp.height / 2);
const t0 = Date.now();
while (Date.now() - t0 < +(process.env.DUREE || 14000)) { await p.mouse.wheel(0, 22); await p.waitForTimeout(16); }
await p.waitForTimeout(1200);
await ctx.close(); await b.close();
