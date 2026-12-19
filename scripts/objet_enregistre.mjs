// Branche objet/scène — enregistre un défilement réel de toute la page en vidéo (Chrome du système, 1440×900) :
// molette par petits pas, comme une personne. La page doit avoir un film #v (attend qu'il soit chargé).
// Usage : node objet_enregistre.mjs URL dossier_sortie [px_par_pas=90] [ms_par_pas=40]
// Sorties : une vidéo .webm dans dossier_sortie ; dans la console, la hauteur de la page et le nombre d'erreurs.
import { chromium } from 'playwright-core';   // pilote le navigateur installé (chrome.mjs) : aucun navigateur à télécharger
import { cheminChrome } from './chrome.mjs';   // navigateur installé (Chrome, Chromium ou Edge) selon le système
const [url, out, stepPx = '90', stepMs = '40'] = process.argv.slice(2);
const browser = await chromium.launch({ executablePath: cheminChrome(), headless: true, args: ['--autoplay-policy=no-user-gesture-required'] });
const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, recordVideo: { dir: out, size: { width: 1440, height: 900 } } });
const page = await ctx.newPage();
const errs = [];
page.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });   // écouté AVANT le chargement
await page.goto(url, { waitUntil: 'load', timeout: 60000 });
await page.waitForFunction(() => { const v = document.querySelector('#v'); return v && v.readyState >= 2; }, null, { timeout: 30000 });
await page.waitForTimeout(1500);
const H = await page.evaluate(() => document.documentElement.scrollHeight - innerHeight);
await page.mouse.move(720, 450);
let y = 0;
while (y < H) { await page.mouse.wheel(0, +stepPx); y += +stepPx; await page.waitForTimeout(+stepMs); }
await page.waitForTimeout(2500);
await ctx.close(); await browser.close();
console.log('hauteur', H, 'erreurs', errs.length);
