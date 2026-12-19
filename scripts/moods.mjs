// Gabarit marque — captures du héros dans chaque ambiance (?fond=N ; 0 = film de base, les autres = images fixes,
// aucune vidéo) + mesure réelle : capture du fond sans texte, rectangles et couleurs calculées de chaque texte.
// Usage (depuis <projet>/tools, site servi en local) : [ONLY=0] [LISTE=0,20,22] node moods.mjs dossier_sortie [largeur=1440] [hauteur=900] [url=http://127.0.0.1:4599/index.html]
// Sorties : fond-N.png (avec texte), fond-N-sans-texte.png et textes.json dans dossier_sortie, lus par tools/contraste.py
// et tools/planche_moods.py.
import puppeteer from 'puppeteer-core';
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
import fs from 'node:fs';
const [, , out, w = 1440, h = 900, base = 'http://127.0.0.1:4599/index.html'] = process.argv;
fs.mkdirSync(out, { recursive: true });
const b = await puppeteer.launch({ executablePath: cheminChrome(), headless: 'new',
  args: [...argsGPU(), '--enable-gpu', '--ignore-gpu-blocklist', '--hide-scrollbars'] });
const report = {};
const only = process.env.ONLY ? process.env.ONLY.split(',').map(Number) : null; // ex. ONLY=0 pour le film de base
const list = only || (process.env.LISTE ? process.env.LISTE.split(',').map(Number) : [0, 20, 22, 25, 27]);
for (const n of list) {
  const p = await b.newPage();
  await p.setViewport({ width: +w, height: +h, deviceScaleFactor: 1, isMobile: +w < 600, hasTouch: +w < 600 });
  p.on('pageerror', (e) => console.error('pageerror', n, e.message));
  p.on('console', (m) => { if (m.text().startsWith('ambiance')) console.log(n, m.text()); });
  await p.goto(`${base}?fond=${n}&debug${process.env.VERRE ? '&verre=' + process.env.VERRE : ''}`, { waitUntil: 'networkidle0' }); // VERRE=actuel : verre d'origine (le verre noir est le défaut)
  await new Promise((r) => setTimeout(r, 4200)); // entrée du cadre + texte + en-tête terminées
  await p.screenshot({ path: `${out}/fond-${n}.png` });
  const els = await p.evaluate(() => {
    const pin = document.querySelector('[data-copy]');
    const pick = (root, sel, zone) => [...root.querySelectorAll(sel)].flatMap((e) => {
      const cs = getComputedStyle(e);
      return [...e.getClientRects()].filter((r) => r.width > 2 && r.height > 2).map((r) => ({ zone, cls: e.className || e.tagName,
        x: r.left, y: r.top, w: r.width, h: r.height, color: cs.color, size: parseFloat(cs.fontSize) }));
    });
    return [...pick(pin, '.lab, .ln, p, .lnk', 'texte'), ...pick(document.getElementById('hdr'), '.brand, .chap button, .hdr__r .lnk, .hdr__menu', 'entete')];
  });
  // fond « sans texte » : seules les lettres disparaissent (couleur transparente) ; les fonds d'étiquette restent
  await p.addStyleTag({ content: '.band__pin *, .hdr * { color: transparent !important; text-shadow: none !important; } .hdr img, .prog, .lnk::after { visibility: hidden !important; }' });
  await new Promise((r) => setTimeout(r, 300));
  await p.screenshot({ path: `${out}/fond-${n}-sans-texte.png` });
  report[n] = els;
  await p.close();
  console.log('ok', n);
}
fs.writeFileSync(`${out}/textes.json`, JSON.stringify(report));
await b.close();
