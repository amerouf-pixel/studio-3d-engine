// Gabarit produit — compte les calques composités de Chrome (avec carte graphique, écran haute densité simulé (DPR 2)) à plusieurs
// moments de la fin du film : vue du dessus, chiffres, départ, montée, photos, carrousel. Trop de calques = mémoire
// graphique saturée = morceaux d'image qui disparaissent. Repère : moins d'une dizaine de calques au moment critique.
// Usage (depuis <projet>/tools, site servi en local) : [URL=http://127.0.0.1:4496/] node produit_calques.mjs
// Entrée : la page (crochets de test window.__film, __yDe, __seForce de site.js). Sortie : un tableau dans la console.
import { chromium } from 'playwright-core';   // pilote le navigateur installé (chrome.mjs) : aucun navigateur à télécharger
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
const SITE = process.env.URL || `http://127.0.0.1:${process.env.PORT || 4496}/`;   // adresse du site servi en local
const b = await chromium.launch({ executablePath: cheminChrome(), headless: true, args: [...argsGPU(), '--enable-gpu-rasterization', '--ignore-gpu-blocklist'] });
const ctx = await b.newContext({ viewport: { width: 1512, height: 800 }, deviceScaleFactor: 2 });
const p = await ctx.newPage();
await p.goto(SITE, { waitUntil: 'load' });
await p.waitForFunction(() => !window.FILM || document.querySelector('#v').readyState >= 2, null, { timeout: 60000 });   // mode vidéo : attendre le film
const cdp = await ctx.newCDPSession(p);
await cdp.send('DOM.enable'); await cdp.send('LayerTree.enable');
let couches = [];
cdp.on('LayerTree.layerTreeDidChange', (e) => { if (e.layers) couches = e.layers; });
const F = await p.evaluate(() => window.__film);
for (const [nom, s, se] of [['vue du dessus', F.FIN + 0.2, null], ['chiffres', F.P1 + 0.3, null], ['départ', F.P2 + 0.4, F.SB + 0.5], ['montée', F.P2 + 1.0, F.SB + 1.3], ['photos', F.D + 1.0, null], ['filmé avec', null, null]]) {
  if (nom === 'filmé avec') { const ok = await p.evaluate(() => { const s = document.querySelector('#images'); if (!s) return false; window.scrollTo(0, s.offsetTop); return true; }); if (!ok) continue; }   // section absente : on passe
  else await p.evaluate((y) => window.scrollTo(0, y), await p.evaluate((x) => window.__yDe(x), s));
  await p.evaluate((x) => { if (x === null) delete window.__seForce; else window.__seForce = x; }, se);
  await p.waitForTimeout(1800);
  const vis = couches.filter((l) => l.drawsContent);
  const px = vis.reduce((a, l) => a + l.width * l.height, 0) * 4;   // DPR 2 → ×4 pixels
  const gros = vis.sort((a, c) => c.width * c.height - a.width * a.height).slice(0, 5);
  const noms = [];
  for (const l of gros) {
    let n = '?';
    if (l.backendNodeId) { try { const d = await cdp.send('DOM.describeNode', { backendNodeId: l.backendNodeId }); const nd = d.node; const at = nd.attributes || []; const id = at[at.indexOf('id') + 1]; const cl = at[at.indexOf('class') + 1]; n = nd.nodeName.toLowerCase() + (at.includes('id') ? '#' + id : '') + (at.includes('class') ? '.' + cl.split(' ')[0] : ''); } catch (e) { n = 'x'; } }
    noms.push(`${n} ${Math.round(l.width)}×${Math.round(l.height)}`);
  }
  console.log(`${nom.padEnd(14)} calques ${String(vis.length).padStart(3)} | ${noms.join(' ; ')}`);
}
await b.close();
