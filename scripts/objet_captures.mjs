// Branche objet/scène — captures aux positions voulues du film (bureau ou mobile), Chrome du système, vidéo chargée.
// Usage : node objet_captures.mjs URL dossier_sortie D [mobile] s1 s2 s3 ...
//   D = nombre d'écrans de défilement du film (constante D de site.js) ; s = position en écrans (ex. 3.4 9.8 12.4)
//   « mobile » = 390×844, DPR 2, tactile. Ajoute une capture de la section #essai si la page en a une.
// Sorties : d_<s>.png (ou m_<s>.png) dans dossier_sortie. La page doit avoir un film #v (attend qu'il soit chargé).
// Contrôles à faire sur ces captures : cadrage (le sujet respire, ≈ 60 % de la largeur en bureau), aucun texte qui
// chevauche le sujet ou le menu, légendes lisibles, relais vidéo → détouré sans saut (comparer s juste avant/après FIN).
import { chromium } from 'playwright-core';   // pilote le navigateur installé (chrome.mjs) : aucun navigateur à télécharger
import { cheminChrome } from './chrome.mjs';   // navigateur installé (Chrome, Chromium ou Edge) selon le système
const [url, out, Dstr, ...rest] = process.argv.slice(2);
const mobile = rest[0] === 'mobile'; const pts = (mobile ? rest.slice(1) : rest).map(Number); const D = +Dstr;
const b = await chromium.launch({ executablePath: cheminChrome(), headless: true });
const p = await b.newPage(mobile ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true } : { viewport: { width: 1440, height: 900 } });
await p.goto(url, { waitUntil: 'load' });
await p.waitForFunction(() => { const v = document.querySelector('#v'); return v && v.readyState >= 2; }, null, { timeout: 60000 });
for (const s of pts) {
  await p.evaluate(([s, D]) => { const f = document.querySelector('#film'); window.scrollTo(0, (s / D) * (f.offsetHeight - innerHeight)); }, [s, D]);
  await p.waitForTimeout(2200);
  await p.screenshot({ path: `${out}/${mobile ? 'm' : 'd'}_${s}.png` });
}
await p.evaluate(() => { const e = document.querySelector('#essai'); if (e) window.scrollTo(0, e.offsetTop); });
await p.waitForTimeout(1500); await p.screenshot({ path: `${out}/${mobile ? 'm' : 'd'}_essai.png` });
await b.close();
