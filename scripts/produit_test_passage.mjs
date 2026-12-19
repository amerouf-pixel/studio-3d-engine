// Gabarit produit — filme le passage « départ du produit → première photo de Sur le terrain » en avançant doucement à la molette
// (Chrome avec carte graphique, écran haute densité simulé (DPR 2)), pour le regarder image par image.
// Usage (depuis <projet>/tools, site servi en local) : [URL=http://127.0.0.1:4496/] node produit_test_passage.mjs dossier_sortie
// Sortie : une vidéo .webm dans dossier_sortie.
import { chromium } from 'playwright-core';   // pilote le navigateur installé (chrome.mjs) : aucun navigateur à télécharger
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
const SITE = process.env.URL || `http://127.0.0.1:${process.env.PORT || 4496}/`;   // adresse du site servi en local
const out = process.argv[2];
const vp = { width: 1512, height: 800 };
const b = await chromium.launch({ executablePath: cheminChrome(), headless: true, args: [...argsGPU(), '--enable-gpu-rasterization', '--ignore-gpu-blocklist'] });
const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 2, recordVideo: { dir: out, size: vp } });
const p = await ctx.newPage();
await p.goto(SITE, { waitUntil: 'load' });
await p.waitForFunction(() => !window.FILM || document.querySelector('#v').readyState >= 2, null, { timeout: 60000 });   // mode vidéo : attendre le film
await p.evaluate(() => window.scrollTo(0, window.__yDe(window.__film.P2 - 0.1)));
await p.waitForTimeout(3000);
await p.mouse.move(700, 400);
const t = Date.now(); while (Date.now() - t < 11000) { await p.mouse.wheel(0, 18); await p.waitForTimeout(16); }
await p.waitForTimeout(800);
await ctx.close(); await b.close();
