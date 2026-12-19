// Capture image par image d'un vrai site à 60 i/s, en temps virtuel : l'horloge de la page (performance.now, Date,
// requestAnimationFrame, minuteries, vidéos) avance d'exactement 1/60 s entre deux captures. Défilement fluide garanti,
// quelle que soit la vitesse de rendu de Chrome.
// Capture dès le chargement (intro du site comprise) avec une chorégraphie : défilements et souris.
// Usage (depuis <projet>/tools) : NOVID=assets/video [MOBILE=1] node record.mjs <url> <nom> <choreo.json>
//   choreo = {dur, warm, path:[[t0, t1, cible]], clicks:[[t, sélecteur]], mouse:[[t, x, y]]} ; cible = "chap:i:fraction" (bande i du film),
//   "sel:<sélecteur>:<décalage px>", "end" (bas de page). Exemples : scripts/choreo-bureau.json et choreo-mobile.json.
//   NOVID = motifs d'URL des vidéos pilotées par le défilement (le site règle lui-même leur currentTime).
//   Images dans _raw/<nom>/f_00001.jpg… puis : ffmpeg -r 60 -i _raw/<nom>/f_%05d.jpg -c:v libx264 -pix_fmt yuv420p -crf 20 ../rendu/<nom>.mp4
//   (sans ffmpeg installé : remplacer « ffmpeg » par le chemin que donne « python tools/outils_media.py ffmpeg », depuis la racine du projet)
import puppeteer from 'puppeteer-core';
import { cheminChrome, argsGPU } from './chrome.mjs';   // navigateur installé et options de carte graphique selon le système
import fs from 'node:fs';

const [url, name, choreoPath] = process.argv.slice(2);
const CH = JSON.parse(fs.readFileSync(choreoPath, 'utf8'));
const durS = CH.dur;
const MOB = process.env.MOBILE === '1';
const VW = +(process.env.W || (MOB ? 390 : 1920)), VH = +(process.env.H || (MOB ? 844 : 1080)), DPR = +(process.env.DPR || (MOB ? 2 : 1));
const FPS = 60;
const dir = `_raw/${name}`;
fs.rmSync(dir, {recursive: true, force: true});
fs.mkdirSync(dir, {recursive: true});
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const SHIM = `(() => {
  let vt = 0;
  const perf0 = performance.now(), date0 = Date.now();
  const RealDate = Date;
  performance.now = () => perf0 + vt;
  class VDate extends RealDate { constructor(...a) { if (a.length === 0) super(date0 + vt); else super(...a); } static now() { return date0 + vt; } }
  window.Date = VDate;
  let rafs = [], rid = 0, timers = [], tid = 0;
  window.requestAnimationFrame = (cb) => { rafs.push({id: ++rid, cb}); return rid; };
  window.cancelAnimationFrame = (i) => { rafs = rafs.filter((r) => r.id !== i); };
  window.setTimeout = (cb, ms = 0, ...args) => { timers.push({id: ++tid, at: vt + (+ms || 0), cb, args, every: 0}); return tid; };
  window.setInterval = (cb, ms = 0, ...args) => { const e = Math.max(+ms || 0, 4); timers.push({id: ++tid, at: vt + e, cb, args, every: e}); return tid; };
  window.clearTimeout = window.clearInterval = (i) => { timers = timers.filter((t) => t.id !== i); };
  let vid0 = null;
  window.__advance = (ms) => {
    const target = vt + ms;
    for (let guard = 0; guard < 5000; guard++) {
      let k = -1;
      for (let i = 0; i < timers.length; i++) if (timers[i].at <= target && (k < 0 || timers[i].at < timers[k].at)) k = i;
      if (k < 0) break;
      const t = timers[k];
      vt = Math.max(vt, t.at);
      if (t.every) t.at += t.every; else timers.splice(k, 1);
      try { typeof t.cb === 'function' ? t.cb(...t.args) : (0, eval)(t.cb); } catch (e) {}
    }
    vt = target;
    const q = rafs; rafs = [];
    for (const r of q) { try { r.cb(perf0 + vt); } catch (e) {} }
    // vidéos : calées sur l'horloge virtuelle
    const vids = [...document.querySelectorAll('video')];
    if (vid0 === null && vids.length) vid0 = vt;
    for (const v of vids) {
      // vidéos pilotées par le défilement (NOVID=motif,…) : le site règle lui-même currentTime, on n'y touche pas
      if (window.__novid && window.__novid.some((m) => (v.currentSrc || v.src || '').includes(m))) continue;
      if (!v.__vt) { v.__vt = true; v.__t0 = v.currentTime || 0; v.__s = vt; v.muted = true; v.pause(); }
      const d = v.duration || 0;
      let tt = v.__t0 + (vt - v.__s) / 1000;
      if (d && v.loop) tt = tt % d; else if (d) tt = Math.min(tt, d - 0.05);
      if (Math.abs(v.currentTime - tt) > 0.001) v.currentTime = tt;
    }
    return vids.length;
  };
  window.__seeked = () => Promise.all([...document.querySelectorAll('video')].map((v) => v.seeking ? new Promise((r) => { v.addEventListener('seeked', r, {once: true}); setTimeout.call ? 0 : 0; }) : 0));
})();`;

const b = await puppeteer.launch({
  executablePath: cheminChrome(),
  headless: 'new',
  args: ['--hide-scrollbars', '--enable-gpu', '--ignore-gpu-blocklist', ...argsGPU(), '--disable-smooth-scrolling', '--autoplay-policy=no-user-gesture-required', '--lang=en-US'],
});
const p = await b.newPage();
if (MOB) await p.setUserAgent('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1');
await p.setViewport({width: VW, height: VH, deviceScaleFactor: DPR, isMobile: MOB, hasTouch: MOB});
if (process.env.NOVID) await p.evaluateOnNewDocument((l) => { window.__novid = l.split(','); }, process.env.NOVID);
await p.evaluateOnNewDocument(SHIM);
if (process.env.AGE) await p.evaluateOnNewDocument(() => { try { localStorage.setItem('vc-age', '1'); } catch (e) {} });
const cdp = await p.target().createCDPSession();
// l'horloge virtuelle reste figée pendant le chargement : l'intro du site démarre à la 1re image capturée
await p.goto(url, {waitUntil: CH.realwarm ? 'domcontentloaded' : 'networkidle0', timeout: 90000}).catch((e) => console.log('goto', e.message));
if (!CH.realwarm) await sleep(1500);
await p.mouse.move(CH.mouse?.[0]?.[1] ?? 900, CH.mouse?.[0]?.[2] ?? 600);
// chargement en temps réel (séquences d'images chargées par des minuteries) : l'horloge virtuelle suit le temps réel
if (CH.realwarm) { const t0 = Date.now(); while (Date.now() - t0 < CH.realwarm * 1000) { await p.evaluate(() => window.__advance(1000 / 60)).catch(() => {}); await sleep(14); } }
for (let i = 0; i < Math.round((CH.warm || 0) * FPS); i++) await p.evaluate(() => window.__advance(1000 / 60));
// départ plus bas dans la page : saut direct puis temps de pose (les animations liées au défilement rattrapent)
if (CH.pre) {
  await p.evaluate((y) => window.scrollTo(0, y), CH.pre);
  // temps réel aussi : les images chargées à la demande (séquences, fonds) doivent arriver
  for (let i = 0; i < Math.round((CH.settle ?? 1.5) * FPS); i++) { await p.evaluate(() => window.__advance(1000 / 60)); await sleep(30); }
}
await p.evaluate(() => { for (const e of document.querySelectorAll('body *')) { const cs = getComputedStyle(e); if ((cs.position === 'fixed' || cs.position === 'sticky') && /cookie|consent/i.test((e.id || '') + (typeof e.className === 'string' ? e.className : '') + (e.innerText || '').slice(0, 300)) && e.getBoundingClientRect().top > 60) e.style.setProperty('display', 'none', 'important'); } });
// les animations CSS suivent à peu près l'horloge virtuelle (le rythme réel de capture est mesuré au fil de l'eau)
const N = Math.round(Number(durS) * FPS);
// souris : interpolation douce entre les points clés [t, x, y]
const ease = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const mouseAt = (t) => {
  const k = CH.mouse;
  if (!k || !k.length) return null;
  if (t <= k[0][0]) return [k[0][1], k[0][2]];
  for (let i = 1; i < k.length; i++) if (t <= k[i][0]) { const a = k[i - 1], b = k[i]; const q = ease((t - a[0]) / (b[0] - a[0])); return [a[1] + (b[1] - a[1]) * q, a[2] + (b[2] - a[2]) * q]; }
  return [k.at(-1)[1], k.at(-1)[2]];
};
// trajets par position nommée (même syntaxe que shots.mjs) : [[t0, t1, at]] ; clics : [[t, sel]] ; glisse souris : [[t0, t1, sel]]
const resolve = (at) => p.evaluate((at) => {
  if (typeof at === 'number') return at;
  const [kind, a, f] = at.split(':');
  const max = document.documentElement.scrollHeight - innerHeight;
  let y = 0;
  if (kind === 'sel') { const e = document.querySelector(a); y = e.getBoundingClientRect().top + scrollY + (+f || 0); }
  else if (kind === 'chap') { const e = document.querySelectorAll('[data-scrub-band]')[+a]; y = e.offsetTop + e.offsetHeight * (+f); }
  else if (kind === 'end') y = max;
  return Math.max(0, Math.min(max, y));
}, at);
const center = (sel) => p.evaluate((sel) => { const r = document.querySelector(sel).getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }, sel);
const smoother = (x) => x * x * x * (x * (x * 6 - 15) + 10);
const legs = (CH.path || []).map(([t0, t1, at]) => ({t0, t1, at, y0: null, y1: null}));
const glides = (CH.glide || []).map(([t0, t1, sel]) => ({t0, t1, sel, a: null, b: null}));
const clicks = (CH.clicks || []).map(([t, sel]) => ({t, sel, done: false}));
let curMouse = [CH.mouse?.[0]?.[1] ?? 900, CH.mouse?.[0]?.[2] ?? 600];
let rate = 1;
const tStart = Date.now();
for (let i = 0; i < N; i++) {
  const t = i / FPS;
  for (const [a, b2, peak] of (CH.scroll || [])) if (t >= a && t < b2) { const x = (t - a) / (b2 - a); await p.mouse.wheel({deltaY: peak * Math.sin(Math.PI * x) ** 0.6}); }
  for (const L of legs) if (t >= L.t0 && t <= L.t1 + 1e-6) {
    if (L.y0 === null) { L.y0 = await p.evaluate(() => scrollY); L.y1 = await resolve(L.at); }
    const x = Math.min(1, (t - L.t0) / (L.t1 - L.t0));
    await p.evaluate((v) => window.scrollTo(0, v), L.y0 + (L.y1 - L.y0) * smoother(x));
  }
  for (const G of glides) if (t >= G.t0 && t <= G.t1 + 1e-6) {
    if (G.a === null) { G.a = curMouse.slice(); G.b = await center(G.sel); }
    const x = smoother(Math.min(1, (t - G.t0) / (G.t1 - G.t0)));
    curMouse = [G.a[0] + (G.b[0] - G.a[0]) * x, G.a[1] + (G.b[1] - G.a[1]) * x];
    await p.mouse.move(curMouse[0], curMouse[1]);
  }
  for (const C of clicks) if (!C.done && t >= C.t) {
    C.done = true;
    const c = await center(C.sel); curMouse = c;
    await p.mouse.move(c[0], c[1]); await p.mouse.down(); await p.mouse.up();
  }
  const m = mouseAt(t);
  if (m) { curMouse = m; await p.mouse.move(m[0], m[1]); }
  await p.evaluate(() => window.__advance(1000 / 60));
  await p.evaluate(() => window.__seeked()).catch(() => {});
  // le cadre (clip) est exprimé dans le repère du document : il suit le défilement
  const off = process.env.SCALE ? await p.evaluate(() => [scrollX, scrollY]) : null;
  const shot = await cdp.send('Page.captureScreenshot', off ? {format: 'jpeg', quality: 90, clip: {x: off[0], y: off[1], width: VW, height: VH, scale: Number(process.env.SCALE)}} : {format: 'jpeg', quality: 90});
  fs.writeFileSync(`${dir}/f_${String(i).padStart(5, '0')}.jpg`, Buffer.from(shot.data, 'base64'));
  if (i % 60 === 0) console.log('t', (i / FPS).toFixed(1), 'scrollY', await p.evaluate(() => Math.round(scrollY)));
  if (i === 20) {
    const real = (Date.now() - tStart) / 21;
    rate = Math.max(0.02, Math.min(1, (1000 / FPS) / real));
    await cdp.send('Animation.enable').catch(() => {});
    await cdp.send('Animation.setPlaybackRate', {playbackRate: rate}).catch(() => {});
  }
}
console.log(name, N, 'images', ((Date.now() - tStart) / N).toFixed(0), 'ms/image', 'rate CSS', rate.toFixed(3));
await b.close();
