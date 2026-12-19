// Gabarit produit — captures de la page : entrée, chaque chapitre du film, transition finale (chiffres puis départ),
// « Sur le terrain » (4 étapes) et chaque section qui suit, sur bureau (1440×900) ou mobile (390×844, DPR 2).
// Usage (depuis <projet>/tools, site servi en local) : [URL=http://127.0.0.1:4496/] [Q=?param] node produit_captures.mjs dossier_sortie [mobile]
// Entrée : la page (crochets de test window.__film, __yDe, __sAtP de site.js). Sorties : NN-nom.png dans dossier_sortie ;
// dans la console, les erreurs de la page (JSON).
import puppeteer from 'puppeteer-core';
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
import fs from 'node:fs';
const SITE = process.env.URL || `http://127.0.0.1:${process.env.PORT || 4496}/`;   // adresse du site servi en local
const [, , out, mob] = process.argv;
if (!out) { console.error('usage : node produit_captures.mjs dossier_sortie [mobile]'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
const mobile = mob === 'mobile';
const b = await puppeteer.launch({ executablePath: cheminChrome(), headless: 'new', args: [...argsGPU(), '--autoplay-policy=no-user-gesture-required'] });
const p = await b.newPage();
const errs = [];
p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
await p.setViewport(mobile ? { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true } : { width: 1440, height: 900, deviceScaleFactor: 1 });
await p.goto(SITE + (process.env.Q || ''), { waitUntil: 'load', timeout: 60000 });
await p.waitForFunction(() => !window.FILM || (document.querySelector('#v').readyState >= 2), { timeout: 60000 }).catch(() => errs.push('vidéo pas prête'));
const revMs = await p.evaluate(() => ((window.__film && window.__film.REV_DUREE) || 0) * 1000);   // la révélation se joue seule au chargement
await new Promise((r) => setTimeout(r, Math.max(3200, revMs + 1400)));
await p.screenshot({ path: `${out}/00-entree.png` });
const f = await p.evaluate(() => window.__film);
const aller = (s) => p.evaluate((s) => scrollTo({ top: window.__yDe(s), behavior: 'instant' }), s);
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));
// chapitres du film : noms tirés du menu #chap (« 01 Replié » → 01-replie), un peu après le début de chaque plan
const noms = await p.evaluate(() => [...document.querySelectorAll('#chap a')].map((a, i) =>
  String(i + 1).padStart(2, '0') + '-' + a.textContent.replace(/^\s*\d+/, '').trim().toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-')));
const pos = [];
for (let i = 0; i < f.NK - 1; i++) pos.push([noms[i] || `0${i + 1}-plan`, await p.evaluate((q) => window.__sAtP(q), (f.VIDEO ? 0.85 : 1.1) + i)]);
pos.push([noms[f.NK - 1] || `0${f.NK}-fin`, f.FIN - 0.02]);   // dernière image du film (vue du dessus)
for (const [n, s] of pos) { await aller(s); await attendre(1500); await p.screenshot({ path: `${out}/${n}.png` }); }
// transition finale pilotée par le défilement : milieu de la pause (chiffres affichés), puis le départ
await aller((f.P1 + f.P2) / 2); await attendre(3000);
await p.screenshot({ path: `${out}/20-chiffres.png` });
await aller(f.P2 + 0.45 * (f.PE - f.P2)); await attendre(1000);
await p.screenshot({ path: `${out}/21-depart.png` });
// « Sur le terrain » : la section est pilotée par la position réelle (prog = 0 → 1 sur la section)
const terrain = [['22-terrain-1', 0.2], ['23-terrain-2', 0.45], ['24-terrain-3', 0.7], ['25-terrain-4', 0.9]];
for (const [n, prog] of terrain) {
  const ok = await p.evaluate((prog) => { const t = document.querySelector('#terrain'); if (!t) return false;
    scrollTo({ top: t.offsetTop + prog * (t.offsetHeight - innerHeight), behavior: 'instant' }); return true; }, prog);
  if (!ok) break;
  await attendre(1600); await p.screenshot({ path: `${out}/${n}.png` });
}
// sections suivantes (décalage : la section #chiffres commence sous la dernière photo, titre 30vh plus bas)
// toutes les sections présentes après « Sur le terrain », dans l'ordre de la page (une section retirée ou ajoutée est suivie d'elle-même)
const ids = await p.evaluate(() => [...document.querySelectorAll('section[id]')].map((s) => s.id).filter((id) => !['film', 'terrain'].includes(id)));
const sections = ids.map((id, i) => [`${30 + i}-${id}`, `#${id}`]);
for (const [n, sel] of sections) {
  const ok = await p.evaluate((sel) => { const el = document.querySelector(sel); if (!el) return false;
    scrollTo({ top: el.offsetTop + (sel === '#chiffres' ? innerHeight * 0.3 - 110 : sel === '#finitions' ? 40 : 0), behavior: 'instant' }); return true; }, sel);
  if (!ok) continue;
  await attendre(1600); await p.screenshot({ path: `${out}/${n}.png` });
}
await p.evaluate(() => scrollTo({ top: document.documentElement.scrollHeight, behavior: 'instant' }));
await attendre(1200); await p.screenshot({ path: `${out}/35-pied.png` });
console.log(JSON.stringify({ erreurs: errs }));
await b.close();
