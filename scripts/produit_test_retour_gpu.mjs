// Gabarit produit — reproduit un défaut typique : Chrome avec carte graphique, écran haute densité simulé (DPR 2),
// saut à « Comparer » par le menu, puis remontée franche au pavé tactile jusqu'au film, petits allers-retours.
// Sans carte graphique, ces défauts (bandes noires, lettres manquantes) ne se voient pas : garder les options GPU.
// Usage (depuis <projet>/tools, site servi en local) : [URL=http://127.0.0.1:4496/] node produit_test_retour_gpu.mjs dossier_sortie
// Sorties : une vidéo .webm dans dossier_sortie ; dans la console, le plus grand saut de la progression Se et les erreurs.
import { chromium } from 'playwright-core';   // pilote le navigateur installé (chrome.mjs) : aucun navigateur à télécharger
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
const SITE = process.env.URL || `http://127.0.0.1:${process.env.PORT || 4496}/`;   // adresse du site servi en local
const out = process.argv[2];
const vp = { width: 1512, height: 800 };
const b = await chromium.launch({ executablePath: cheminChrome(), headless: true, args: [...argsGPU(), '--enable-gpu-rasterization', '--ignore-gpu-blocklist'] });
const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 2, recordVideo: { dir: out, size: vp } });
const p = await ctx.newPage();
const errs = []; p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(SITE, { waitUntil: 'load' });
await p.waitForFunction(() => !window.FILM || document.querySelector('#v').readyState >= 2, null, { timeout: 60000 });   // mode vidéo : attendre le film
await p.waitForTimeout(2500);
// saut d'ancre comme un visiteur : le dernier lien du menu qui vise une section présente (la page peut ne pas avoir #comparer)
const lien = await p.evaluate(() => { const a = [...document.querySelectorAll('.gnav__liens a[href^="#"]')].filter((x) => document.querySelector(x.getAttribute('href'))); return a.length ? a[a.length - 1].getAttribute('href') : null; });
if (lien) await p.click(`.gnav__liens a[href="${lien}"]`); else console.log('aucun lien de menu vers une section : saut d\'ancre ignoré');
await p.waitForTimeout(2000);
await p.evaluate(() => { const s = document.querySelector('#chiffres') || document.querySelector('#terrain ~ section[id]'); if (s) window.scrollTo(0, s.offsetTop + innerHeight * 0.6); });   // juste sous les photos de « Sur le terrain » (ou la 1re section qui suit)
await p.waitForTimeout(2000);
await p.evaluate(() => { window.__log = []; const t0 = performance.now(); const f = () => { const d = window.__produit; window.__log.push([performance.now() - t0, scrollY, d.S, d.Se]); requestAnimationFrame(f); }; requestAnimationFrame(f); });
await p.mouse.move(700, 400);
const wheel = async (dy, ms) => { const t = Date.now(); while (Date.now() - t < ms) { await p.mouse.wheel(0, dy); await p.waitForTimeout(16); } };
await wheel(-90, 7000);      // remonte (comme un pavé tactile franc)
await wheel(60, 2000);       // redescend un peu
await wheel(-90, 6000);      // remonte encore
await p.waitForTimeout(1500);
const L = await p.evaluate(() => window.__log);
await ctx.close(); await b.close();
let saut = 0; for (let i = 1; i < L.length; i++) saut = Math.max(saut, Math.abs(L[i][3] - L[i - 1][3]));
console.log(JSON.stringify({ images: L.length, sautSeMax: +saut.toFixed(3), erreurs: errs }));
