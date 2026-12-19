// Gabarit marque — test du formulaire de brief de index.html : envoi vide refusé (champs marqués), choix unique par
// groupe, puis envoi rempli :
//   - sans data-envoi : l'e-mail prérempli (lien mailto: intercepté, rien ne part) et le message « Votre messagerie
//     s'ouvre… » ; aucun accusé affiché ;
//   - avec data-envoi : une vraie demande part vers le service. Elle n'est envoyée que si ENVOI=1 (sinon le test s'arrête
//     avant) ; résultat : accusé affiché, ou message d'erreur et bouton réactivé.
// Usage (depuis <projet>/tools, site servi en local) : [ENVOI=1] node test_brief.mjs [url=http://127.0.0.1:4599/index.html]
// Sortie : un JSON dans la console (champs refusés, choix, e-mail prérempli ou résultat de l'envoi, erreurs de la page).
import puppeteer from 'puppeteer-core';
import { cheminChrome } from './chrome.mjs';   // navigateur installé (Chrome, Chromium ou Edge) selon le système
const url = process.argv[2] || 'http://127.0.0.1:4599/index.html';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const b = await puppeteer.launch({ executablePath: cheminChrome(), headless: 'new' });
const p = await b.newPage();
await p.setViewport({ width: 1440, height: 900 });
const errs = []; p.on('pageerror', (e) => errs.push(e.message));
await p.goto(url + '#contact', { waitUntil: 'networkidle0' });
await sleep(800);
// intercepte les liens mailto: (la messagerie ne s'ouvre pas pendant le test)
await p.evaluate(() => {
  window.__mailto = [];
  document.addEventListener('click', (e) => { const a = e.target.closest && e.target.closest('a[href^="mailto:"]'); if (a) { window.__mailto.push(a.href); e.preventDefault(); } }, true);
});
const envoyer = () => p.evaluate(() => document.querySelector('[data-brief] button[type=submit]').click());
await envoyer();
await sleep(300);
const invalid = await p.$$eval('[data-brief] [aria-invalid="true"]', (els) => els.map((e) => e.name));
const chips = await p.$$('[data-brief] .chips:first-of-type .chip');
await p.evaluate(() => document.querySelectorAll('[data-brief] fieldset')[0].querySelectorAll('.chip')[2].click());
const pressed = await p.$$eval('[data-brief] fieldset:first-of-type .chip', (els) => els.map((e) => e.getAttribute('aria-pressed')));
await p.evaluate(() => { const f = document.querySelector('[data-brief]'); f.nom.value = 'Camille Martin'; f.email.value = 'camille@exemple.fr'; });
const cible = await p.evaluate(() => document.querySelector('[data-brief]').dataset.envoi || '');
const etat = () => p.evaluate(() => {
  const e = document.querySelector('[data-brief] [data-etat]'), bt = document.querySelector('[data-brief] button[type=submit]');
  return { message: e && !e.hidden ? e.textContent.trim() : '', sorte: e ? e.dataset.sorte : '', boutonActif: !bt.disabled,
    accuse: !document.querySelector('.brief__ok').hidden };
});
let resultat;
if (!cible) {
  await envoyer(); await sleep(500);
  const lien = (await p.evaluate(() => window.__mailto))[0] || '';
  const [dest, q] = lien.replace(/^mailto:/, '').split('?');
  const qs = new URLSearchParams(q || '');
  resultat = { mode: 'messagerie', destinataire: dest, objet: qs.get('subject'), corps: qs.get('body'), ...(await etat()) };
} else if (process.env.ENVOI !== '1') {
  resultat = { mode: 'envoi', cible, note: 'data-envoi présent : relancer avec ENVOI=1 pour envoyer une vraie demande de test' };
} else {
  await envoyer();
  let e = await etat();
  for (let i = 0; i < 40 && !e.accuse && e.sorte !== 'erreur'; i++) { await sleep(200); e = await etat(); }
  resultat = { mode: 'envoi', cible, ...e };
}
console.log(JSON.stringify({ invalid, chips: chips.length, pressed, resultat, errors: errs }, null, 1));
await b.close();
