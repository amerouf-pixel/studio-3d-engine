// Gabarit produit — fin du film au vrai défilement : relève l'état de la transition à chaque image (requestAnimationFrame)
// et signale les défauts : saut de la progression Se, « deux produits » (le détouré recule alors que le studio est encore
// visible), section suivante qui monte avant la fin de la transition, produit sans ses pièces tournantes ni disques.
// Modes : continu (pavé tactile régulier), lent, coup (grands coups de molette), retour (remontée), arret (arrêts en route).
// Usage (depuis <projet>/tools, site servi en local) : [URL=http://127.0.0.1:4496/] node produit_test_fin.mjs [continu|coup|lent|retour|arret] [mobile]
// Entrée : la page (crochets window.__film, __produit, __yDe de site.js). Sortie : un relevé toutes les 0,5 s et la liste des défauts.
import { chromium } from 'playwright-core';   // pilote le navigateur installé (chrome.mjs) : aucun navigateur à télécharger
import { cheminChrome } from './chrome.mjs';   // navigateur installé (Chrome, Chromium ou Edge) selon le système
const SITE = process.env.URL || `http://127.0.0.1:${process.env.PORT || 4496}/`;   // adresse du site servi en local
const [mode = 'continu', mob] = process.argv.slice(2);
const mobile = mob === 'mobile';
const vp = mobile ? { width: 390, height: 844 } : { width: 1440, height: 900 };
const b = await chromium.launch({ executablePath: cheminChrome(), headless: true });
const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: mobile, hasTouch: mobile });
const p = await ctx.newPage();
const errs = []; p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(SITE, { waitUntil: 'load' });
await p.waitForFunction(() => !window.FILM || document.querySelector('#v').readyState >= 2, null, { timeout: 60000 });   // mode vidéo : attendre le film
const F = await p.evaluate(() => window.__film);
const aller = async (s) => { await p.evaluate((y) => { window.scrollTo(0, y); }, await p.evaluate((s) => window.__yDe(s), s)); await p.waitForTimeout(1600); };
await aller(mode === 'retour' ? F.D + 0.5 : F.FIN - 0.6);
await p.evaluate(() => {
  window.__log = []; const t0 = performance.now();
  const q = (s) => document.querySelector(s);
  // élément absent (variante sans pièces tournantes, sans #netB…) = 0 : le relevé ne s'arrête pas
  const op = (s, def = 0) => { const e = q(s); if (!e) return 0; const o = e.style.opacity; return o === '' ? def : +o || 0; };
  const f = () => {
    const d = window.__produit, suite = q('#chiffres'), pf = suite ? suite.getBoundingClientRect().top : 1e9;   // section qui suit la transition
    const sc = +(/scale\(([\d.]+)\)/.exec(q('#net').style.transform) || [0, 1])[1];
    window.__log.push({ t: performance.now() - t0, y: scrollY, S: d.S, Se: d.Se, v: d.verrou, cadre: op('#cadre', 1),
      a: op('#netA'), nb: op('#netB'), sc, env: op('#depart', 1),
      mot: [...q('#mot').children].reduce((m, l) => Math.max(m, +l.style.opacity || 0), 0), ch: op('#chiffresFilm .chiffre'),
      piece: op('.piece'), disque: op('.disque'), pf });
    requestAnimationFrame(f);
  };
  requestAnimationFrame(f);
});
await p.mouse.move(vp.width / 2, vp.height / 2);
const wheel = async (dy, n, ms) => { for (let i = 0; i < n; i++) { await p.mouse.wheel(0, dy); await p.waitForTimeout(ms); } };
if (mode === 'continu') await wheel(20, 420, 16);           // pavé tactile régulier ≈ 1,2 écran/s
else if (mode === 'lent') await wheel(8, 900, 16);
else if (mode === 'coup') { await wheel(400, 8, 20); await p.waitForTimeout(3500); await wheel(30, 160, 16); }
else if (mode === 'retour') await wheel(-20, 420, 16);
else if (mode === 'arret') { await wheel(20, 150, 16); await p.waitForTimeout(2500); await wheel(20, 60, 16); await p.waitForTimeout(2500); await wheel(20, 200, 16); }
await p.waitForTimeout(2500);
const L = await p.evaluate(() => window.__log);
await b.close();
// analyse
const def = [];
let maxDSe = 0, figeMax = 0, lastY = L[0].y, figeT0 = L[0].t;
for (let i = 1; i < L.length; i++) {
  const a = L[i - 1], c = L[i];
  const dSe = Math.abs(c.Se - a.Se); if (dSe > maxDSe && c.S < F.D) maxDSe = dSe;
  if (dSe > 0.15 && c.y <= 0 + 1e9) def.push(`${(c.t / 1000).toFixed(2)} s : saut de Se ${a.Se.toFixed(2)} → ${c.Se.toFixed(2)}`);
  if (c.sc < a.sc - 1e-4 && c.cadre > 0.02 && c.Se < F.SB) def.push(`${(c.t / 1000).toFixed(2)} s : le détouré recule alors que le studio est encore visible (${c.cadre.toFixed(2)}) → 2 produits`);
  if (c.pf + vp.height * 0.3 < vp.height * 0.97 && c.pf > -vp.height && c.Se < F.SEND - 0.05 && c.env > 0.05 && c.Se > F.FIN + 0.01) def.push(`${(c.t / 1000).toFixed(2)} s : la section suivante monte alors que la transition n'est pas finie (Se ${c.Se.toFixed(2)})`);
  if (c.a < 0.02 && c.piece < 0.02 && c.disque < 0.02 && c.nb > 0.5 && c.env > 0.5 && c.Se > F.FIN + 0.75 && c.Se < F.SEND - 0.4) def.push(`${(c.t / 1000).toFixed(2)} s : produit sans ses pièces tournantes ni disques`);
}
const uniq = [...new Set(def.map((d) => d.replace(/^[\d.]+ s : /, '')))];
const pick = (t) => { const r = L.reduce((m, x) => (Math.abs(x.t - t) < Math.abs(m.t - t) ? x : m), L[0]); return r; };
console.log(`mode ${mode}${mobile ? ' mobile' : ''} | ${L.length} images en ${(L.at(-1).t / 1000).toFixed(1)} s | saut max de Se par image ${maxDSe.toFixed(3)} | erreurs ${errs.length}`);
for (let t = 0; t <= L.at(-1).t; t += 500) { const r = pick(t); console.log(`${(t / 1000).toFixed(1).padStart(5)} S ${r.S.toFixed(2)} Se ${r.Se.toFixed(2)} studio ${r.cadre.toFixed(2)} détouré ${Math.max(r.a, r.nb).toFixed(2)} éch ${r.sc.toFixed(2)} mot ${r.mot.toFixed(2)} chiffres ${r.ch.toFixed(2)} pièce ${r.piece.toFixed(2)} disque ${r.disque.toFixed(2)} départ ${r.env.toFixed(2)} pf ${Math.round(r.pf)}${r.v ? ' GARDE' : ''}`); }
console.log(uniq.length ? 'DÉFAUTS :\n- ' + uniq.slice(0, 12).join('\n- ') + `\n(${def.length} images en défaut)` : 'aucun défaut détecté');
if (errs.length) console.log(errs);
