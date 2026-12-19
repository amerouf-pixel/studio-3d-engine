// Gabarit produit — captures des sections qui suivent le film, sur bureau (1440×900) puis mobile (390×844, DPR 2),
// avec un défilement progressif pour déclencher les animations ; vérifie aussi le débordement horizontal (doit être 0)
// et relève les erreurs de la page.
// Usage (depuis <projet>/tools, site servi en local) : [URL=http://127.0.0.1:4496/] node produit_sections.mjs dossier_sortie
// Sorties : d-<section>.png et m-<section>.png dans dossier_sortie ; dans la console, débordement et erreurs par format.
// Une section absente de la page est simplement sautée.
import { chromium } from 'playwright-core';   // pilote le navigateur installé (chrome.mjs) : aucun navigateur à télécharger
import { cheminChrome } from './chrome.mjs';   // navigateur installé (Chrome, Chromium ou Edge) selon le système
import fs from 'node:fs';
const SITE = process.env.URL || `http://127.0.0.1:${process.env.PORT || 4496}/`;   // adresse du site servi en local
const out = process.argv[2];
if (!out) { console.error('usage : node produit_sections.mjs dossier_sortie'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ executablePath: cheminChrome(), headless: true });
for (const [nom, vp, mob] of [['d', { width: 1440, height: 900 }, false], ['m', { width: 390, height: 844 }, true]]) {
  const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: mob ? 2 : 1, isMobile: mob, hasTouch: mob });
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(SITE, { waitUntil: 'load' });
  await p.waitForTimeout(1500);
  // va jusqu'à la section en 30 petits pas (les animations « une fois » se déclenchent comme pour une personne)
  const cible = async (sel, dy = 0) => {
    const y = await p.evaluate(([s, d]) => { const e = document.querySelector(s); return e ? e.getBoundingClientRect().top + scrollY + d * innerHeight : null; }, [sel, dy]);
    if (y === null) return false;
    const y0 = await p.evaluate(() => scrollY); const n = 30;
    for (let i = 1; i <= n; i++) { await p.evaluate((yy) => window.scrollTo(0, yy), y0 + (y - y0) * i / n); await p.waitForTimeout(25); }
    await p.waitForTimeout(1300); return true;
  };
  const shots = [['#terrain', 0.9, 'terrain1'], ['#terrain', 2.0, 'terrain2'], ['#images', 0, 'images'], ['#comparer', 0, 'comparer'], ['#acheter', 0.35, 'acheter'], ['.pied', -0.5, 'pied']];
  for (const [sel, dy, n] of shots) { if (await cible(sel, dy)) await p.screenshot({ path: `${out}/${nom}-${n}.png` }); }
  // carrousel : image suivante
  if (await cible('#images', 0) && await p.$('.vu__f[data-d="1"]')) {
    await p.click('.vu__f[data-d="1"]'); await p.waitForTimeout(1200); await p.screenshot({ path: `${out}/${nom}-images2.png` });
  }
  const over = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  console.log(nom, 'débordement horizontal', over, 'px | erreurs', errs);
  await ctx.close();
}
await b.close();
