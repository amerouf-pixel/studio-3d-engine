// Gabarit produit — enregistre un vrai défilement de toute la page en vidéo (Chrome du système avec carte graphique,
// molette par petits pas, comme une personne).
// Usage (depuis <projet>/tools, site servi en local) : [URL=…] [PAUSE=1400] node produit_enregistre.mjs dossier_sortie [mobile] [px_par_pas=26] [ms_par_pas=33]
// Sorties : une vidéo .webm dans dossier_sortie ; dans la console, hauteur, nombre de pas, durée et erreurs de la page.
import { chromium } from 'playwright-core';   // pilote le navigateur installé (chrome.mjs) : aucun navigateur à télécharger
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
const SITE = process.env.URL || `http://127.0.0.1:${process.env.PORT || 4496}/`;   // adresse du site servi en local
const [out, mob, stepPx = '26', stepMs = '33'] = process.argv.slice(2);
const mobile = mob === 'mobile';
const vp = mobile ? { width: 390, height: 844 } : { width: 1440, height: 900 };
const browser = await chromium.launch({ executablePath: cheminChrome(), headless: true, args: ['--autoplay-policy=no-user-gesture-required', ...argsGPU(), '--enable-gpu-rasterization', '--ignore-gpu-blocklist'] });   // carte graphique : comme un Chrome de bureau réel
const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: mobile ? 2 : 1, isMobile: mobile, hasTouch: mobile,
  recordVideo: { dir: out, size: vp } });   // taille CSS : à 780×1688 la page n'occupait qu'un quart du cadre (DPR non appliqué)
const page = await ctx.newPage();
const errs = []; page.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); }); page.on('pageerror', (e) => errs.push(e.message));
await page.goto(SITE, { waitUntil: 'load', timeout: 60000 });
await page.waitForFunction(() => { const v = document.querySelector('#v'); return !window.FILM || (v && v.readyState >= 2); }, null, { timeout: 60000 });
const revMs = await page.evaluate(() => ((window.__film && window.__film.REV_DUREE) || 0) * 1000).catch(() => 0);
await page.waitForTimeout(Math.max(3600, revMs + 1400));   // entrée : nom au trait, puis la révélation qui se joue seule
const H = await page.evaluate(() => document.documentElement.scrollHeight - innerHeight);
await page.mouse.move(vp.width / 2, vp.height / 2);
const t0 = Date.now(); let n = 0;
while (true) {
  const y = await page.evaluate(() => scrollY);
  if (y >= H - 2) break;
  // comme une personne : on lâche la molette pendant une transition jouée, puis on reprend après un temps
  if (await page.evaluate(() => window.__produit && window.__produit.verrou)) {
    await page.waitForFunction(() => !window.__produit.verrou, null, { timeout: 15000 }).catch(() => {});
    await page.waitForTimeout(+(process.env.PAUSE || 1400));
    continue;
  }
  await page.mouse.wheel(0, +stepPx); n++;
  await page.waitForTimeout(+stepMs);
  if (Date.now() - t0 > 120000) break;
}
await page.waitForTimeout(2500);
await ctx.close(); await browser.close();
console.log(JSON.stringify({ hauteur: H, pas: n, duree_s: Math.round((Date.now() - t0) / 1000), erreurs: errs }));
