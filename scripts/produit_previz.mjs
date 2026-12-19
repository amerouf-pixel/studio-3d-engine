// Gabarit produit — rend des vues de la maquette 3D du produit (work/previz/<maquette>.html ; modèle à copier et adapter :
// scripts/exemple-maquette/maquette3d.html) en PNG via le Chrome du système (WebGL) : planche de design, prévisualisation des
// plans du film, guides de géométrie et masques exacts pour les images clés.
// Usage (depuis <projet>/tools, projet servi en local) : [PORT=4496] [PAGE=work/previz/maquette3d.html] node produit_previz.mjs vues.json dossier_sortie
// vues.json = [{ name, w, h, yaw, pitch, dist, target, fov, fold, mode, ortho, finish, stagger, exposure, floor }, …]
// Écrit aussi <sortie>/_proj.json : pour chaque vue, la projection des points demandés dans `pts` (cotes, mesures).
import puppeteer from 'puppeteer-core';
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
import fs from 'node:fs';
import path from 'node:path';
const [, , viewsFile, outDir] = process.argv;
const views = JSON.parse(fs.readFileSync(viewsFile, 'utf8'));
fs.mkdirSync(outDir, { recursive: true });
const port = process.env.PORT || 4496;
const browser = await puppeteer.launch({
  executablePath: cheminChrome(),
  headless: 'new', args: [...argsGPU(), '--enable-gpu', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'],
});
const page = await browser.newPage();
page.on('console', (m) => { if (m.type() === 'error') console.error('page:', m.text()); });
page.on('pageerror', (e) => console.error('pageerror:', e.message));
await page.setViewport({ width: 400, height: 300 });
await page.goto(`http://127.0.0.1:${port}/${process.env.PAGE || 'work/previz/maquette3d.html'}`, { waitUntil: 'networkidle0' });
await page.waitForFunction('window.ready === true', { timeout: 30000 });
const proj = {};
for (const v of views) {
  const url = await page.evaluate((v) => window.renderView(v), v);
  fs.writeFileSync(path.join(outDir, v.name + '.png'), Buffer.from(url.split(',')[1], 'base64'));
  if (v.pts) proj[v.name] = await page.evaluate((p) => window.project(p), v.pts);
  console.log('ok', v.name);
}
if (Object.keys(proj).length) fs.writeFileSync(path.join(outDir, '_proj.json'), JSON.stringify(proj, null, 1));
await browser.close();
