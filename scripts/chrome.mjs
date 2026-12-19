// Navigateur et carte graphique pour tous les scripts Node du dossier tools/, sur macOS, Windows et Linux.
// Aucun navigateur n'est téléchargé : on pilote celui qui est installé.
//
// cheminChrome() : chemin du navigateur à piloter.
//   1. la variable CHROME si elle est définie (CHROME=/chemin/vers/chrome node shot.mjs …) ;
//   2. sinon le premier trouvé parmi Google Chrome, puis Chromium (dont celui de Playwright), puis Microsoft Edge.
//   Si rien n'est trouvé : message qui liste les chemins essayés, et arrêt du script.
// argsGPU() : options de carte graphique adaptées au système, à mettre dans les « args » du lancement.
//   macOS : --use-angle=metal ; Windows : --use-angle=d3d11 ;
//   Linux : rendu logiciel SwiftShader (--use-angle=swiftshader --enable-unsafe-swiftshader), le seul qui donne des
//   rendus WebGL corrects sur une machine sans carte graphique (sinon images 3D entièrement noires).
//   Variable GPU=logiciel : rendu logiciel sur tous les systèmes ; GPU=materiel : sous Linux, laisse Chrome utiliser
//   la carte graphique (aucune option ANGLE imposée).
//
// Utilisation :
//   import { cheminChrome, argsGPU } from './chrome.mjs';
//   puppeteer.launch({ executablePath: cheminChrome(), headless: 'new', args: [...argsGPU(), '--enable-gpu'] });
//   chromium.launch({ executablePath: cheminChrome(), headless: true });            // playwright-core
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const MAC = process.platform === 'darwin';
const WIN = process.platform === 'win32';

// vrai si le chemin est un fichier (le programme du navigateur)
const estFichier = (p) => { try { return fs.statSync(p).isFile(); } catch { return false; } };

// Linux : cherche un programme par son nom dans les dossiers du PATH
function dansLePath(nom) {
  for (const d of (process.env.PATH || '').split(path.delimiter).filter(Boolean)) {
    const p = path.join(d, nom);
    try { fs.accessSync(p, fs.constants.X_OK); if (estFichier(p)) return p; } catch { /* absent */ }
  }
  return null;
}

// Chromium téléchargé par Playwright (npx playwright install chromium), le plus récent d'abord
function chromiumPlaywright(essais) {
  const home = os.homedir();
  const bases = [];
  const pw = process.env.PLAYWRIGHT_BROWSERS_PATH;
  if (pw && pw !== '0') bases.push(pw);
  if (MAC) bases.push(path.join(home, 'Library', 'Caches', 'ms-playwright'));
  else if (WIN) bases.push(path.join(process.env.LOCALAPPDATA || path.join(home, 'AppData', 'Local'), 'ms-playwright'));
  else bases.push(path.join(home, '.cache', 'ms-playwright'), '/ms-playwright');
  const progs = WIN ? ['chrome.exe']
    : MAC ? ['Chromium.app/Contents/MacOS/Chromium', 'Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing']
    : ['chrome'];
  const trouves = [];
  for (const base of bases) {
    essais.push(path.join(base, 'chromium-*', WIN ? 'chrome-win*' : MAC ? 'chrome-mac*' : 'chrome-linux*', progs[0]));
    let versions = [];
    try { versions = fs.readdirSync(base).filter((d) => /^chromium-\d+$/.test(d)).sort((a, b) => b.split('-')[1] - a.split('-')[1]); } catch { continue; }
    for (const v of versions) {
      let sous = [];
      try { sous = fs.readdirSync(path.join(base, v)).filter((s) => s.startsWith('chrome-')); } catch { continue; }
      for (const s of sous) for (const p of progs) trouves.push(path.join(base, v, s, p));
    }
  }
  return trouves;
}

// Chemins possibles, dans l'ordre : Chrome, Chromium, Edge ; chacun avec son nom ([chemin, nom]).
// « essais » reçoit ce qui est affiché en cas d'échec.
function candidats(essais) {
  const home = os.homedir();
  const liste = [];
  const ajoute = (nom, ...ps) => { for (const p of ps) { essais.push(p); liste.push([p, nom]); } };
  const playwright = () => { for (const p of chromiumPlaywright(essais)) liste.push([p, 'Chromium de Playwright']); };
  if (MAC) {
    const apps = ['/Applications', path.join(home, 'Applications')];
    ajoute('Google Chrome', ...apps.map((d) => path.join(d, 'Google Chrome.app', 'Contents', 'MacOS', 'Google Chrome')));
    ajoute('Chromium', ...apps.map((d) => path.join(d, 'Chromium.app', 'Contents', 'MacOS', 'Chromium')));
    playwright();
    ajoute('Microsoft Edge', ...apps.map((d) => path.join(d, 'Microsoft Edge.app', 'Contents', 'MacOS', 'Microsoft Edge')));
  } else if (WIN) {
    const pf = process.env.PROGRAMFILES || 'C:\\Program Files';
    const pf86 = process.env['PROGRAMFILES(X86)'] || 'C:\\Program Files (x86)';
    const local = process.env.LOCALAPPDATA || path.join(home, 'AppData', 'Local');
    ajoute('Google Chrome', ...[pf, pf86, local].map((b) => path.join(b, 'Google', 'Chrome', 'Application', 'chrome.exe')));
    ajoute('Chromium', ...[local, pf].map((b) => path.join(b, 'Chromium', 'Application', 'chrome.exe')));
    playwright();
    ajoute('Microsoft Edge', ...[pf86, pf].map((b) => path.join(b, 'Microsoft', 'Edge', 'Application', 'msedge.exe')));   // toujours installé
  } else {
    // Linux : par le nom dans le PATH, puis aux emplacements habituels
    const parNom = (nom, ...progs) => { for (const n of progs) { essais.push(`${n} (dans le PATH)`); const p = dansLePath(n); if (p) liste.push([p, nom]); } };
    parNom('Google Chrome', 'google-chrome', 'google-chrome-stable');
    ajoute('Google Chrome', '/opt/google/chrome/chrome');
    parNom('Chromium', 'chromium', 'chromium-browser');
    ajoute('Chromium', '/snap/bin/chromium');
    playwright();
    parNom('Microsoft Edge', 'microsoft-edge', 'microsoft-edge-stable');
    ajoute('Microsoft Edge', '/opt/microsoft/msedge/msedge');
  }
  return liste;
}

function arret(raison, essais) {
  const lignes = [
    '',
    `Navigateur introuvable : ${raison}`,
    'Chemins essayés :',
    ...essais.map((p) => `  - ${p}`),
    '',
    'Que faire : installer Google Chrome (https://www.google.com/chrome/), ou indiquer le chemin du navigateur',
    '(Chrome, Chromium ou Edge) dans la variable CHROME, par exemple :',
    '  macOS / Linux          : CHROME="/chemin/vers/chrome" node shot.mjs …',
    '  Windows (PowerShell)   : $env:CHROME = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"',
    '  Windows (invite cmd)   : set CHROME=C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    '',
  ];
  console.error(lignes.join('\n'));
  process.exit(1);
}

let memo = null;
export function cheminChrome() {
  if (memo) return memo;
  const force = process.env.CHROME;
  if (force) {
    // macOS : le dossier « Google Chrome.app » est accepté, on prend le programme qu'il contient
    const dansApp = force.endsWith('.app') ? path.join(force, 'Contents', 'MacOS', path.basename(force, '.app')) : null;
    if (estFichier(force)) return (memo = force);
    if (dansApp && estFichier(dansApp)) return (memo = dansApp);
    arret(`la variable CHROME vaut « ${force} », mais ce fichier n'existe pas.`, [force]);
  }
  const essais = [];
  for (const [p, nom] of candidats(essais)) {
    if (!estFichier(p)) continue;
    if (nom !== 'Google Chrome') console.error(`(chrome.mjs) Google Chrome introuvable : utilisation de ${nom} (${p})`);
    return (memo = p);
  }
  arret('ni Google Chrome, ni Chromium, ni Microsoft Edge.', essais);
}

export function argsGPU() {
  const mode = (process.env.GPU || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');   // « matériel » = « materiel »
  const logiciel = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'];
  if (mode === 'logiciel') return logiciel;
  if (MAC) return ['--use-angle=metal'];
  if (WIN) return ['--use-angle=d3d11'];
  // Linux : rendu logiciel par défaut (correct partout) ; GPU=materiel pour essayer la carte graphique
  return mode === 'materiel' ? [] : logiciel;
}
