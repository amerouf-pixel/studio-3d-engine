// Rend des vues du logo 3D extrudé (work/logo3d.html) en PNG via Chrome système (WebGL) : une image par vue + masques.
// Usage (depuis <projet>/tools) : [PORT=4599] [ENV=../sources/keyframes/plate-v1.png] [C=../assets/img/marque-symbole_contours.json] node render3d.mjs views.json outdir
// Prérequis : `python3 -m http.server $PORT --directory <projet>` lancé (`python` sous Windows) ; views.json = [{name, yaw, pitch, dist, looky, elev, fov, w, h, bg:'none'|mask:true}, …]
// (écrit par tools/views.py). Sorties : <name>.png dans outdir (rendus et masques).
import puppeteer from 'puppeteer-core';
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
import fs from 'node:fs';
import path from 'node:path';
const [, , viewsFile, outDir] = process.argv;
const views = JSON.parse(fs.readFileSync(viewsFile, 'utf8'));
fs.mkdirSync(outDir, { recursive: true });
const port = process.env.PORT || 4599;
const browser = await puppeteer.launch({
  executablePath: cheminChrome(),
  headless: 'new', args: [...argsGPU(), '--enable-gpu', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'],
});
const page = await browser.newPage();
page.on('console', m => { if (m.type() === 'error') console.error('page:', m.text()); });
page.on('pageerror', e => console.error('pageerror:', e.message));
await page.setViewport({ width: 400, height: 300 });
const qs = new URLSearchParams();
if (process.env.ENV) qs.set('env', process.env.ENV);
if (process.env.C) qs.set('c', process.env.C);
await page.goto(`http://127.0.0.1:${port}/${process.env.PAGE || 'work/logo3d.html'}${qs.size ? '?' + qs : ''}`, { waitUntil: 'networkidle0' });
await page.waitForFunction('window.ready === true', { timeout: 30000 });
for (const v of views) {
  const url = await page.evaluate(v => window.renderView(v), v);
  fs.writeFileSync(path.join(outDir, v.name + '.png'), Buffer.from(url.split(',')[1], 'base64'));
  console.log('ok', v.name);
}
await browser.close();
