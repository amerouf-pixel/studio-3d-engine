/* Moteur de la page produit (gabarit, textes provisoires).
   FILM : une scène épinglée. Mode « images » (avant le tournage) : les 8 images clés K0…K7 se succèdent au défilement ;
   mode « vidéo » (après le tournage) : le film Kling 4.0 est parcouru au défilement, lissé (rattrapage 20 %/image).
   RÉVÉLATION AUTOMATIQUE : le plan 1 (le produit sort du noir) se joue SEUL au chargement, sans défiler ; tout le reste
   (plans 2 à 7, transition finale, sections) reste piloté par le défilement. En haut de page = fin du plan 1.
   Fin du film = vue du dessus → transition PILOTÉE PAR LE DÉFILEMENT, jamais figée (règle validée : avaler la
   molette a été rejeté) : le studio s'efface, le mot géant apparaît derrière le produit, quatre chiffres comptés, PAUSE
   (on lit), puis le produit part (ici : ses pièces tournantes démarrent et il monte vers la caméra) au fil du défilement.
   Repères : chaque section est encadrée par « SECTION nom : début » / « SECTION nom : fin » (mêmes repères dans
   index.html et site.css) ; les blocs des sections après le film ne font rien si leur section est absente de la page. */
(() => {
  // ===== SECTION commun : début =====
  // outils partagés par toutes les sections : reduce, $, $$, clamp, range, sstep, outCubic, Lenis, allerA
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const range = (p, a, b) => clamp((p - a) / (b - a));
  const sstep = (x) => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); };
  const outCubic = (t) => 1 - Math.pow(1 - clamp(t), 3);
  if (window.gsap && window.ScrollTrigger) gsap.registerPlugin(ScrollTrigger);
  // défilement lissé (Lenis, copie locale) : permet de reposer la page en douceur sur les chiffres après un grand coup
  // de molette, sans jamais bloquer l'utilisateur
  let lenis = null;
  if (!reduce && window.Lenis && window.gsap) {
    lenis = new Lenis({ lerp: 0.09, smoothWheel: true });
    if (window.ScrollTrigger) lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add((t) => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0);
  }
  const allerA = (y) => (lenis ? lenis.scrollTo(y, { duration: 1.4 }) : scrollTo({ top: y, behavior: 'smooth' }));

  // ===== SECTION commun : fin =====

  // ===== SECTION film : début =====
  // film épinglé + transition finale + en-tête et barre de progression pilotés par la boucle
  /* ---------- éléments ---------- */
  const film = $('#film'), plateau = $('#plateau'), cadre = $('#cadre'), ks = $$('.cadre .k'), v = $('#v');
  const mot = $('#mot'), net = $('#net'), depart = $('#depart'), netA = $('#netA'), netB = $('#netB'), disques = $$('.disque'), pieces = $$('.piece');
  const intro = $('#intro'), introP = $$('.intro__svg path'), sous = $('.intro__sous'), chiffres = $$('#chiffresFilm .chiffre');
  const chap = $('#chap'), chapA = $$('#chap a'), leg = $('#legende'), legN = $('#legN'), legT = $('#legT'), indice = $('#indice');
  const gnav = $('#gnav'), bar = $('#bar'), ombre = $('#ombre');
  const secTerrain = $('#terrain');   // section suivante (facultative) : le fondu final du film se fait vers sa 1re photo
  const portrait = matchMedia('(max-aspect-ratio: 1/1)');

  /* ---------- réglages du film ---------- */
  const NK = 7;                 // dernière image clé (vue du dessus)
  // le plan 1 (K0 → K1, révélation dans le noir) est joué par la révélation automatique (plus bas) : plus aucun
  // défilement « vide » au début ; le défilement commence au plan 2
  const S0 = 0;                 // (gardé pour les tests) plus de temps sur le noir piloté par le défilement
  const FIN = 7.4;              // écrans de défilement du film, du début du plan 2 à la vue du dessus (≈ 1,2 écran par plan)
  // fin du film, en écrans de défilement après la vue du dessus :
  //   FIN → P1 : studio qui s'efface, mot géant, recul, chiffres | P1 → P2 : PAUSE, rien ne bouge (on lit les chiffres)
  //   P2 → PE : départ du produit (ici : pièces qui tournent, souffle, le produit se soulève et monte vers la caméra) | PE → D : le produit s'est
  //   fondu dans la première photo de la section « terrain » (qui chevauche la fin de la scène)
  const P1 = FIN + 1.1, P2 = FIN + 1.9;
  const D = FIN + 3.35;         // écrans de la section (elle fait D + 1 écrans)
  const PE = D + 0.12;
  const SB = FIN + 2.0, SEND = FIN + 3.8;   // progression de la transition (Se) : chiffres affichés | produit parti
  const progAt = (s) => (s <= FIN ? s : s <= P1 ? FIN + ((s - FIN) / (P1 - FIN)) * (SB - FIN) : s <= P2 ? SB : SB + Math.min(1, (s - P2) / (PE - P2)) * (SEND - SB));
  film.style.height = `${(D + 1) * 100}lvh`;
  // légende de chaque chapitre : ['NN Nom du chapitre', 'phrase'] (le dernier chapitre, la vue du dessus, n'en a pas)
  const LEG = [
    ['01 Chapitre 1', 'Une phrase courte sur ce que montre ce plan, avec un chiffre.'],
    ['02 Chapitre 2', 'Une phrase courte sur ce que montre ce plan.'],
    ['03 Chapitre 3', 'Une phrase courte sur ce que montre ce plan, avec un chiffre.'],
    ['04 Chapitre 4', 'Une phrase courte sur ce que montre ce plan.'],
    ['05 Chapitre 5', 'Une phrase courte sur ce que montre ce plan, avec un chiffre.'],
    ['06 Chapitre 6', 'Une phrase courte sur ce que montre ce plan.'],
  ];
  // position dans le film : p ∈ [0, NK] (image clé courante, fractionnaire) ; le défilement couvre K1 → K7 (le plan 1,
  // K0 → K1, est joué par la révélation automatique)
  const pAt = (s) => 1 + clamp(s / FIN) * (NK - 1);
  let sAtP = (p) => clamp((p - 1) / (NK - 1)) * FIN;
  // MODE VIDÉO : film monté (assets/js/film-data.js → window.FILM = { fps, U, debuts, fins }). U[i] = part du défilement
  // atteinte à l'image i (carte calée sur le mouvement réel : aucune pause). Le plan i va de l'image clé Ki à K(i+1).
  const FILMD = window.FILM || null;
  const VIDEO = !!(FILMD && !reduce);
  const FPS = FILMD ? FILMD.fps : 24, U = FILMD ? FILMD.U : [0, 1], NI = U.length - 1, T_END = NI / FPS;
  // T1 = temps du film à la fin du plan 1 (= début du plan 2, avant son fondu : debuts[1] de film-data.js) ;
  // mode « images » : durée nominale de la révélation
  const T1 = FILMD ? FILMD.debuts[1] : 4.8;
  // U1 = part de la carte U atteinte en T1 : le défilement parcourt U1 → 1 (la carte U elle-même ne change pas)
  const U1 = FILMD ? (() => { const f = clamp(T1 * FPS, 0, NI), i = Math.min(NI - 1, Math.floor(f)); return U[i] + (U[i + 1] - U[i]) * (f - i); })() : 0;
  // défilement s (écrans) → temps du film : s = 0 → T1 (fin de la révélation), s = FIN → dernière image
  const timeAt = (s) => {
    if (s <= 0) return T1; if (s >= FIN) return T_END;
    const u = U1 + (s / FIN) * (1 - U1); let lo = 0, hi = NI;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (U[m] <= u) lo = m; else hi = m; }
    return (lo + (u - U[lo]) / Math.max(1e-6, U[hi] - U[lo])) / FPS;
  };
  const sAtT = (t) => { const f = clamp(t * FPS, 0, NI), i = Math.min(NI - 1, Math.floor(f)); return clamp((U[i] + (U[i + 1] - U[i]) * (f - i) - U1) / (1 - U1)) * FIN; };
  const pAtT = (t) => {   // temps du film → position en images clés (raccords au milieu des fondus)
    const d = FILMD.debuts, f = FILMD.fins;
    for (let i = 0; i < d.length; i++) {
      const a = i ? (d[i] + f[i - 1]) / 2 : 0, b = i < d.length - 1 ? (d[i + 1] + f[i]) / 2 : f[i];
      if (t < b || i === d.length - 1) return i + clamp((t - a) / (b - a));
    }
    return NK;
  };
  if (VIDEO) sAtP = (p) => { const i = Math.min(NK - 1, Math.floor(p)), d = FILMD.debuts, f = FILMD.fins; return sAtT(d[i] + (f[i] - d[i]) * (p - i)); };
  const zoomAt = (p) => (portrait.matches ? 1 + 0.75 * sstep(range(p, 6.15, 7)) : 1);   // mobile : la vue du dessus grossit

  /* ---------- entrée : nom au trait, puis l'en-tête en simple fondu ---------- */
  introP.forEach((p) => { const L = p.getTotalLength(); p.style.strokeDasharray = `${L} ${L}`; p.style.strokeDashoffset = reduce ? 0 : L; });
  if (!reduce && window.gsap) {
    gsap.timeline({ delay: 0.3 })
      .to(introP, { strokeDashoffset: 0, duration: 1.6, ease: 'power2.inOut', stagger: 0.06 })
      .to(introP, { fillOpacity: 1, duration: 0.9, ease: 'power2.out', stagger: 0.06 }, 0.75)
      .to(introP, { strokeOpacity: 0, duration: 0.6, ease: 'power1.out', stagger: 0.06 }, 1.45)
      .to(sous, { opacity: 1, duration: 1.1, ease: 'power2.out' }, 1.5)
      .to(indice, { opacity: 1, duration: .8 }, 2.0);
  } else { sous.style.opacity = 1; indice.style.opacity = 1; introP.forEach((p) => { p.style.fillOpacity = 1; p.style.strokeOpacity = 0; }); }
  setTimeout(() => gnav.classList.add('on'), reduce ? 0 : 1300);   // en-tête (HTML de la SECTION commun) : apparaît après le nom d'ouverture

  /* ---------- film (mode vidéo) ---------- */
  let ready = false, seeking = false, cur = 0, finT0 = null, sansFilm = false;
  if (VIDEO) {
    const src = portrait.matches ? FILMD.mobile : FILMD.bureau;
    v.addEventListener('seeked', () => { seeking = false; });
    v.addEventListener('error', () => { if (!ready) sansFilm = true; });
    // film absent (pas encore tourné) : pas de révélation automatique, la page marche au défilement
    fetch(src).then((r) => { if (!r.ok) throw new Error(`film absent (${r.status})`); return r.blob(); }).then((b) => {
      v.src = URL.createObjectURL(b);
      v.addEventListener('loadeddata', () => { ready = true; v.style.opacity = 1; }, { once: true });
    }).catch(() => { sansFilm = true; });
  }

  /* ---------- révélation automatique du plan 1 (au chargement, sans défiler) ---------- */
  // Le plan 1 (le produit sort du noir, ses arêtes s'allument, la lumière du studio monte) se joue SEUL au chargement ;
  // le défilement prend la main au plan 2 (en haut de page = fin du plan 1, temps T1). Jamais de blocage : si on défile
  // pendant la révélation, elle se termine en accéléré (≈ REV_ACCEL s, sans saut d'image), puis le film rejoint la
  // position du défilement. Une seule fois par chargement : remonter en haut = fin de la révélation, jamais le noir.
  // Pas de révélation en mouvement réduit (fin de la révélation affichée d'emblée), ni si la page est déjà plus bas au
  // chargement (rechargement au milieu), ni sans film. Les textes d'ouverture ne dépendent que du défilement : ils
  // restent affichés pendant et après la révélation, et partent au premier défilement.
  const REV_ATTENTE = 0.6;          // s après le chargement avant de lancer la révélation (le nom commence à se dessiner)
  const REV_VITESSE = 0.9;          // vitesse de lecture au milieu de la révélation (1 = vitesse réelle du film)
  const REV_ELAN = 0.06;            // part de la durée pour le départ en douceur
  const REV_FREIN = 0.3;            // part de la durée pour le ralenti final (courbe douce en fin)
  const REV_ACCEL = 0.5;            // s : fin accélérée quand on défile pendant la révélation
  const REV_RAMPE = 0.15;           // s : montée en vitesse au début de cette fin accélérée
  const REV_VMIN = 3;               // s de film par seconde au moins pour rejoindre ensuite la position du défilement
  const REV_ARRIVEE = 14;           // 1/s : freinage à l'approche de la position du défilement (arrivée sans à-coup)
  const REV_LIMITE = 1;             // écrans : page déjà plus bas que ça au chargement → pas de révélation
  const REV_VPLAT = 1 / (1 - (REV_ELAN + REV_FREIN) / 2);   // vitesse du plateau (profil de vitesse en trapèze, aire 1)
  const REV_DUREE = (T1 * REV_VPLAT) / REV_VITESSE;           // durée de la révélation (s), ≈ 6,5 s pour un plan de 4,8 s
  const revPos = (x) => (x < REV_ELAN ? (REV_VPLAT * x * x) / (2 * REV_ELAN)
    : x > 1 - REV_FREIN ? 1 - (REV_VPLAT * (1 - x) ** 2) / (2 * REV_FREIN) : REV_VPLAT * (x - REV_ELAN / 2));
  const revVit = (x) => REV_VPLAT * (x < REV_ELAN ? x / REV_ELAN : x > 1 - REV_FREIN ? (1 - x) / REV_FREIN : 1);
  const rev = { etat: reduce ? 'finie' : 'attente', h: 0, v: 0, t0: 0, vise: 0, acc: 0, saut: false, tFin: 0 };
  const tDepart = performance.now();
  const revAccel = (now) => {   // passage en fin accélérée : arrivée en T1 en REV_ACCEL s, sans à-coup de vitesse
    const R = Math.max(0, T1 - rev.h);
    rev.vise = Math.max(REV_VMIN, (R - (rev.v * REV_RAMPE) / 2) / (REV_ACCEL - REV_RAMPE / 2));
    rev.acc = Math.abs(rev.vise - rev.v) / REV_RAMPE; rev.etat = 'accel'; rev.tAccel = now;
  };
  // temps du film permis par la révélation (Infinity quand elle est finie) ; cible = temps visé par le défilement ;
  // pret = le film (ou les images) peut s'afficher
  function revelation(now, dt, s, cible, pret) {
    if (rev.etat === 'finie') return Infinity;
    const fini = () => { rev.etat = 'finie'; rev.tFin = now; return Infinity; };
    if (sansFilm) return fini();
    const defile = s > 0.004, bond = s - (rev.sPrec ?? s) > 0.5; rev.sPrec = s;
    // page déjà plus bas (rechargement au milieu, position restaurée) ou saut d'ancre : rien ne se joue, le film est
    // posé directement à sa place (un défilement, même rapide, ne fait jamais de bond de 0,5 écran en une image)
    if ((rev.etat === 'attente' && s > REV_LIMITE) || bond) { rev.saut = true; return fini(); }
    if (rev.etat === 'attente') {
      if (!pret || now - tDepart < REV_ATTENTE * 1000) return 0;
      rev.tDebut = now;
      if (defile) revAccel(now); else { rev.etat = 'joue'; rev.t0 = now; }
    }
    if (rev.etat === 'joue') {
      const x = clamp((now - rev.t0) / 1000 / REV_DUREE);
      rev.h = T1 * revPos(x); rev.v = (T1 / REV_DUREE) * revVit(x);
      if (x >= 1) return fini();
      if (!defile) return rev.h;
      revAccel(now);
    }
    // fin accélérée : la vitesse monte en REV_RAMPE s vers « vise », puis l'horloge file jusqu'à rejoindre le
    // défilement, en freinant à son approche (sinon le film s'arrêterait net en le rejoignant)
    rev.v += clamp(rev.vise - rev.v, -rev.acc * dt, rev.acc * dt);
    rev.v = Math.min(rev.v, REV_ARRIVEE * Math.max(0, cible - rev.h));
    rev.h += rev.v * dt;
    if (cible - rev.h < 0.004) return fini();
    return rev.h;
  }

  /* ---------- mot géant en lettres ---------- */
  // --lettres = nombre de lettres du mot : la taille du mot en dépend (site.css), un mot long ne déborde pas
  mot.style.setProperty('--lettres', Math.max(1, [...mot.textContent.trim()].length));
  const lettres = [...mot.textContent.trim()].map((c) => { const s = document.createElement('span'); s.textContent = c; return s; });
  mot.textContent = ''; lettres.forEach((s) => mot.appendChild(s));
  const mid = (lettres.length - 1) / 2;

  /* ---------- légendes et menu ---------- */
  let curCh = -1, legOn = false, legI = -1;
  function setChapter(i) {
    if (i === curCh) return; curCh = i;
    chapA.forEach((a, k) => { a.classList.toggle('on', k === i); a.toggleAttribute('aria-current', k === i); });
  }
  function showLeg(i, on) {
    if (on === legOn && i === legI) return;
    legOn = on; legI = i;
    if (!window.gsap) { leg.style.opacity = on ? 1 : 0; if (on) { legN.textContent = LEG[i][0]; legT.textContent = LEG[i][1]; } return; }
    if (on) {
      legN.textContent = LEG[i][0]; legT.textContent = LEG[i][1];
      gsap.fromTo(leg, { opacity: 0, y: 20, filter: 'blur(6px)' }, { opacity: 1, y: 0, filter: 'blur(0px)', duration: .9, ease: 'power3.out', overwrite: true });
    } else gsap.to(leg, { opacity: 0, y: -8, duration: .35, ease: 'power2.in', overwrite: true });
  }

  /* ---------- affichage du film (mode images) ---------- */
  let lastP = -1;
  function frames(p) {
    if (VIDEO) { if (ready && lastP !== -2) { lastP = -2; ks.forEach((im) => { im.style.opacity = 0; im.style.visibility = 'hidden'; }); } return; }
    if (Math.abs(p - lastP) < 1e-4) return; lastP = p;
    const i = Math.min(NK - 1, Math.floor(p)), f = p - i;
    // chaque image est tenue, puis se fond dans la suivante (révélation : montée de lumière plus longue)
    const g = i === 0 ? sstep(range(f, 0.05, 1)) : sstep(range(f, 0.5, 1));
    ks.forEach((im, k) => { im.style.opacity = k < i ? 0 : k === i ? 1 : k === i + 1 ? g.toFixed(3) : 0; });
    if (p >= NK) ks.forEach((im, k) => { im.style.opacity = k === NK ? 1 : 0; });
  }

  /* ---------- transition depuis la vue du dessus : une seule progression Se ---------- */
  // 2e temps (w = temps depuis l'arrêt sur les chiffres, en s) : les vraies pièces tournantes se mettent à tourner, de plus
  // en plus vite, jusqu'à devenir des disques flous ; le souffle chasse le mot géant et les chiffres vers l'extérieur ; le
  // produit se soulève, flotte, puis monte vers la caméra, la frôle (flou de mise au point) et la dépasse.
  let counted = false, ang = 0, piecesOk = false;
  // passage produit → 1re photo de « terrain » : déclenché par le défilement (seuil w > 1,32 et scène des photos fixée à l'écran), puis
  // mené à son terme seul (1,1 s vers la photo, 0,25 à 0,6 s en sens inverse) — on ne peut plus s'arrêter sur une image
  // à moitié fondue et floue ; le défilement n'est jamais bloqué
  let passe = 0;
  // Chaque élément animé (lettre, chiffre, pièce, disque) a son PROPRE petit calque tant qu'il est visible, et plus aucun
  // calque quand il est caché. Sans calque, ses rotations/fondus redessinaient à chaque image le grand calque du départ :
  // Chrome ne suivait plus et affichait des bandes noires (produit coupé en deux, lettres et chiffres qui disparaissent).
  // Avec des calques permanents pour tout (1re version), la mémoire graphique saturait sur écran haute densité.
  const vis = (el, o) => {
    const on = o > 0.002;
    el.style.opacity = o.toFixed(3);
    if (el._on !== on) { el._on = on; el.style.visibility = on ? 'visible' : 'hidden'; el.style.willChange = on ? 'transform, opacity' : 'auto'; }
  };
  const SENS = [1, -1, -1, 1];            // sens de chaque pièce (ordre des .piece) : avant gauche et arrière droit horaires, les deux autres anti-horaires
  const TRAIN = [1, 0.45, 0.26, 0.14];   // 4 copies de chaque pièce : la 1re nette, les suivantes en traîne de flou
  const NC = TRAIN.length;
  const DIR = [[-1, -1], [-1, 1], [1, -1], [1, 1]];   // chiffres (ordre du DOM : h1, b1, h2, b2) : chassés vers leur coin
  function trans(se, p, now, dt) {
    const u = se - FIN, z = zoomAt(p), w = u - (SB - FIN);
    const vue = u > 0.001;
    // le studio s'efface : la dernière image (au-dessus) laisse place au calque détouré (en dessous) — fondu enchaîné
    // exact. Une seule horloge (Se, plafonnée à 2,4 unités/s en avant) ; le détouré ne recule qu'une fois le studio
    // entièrement effacé.
    const x = vue ? sstep(range(u, 0.05, 0.35)) : 0;   // studio presque noir à cette image (0,3/255) : fondu court
    if (VIDEO) { cadre.style.opacity = (1 - x).toFixed(3); cadre.style.visibility = x >= 0.999 ? 'hidden' : 'visible'; }
    else ks[NK].style.opacity = p >= NK - 0.001 ? (1 - x).toFixed(3) : ks[NK].style.opacity;
    // pièces tournantes : tours par seconde, montée progressive ; les pièces nettes cèdent la place aux disques vers 5-10 tr/s
    const rps = w > 0 ? 0.2 + 16 * Math.pow(clamp(w / 0.8), 2.4) : 0;
    ang = (ang + rps * 360 * dt) % 7200;
    // sécurité : si une image de pièce manque (non chargée, cache abîmé), le produit garde ses pièces d'origine (calque
    // entier) jusqu'aux disques flous — jamais un produit sans ses pièces
    if (!piecesOk) piecesOk = pieces.every((im) => im.complete && im.naturalWidth > 0);
    const tourne = w > 0.002 && piecesOk, nette = 1 - sstep(range(rps, 4.5, 10)), flou = sstep(range(rps, 3, 10));
    const pas = Math.min(rps * 6, 48) / (NC - 1), traine = clamp(rps / 2.5);   // angle parcouru en 1/60 s, réparti sur la traîne
    // tout élément invisible est retiré du rendu (visibility) : avec des dizaines de calques à l'écran, Chrome sur écran
    // haute densité laissait tomber des morceaux d'image (lettres et chiffres qui clignotent)
    vis(netA, x * (tourne ? 0 : piecesOk ? 1 : 1 - flou));
    vis(netB, x);
    pieces.forEach((im, i) => {
      const r = Math.floor(i / NC), c = i % NC, o = tourne ? x * nette * (c ? TRAIN[c] * traine : 1) : 0;
      vis(im, o);
      if (o > 0.002) im.style.transform = `translate(-50%,-50%) rotate(${(SENS[r] * (ang - c * pas)).toFixed(2)}deg)`;
    });
    disques.forEach((d, r) => {
      const o = x * flou * 0.85;
      vis(d, o);
      if (o > 0.002) d.style.transform = `translate(-50%,-50%) rotate(${(SENS[r] * ang * 0.12).toFixed(1)}deg)`;
    });
    // recul pendant que les chiffres arrivent, puis le produit se soulève (léger), flotte et monte vers la caméra
    const k = outCubic(range(u, 0.85, 1.65));   // le détouré ne recule qu'une fois le studio effacé (u > 0,35)
    const lift = sstep(range(w, 0.55, 0.95)), fc = range(w, 0.85, 1.5);
    const sc = z * (1 - 0.36 * k) * (1 + 0.1 * lift) * Math.exp(Math.log(15) * Math.pow(fc, 1.8));
    net.style.transform = `translate(-50%,-50%) scale(${sc.toFixed(4)})`;
    const A = reduce ? 0 : sstep(range(w, 0.55, 0.8)) * (1 - 0.8 * fc), t = now / 1000;
    const rot = A * 0.8 * Math.sin(t * 4.3) - 5 * sstep(fc);
    const tx = A * 0.3 * Math.sin(t * 3.1 + 1.3);                       // vw, à l'écran
    const ty = A * 0.25 * Math.sin(t * 5.3) - 11 * Math.pow(fc, 1.5);   // vh, à l'écran : il file vers le haut en grossissant
    depart.style.transform = w > 0 ? `translate(${(tx / sc).toFixed(3)}vw,${(ty / sc).toFixed(3)}vh) rotate(${rot.toFixed(3)}deg)` : '';
    // flou à l'écran (px) : il sort de la mise au point, puis se dissout entièrement pendant le fondu vers la 1re photo
    const vb = 1.2 * lift * (1 - fc) + 30 * fc * fc + 80 * sstep(passe);
    depart.style.filter = vb > 0.05 ? `blur(${(vb / sc).toFixed(2)}px) brightness(${(1 + 0.06 * lift).toFixed(3)})` : '';
    // passage vers la 1re photo : quand le produit n'est plus qu'une surface floue (il traverse l'objectif), il se fond
    // dans la première photo qui sort du flou — même horloge, aucun trou, jamais deux produits nets superposés
    depart.style.opacity = (1 - sstep(passe)).toFixed(3);
    // mot géant derrière le produit, lettre par lettre, du flou au net, depuis le centre ; au départ, le souffle le chasse
    // (les lettres proches du produit d'abord)
    mot.style.visibility = vue && w < 1 ? 'visible' : 'hidden';
    lettres.forEach((l, n) => {
      const dn = (n - mid) / mid, ad = Math.abs(dn), a = 0.3 + ad * 0.38, q = sstep(range(u, a, a + 0.5));
      const b = 0.25 + ad * 0.2, o = sstep(range(w, b, b + 0.42));
      vis(l, q * (1 - o));
      const bl = (1 - q) * 14 + o * 22;
      l.style.filter = bl > 0.05 ? `blur(${bl.toFixed(2)}px)` : 'none';
      l.style.transform = `translate(${(Math.sign(dn) * o * (0.35 + 1.1 * ad)).toFixed(3)}em,${((1 - q) * 12).toFixed(2)}%) scale(${(1 + 0.18 * o).toFixed(3)})`;
    });
    mot.style.transform = `translate(-50%,-50%) scale(${(1.04 - 0.04 * sstep(range(u, 0.3, 1.25))).toFixed(4)})`;
    // chiffres : comptés, puis chassés vers leur coin par le souffle
    const c = sstep(range(u, 1.2, 1.8));
    chiffres.forEach((el, n) => {
      const o = sstep(range(w, 0.32 + n * 0.03, 0.72 + n * 0.03)), [dx, dy] = DIR[n];
      vis(el, c * (1 - o));
      el.style.transform = `translate(${(dx * o * 70).toFixed(1)}px,${((1 - c) * (20 + n * 6) + dy * o * 40).toFixed(1)}px) scale(${(1 + 0.08 * o).toFixed(3)})`;
      el.style.filter = o > 0.01 ? `blur(${(o * 10).toFixed(2)}px)` : '';
    });
    if (u > 1.2 && !counted) { counted = true; compte(); }
  }
  function compte() {
    $$('#chiffresFilm .n').forEach((el, k) => {
      if (el.dataset.txt) { if (window.gsap) gsap.fromTo(el, { opacity: 0 }, { opacity: 1, duration: 1.2, delay: k * .12 }); return; }
      const n = +el.dataset.n, o = { v: 0 };
      if (!window.gsap || reduce) { el.textContent = n.toLocaleString('fr-FR'); return; }
      gsap.to(o, { v: n, duration: 2.4, delay: k * 0.12, ease: 'power4.out', onUpdate: () => { el.textContent = Math.round(o.v).toLocaleString('fr-FR'); } });
    });
  }

  /* ---------- boucle : défilement → film, puis transition pilotée par le défilement ---------- */
  let S = 0, Se = 0, attenteT = 0, lastT = performance.now();
  let majTerrainBoucle = null;   // définie plus bas (SECTION terrain) ; reste null si la section est absente
  const plage = () => film.offsetHeight - innerHeight;
  const yDe = (s) => film.offsetTop + (s / D) * plage();
  window.__yDe = yDe; window.__film = { FIN, D, S0, NK, SB, SEND, P1, P2, PE, VIDEO, T1, REV_DUREE };   // pour les tests
  window.__rev = rev;   // pour les tests : état de la révélation automatique
  window.__sAtP = (q) => sAtP(q);   // pour les tests

  function loop(now) {
    const dt = Math.min(64, now - lastT) / 1000; lastT = now;
    S = clamp((scrollY - film.offsetTop) / plage()) * D;
    // tant que la transition est en cours (ou se rejoue à l'envers après une remontée rapide), le film reste sur sa
    // dernière image : le détouré correspond toujours à ce qui est affiché
    const Sf = Se > FIN + 0.001 && !reduce ? FIN : Math.min(S, FIN);
    // révélation automatique : son horloge plafonne le film tant qu'elle n'a pas rejoint la position du défilement
    const hRev = revelation(now, dt, S, VIDEO ? timeAt(Sf) : T1, VIDEO ? ready : true);
    let p = Math.min(pAt(Sf), hRev / T1), auBout = p >= NK - 0.001;
    if (VIDEO) {
      const target = Math.min(timeAt(Sf), hRev);
      if (rev.saut) { rev.saut = false; cur = target; }   // page déjà plus bas au chargement : pas de rattrapage depuis 0
      cur += (target - cur) * (1 - Math.pow(0.8, dt * 60));
      if (Math.abs(target - cur) < 0.0005) cur = target;
      const visee = ready ? (target >= T_END && T_END - cur < 0.02 ? v.duration - 0.001 : Math.min(v.duration - 0.001, cur)) : 0;
      if (ready && !seeking && Math.abs(v.currentTime - visee) > 0.008) { seeking = true; v.currentTime = visee; }
      p = pAtT(cur);
      auBout = ready && !seeking && v.currentTime >= T_END - 0.004;   // la vidéo montre vraiment la dernière image
    }
    const sousFilm = scrollY > film.offsetTop + plage() + 4;   // la scène n'est plus à l'écran
    if (reduce) Se = S < FIN ? S : S < P2 ? SB : SEND;
    else if (S < FIN && Se <= FIN + 0.001) Se = S;
    else if (sousFilm) Se = SEND;                                // rien ne se voit : la transition est posée finie
    else {
      const cible = S < FIN ? FIN : progAt(S);
      const pret = auBout || Se > FIN + 0.001;                    // attend que la vidéo montre la dernière image
      if (cible < Se) Se = Math.max(cible, Se - 4 * dt);          // en arrière : rythme plafonné, rien ne saute
      else if (pret) {
        // en avant : 2,4 unités/s au plus (rien ne saute, peu de retard sur le geste) ; si la page quitte déjà la scène,
        // le départ se termine vite
        const vit = S >= D - 0.05 ? 4 : 2.4;
        Se = Math.min(cible, Math.max(Se, FIN) + vit * dt);
      }
      // (aucun « retour sur les chiffres » automatique : en allers-retours au pavé tactile, il se bat avec le geste de
      // l'utilisateur et fait clignoter la scène)
    }
    if (typeof window.__seForce === 'number') Se = window.__seForce;   // tests : état de la transition imposé
    // fondu vers la 1re photo : cible selon le seuil, durée fixe 0,7 s (instantané si la page a sauté hors de la scène)
    // la photo ne peut s'afficher que si la scène « terrain » est fixée à l'écran : sinon (remontée rapide) le fondu
    // repart aussitôt vers le produit, vite — jamais d'écran vide entre les deux. Sans section « terrain » : le produit
    // se fond dans le fond de la page.
    const fixee = secTerrain ? scrollY > secTerrain.offsetTop : true;
    const passeCible = Se - SB > 1.32 && fixee ? 1 : 0;
    const versPhoto = passeCible > passe, duree = versPhoto ? 1.1 : fixee ? 0.6 : 0.25;
    if (reduce || (sousFilm && Se >= SEND - 0.001)) passe = passeCible; else passe = clamp(passe + clamp(passeCible - passe, -dt / duree, dt / duree));
    frames(p);
    plateau.style.setProperty('--z', zoomAt(p).toFixed(4));
    trans(Se, p, now, dt);
    if (majTerrainBoucle) majTerrainBoucle(passe);
    // interface du film
    const enFilm = S < FIN - 0.05 && Se <= FIN + 0.05;
    chap.style.opacity = enFilm ? 1 : 0; chap.style.pointerEvents = enFilm ? '' : 'none';
    ombre.classList.toggle('on', enFilm && p > 2.4);
    const c = clamp(Math.round(p - 1), 0, 6);
    if (p > 0.5) setChapter(c);
    const ci = VIDEO ? Math.floor(p + 0.5) - 1 : Math.floor(p + 0.15) - 1;
    const vis = enFilm && ci >= 0 && ci <= 5 && (VIDEO ? p >= ci + 0.5 && p <= ci + 1.32 : p >= ci + 0.85 && p <= ci + 1.6);
    showLeg(Math.max(0, Math.min(5, ci)), vis);
    intro.style.opacity = (1 - sstep(range(S, 0.1, 0.55))).toFixed(3);
    intro.style.transform = `translate(-50%,-50%) translateY(${(-24 * range(S, 0, 0.55)).toFixed(1)}px)`;
    // « Faire défiler » : au chargement, puis de nouveau pendant la pause sur les chiffres
    const attente = !reduce && Math.abs(Se - SB) < 0.002 && S >= P1 - 0.05 && S <= P2;
    if (attente && !attenteT) attenteT = now; if (!attente) attenteT = 0;
    if (S > 0.04) indice.style.opacity = attente && now - attenteT > 700 ? 1 : 0;
    // barre de progression de toute la page (HTML de la SECTION commun)
    bar.style.transform = `scaleX(${clamp(scrollY / (document.documentElement.scrollHeight - innerHeight)).toFixed(4)})`;
    window.__produit = { S, Se, p, verrou: false, cur, vt: VIDEO && ready ? v.currentTime : -1, rev: rev.etat, h: rev.h };
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);

  // chapitre 1 = haut de page (fin de la révélation) ; les autres : un peu après l'image clé du chapitre
  chapA.forEach((a) => a.addEventListener('click', (e) => {
    e.preventDefault(); const ch = +a.dataset.ch; allerA(yDe(ch === 0 ? 0 : sAtP(ch + 1.2)));
  }));

  // ===== SECTION film : fin =====

  // ===== SECTION terrain : début =====
  // photos en situation ; dépend de la boucle du film : majTerrainBoucle(passe)
  /* ---------- la première photo sort du fond pendant que le produit traverse l'objectif, puis chaque scène monte par
     le bas avec un bord fondu (jamais de fondu enchaîné : deux produits en transparence), la précédente s'assombrit ;
     un mot par scène (mécanique « Sur la route » de la variante véhicule) ---------- */
  const terrain = $('#terrain');
  if (terrain) {
  const terrainScene = $('.terrain__scene');
  // hors d'usage, la scène est retirée du rendu (display: none) et pas seulement cachée : elle chevauche la fin du film,
  // et Chrome dessine son grand calque transparent en NOIR pendant le défilement (bande noire qui coupe le bas de
  // l'écran en remontant)
  const montrer = (el, oui) => { const d = oui ? 'block' : 'none'; if (el.style.display !== d) el.style.display = d; };
  const scs = $$('.sc'), scImgs = scs.map((x) => x.firstElementChild), tts = $$('.tt'), traitsT = $$('.terrain__traits li');
  const teVoile = $('.terrain__voile'), teTitre = $('.terrain__titre'), teTraits = $('.terrain__traits'), teTextes = $('.terrain__textes');
  const NT = scs.length, ENTREE = 0.16;
  let ttOn = -2;
  // e = sortie du fond de la 1re photo : elle suit la MÊME horloge que le départ (Se), juste après la disparition du produit
  const majTerrain = (prog, eFilm) => {
    const e = prog > 0 ? sstep(eFilm) : 0;
    montrer(terrainScene, e > 0.002 || prog > ENTREE);
    const q = range(prog, ENTREE, 0.97) * (NT - 1);
    const montee = (i) => (i === 0 ? e : sstep(range(q, i - 0.7, i - 0.04)));
    scs.forEach((sc, i) => {
      const a = montee(i), couverte = i < NT - 1 && montee(i + 1) >= 1;   // entièrement recouverte par la suivante
      montrer(sc, a > 0.002 && !couverte);
      if (i === 0) sc.style.opacity = e.toFixed(3);
      else {
        sc.style.opacity = a > 0 ? 1 : 0;
        const b = (a * 118 - 18).toFixed(2);
        const mk = a >= 1 ? 'none' : `linear-gradient(0deg,#000 ${b}%,transparent ${(+b + 18).toFixed(2)}%)`;
        sc.style.webkitMaskImage = mk; sc.style.maskImage = mk;
      }
      const suivante = i < NT - 1 ? sstep(range(q, i + 0.3, i + 0.96)) : 0;
      const entree = i === 0 ? e : a, tenue = clamp(q - i + 0.05, 0, 1);
      // la 1re photo arrive dans le mouvement du départ (elle se pose en perdant son flou) ; les suivantes montent par le bas
      const s0 = i === 0 ? 1.16 - 0.16 * entree + 0.04 * tenue : 1.14 - 0.14 * entree + 0.04 * tenue;
      scImgs[i].style.transform = `scale(${s0.toFixed(4)}) translateY(${(i ? (1 - a) * 6 : 0).toFixed(2)}%)`;
      const f = [];
      if (i === 0 && e < 0.999) f.push(`blur(${((1 - e) * 28).toFixed(2)}px)`);
      if (suivante > 0.01) f.push(`brightness(${(1 - 0.6 * suivante).toFixed(3)})`);
      scImgs[i].style.filter = f.length ? f.join(' ') : 'none';
    });
    // les textes s'effacent avant que la section « chiffres » n'arrive par-dessus (jamais deux titres empilés)
    const sortie = 1 - sstep(range(prog, 0.9, 0.98));
    teVoile.style.opacity = e.toFixed(3);
    teTitre.style.opacity = (e * sortie).toFixed(3);
    teTraits.style.opacity = (e * sortie).toFixed(3);
    teTextes.style.opacity = sortie.toFixed(3);
    traitsT.forEach((x, i) => x.style.setProperty('--p', (i === 0 ? e : clamp(q - i + 0.6, 0, 0.6) / 0.6).toFixed(3)));
    const k = e < 0.6 ? -1 : Math.min(NT - 1, Math.max(0, Math.round(q)));   // 1er mot dès que la photo est là
    if (k !== ttOn) { tts.forEach((r, i) => { r.classList.toggle('on', i === k); r.classList.toggle('passe', k >= 0 && i < k); }); ttOn = k; }
  };
  // mouvement réduit : mêmes scènes, mais elles se remplacent d'un coup (aucun fondu, aucun zoom)
  const majTerrainFixe = (prog) => {
    const k = prog < 0.02 ? -1 : Math.min(NT - 1, Math.floor(range(prog, 0.02, 0.97) * NT));
    montrer(terrainScene, k >= 0);
    scs.forEach((sc, i) => { sc.style.opacity = i === k ? 1 : 0; montrer(sc, i === k); scImgs[i].style.transform = 'none'; });
    const vu = k >= 0 && prog < 0.95 ? 1 : 0;
    teVoile.style.opacity = k >= 0 ? 1 : 0; teTitre.style.opacity = vu; teTraits.style.opacity = vu; teTextes.style.opacity = vu;
    traitsT.forEach((x, i) => x.style.setProperty('--p', i <= k ? 1 : 0));
    if (k !== ttOn) { tts.forEach((r, i) => r.classList.toggle('on', i === k)); ttOn = k; }
  };
  // appelée par la boucle du film à chaque image (progression lue sur la position réelle : jamais d'état périmé après
  // un saut d'ancre, contrairement aux événements de ScrollTrigger)
  let teProg = -9, teE = -9;
  majTerrainBoucle = (eFilm) => {
    const prog = clamp((scrollY - terrain.offsetTop) / (terrain.offsetHeight - innerHeight), -0.01, 1);
    if (Math.abs(prog - teProg) < 1e-5 && Math.abs(eFilm - teE) < 1e-4) return;
    teProg = prog; teE = eFilm;
    if (reduce) majTerrainFixe(prog); else majTerrain(prog, eFilm);
  };
  }

  // ===== SECTION terrain : fin =====

  // ===== SECTION images : début =====
  // carrousel
  if ($('#images')) {
  const vuPiste = $('#vuPiste'), vuImgs = $$('.vu__img'), vuTraits = $$('#vuTraits li'), vuF = $$('.vu__f');
  let vuI = 0;
  const vuVa = (i) => {
    vuI = clamp(i, 0, vuImgs.length - 1);
    const pas = vuImgs[0].offsetWidth + parseFloat(getComputedStyle(vuPiste).columnGap || 20);
    vuPiste.style.transform = `translateX(${(-vuI * pas).toFixed(1)}px)`;
    vuImgs.forEach((f, k) => f.classList.toggle('on', k === vuI));
    vuTraits.forEach((l, k) => l.classList.toggle('on', k === vuI));
    vuF[0].disabled = vuI === 0; vuF[1].disabled = vuI === vuImgs.length - 1;
  };
  vuF.forEach((b) => b.addEventListener('click', () => vuVa(vuI + +b.dataset.d)));
  vuTraits.forEach((l, k) => l.firstElementChild.addEventListener('click', () => vuVa(k)));
  vuImgs.forEach((f, k) => f.addEventListener('click', () => { if (k !== vuI) vuVa(k); }));
  let vuX = null;
  vuPiste.addEventListener('pointerdown', (e) => { vuX = e.clientX; });
  addEventListener('pointerup', (e) => { if (vuX === null) return; const d = e.clientX - vuX; vuX = null; if (Math.abs(d) > 50) vuVa(vuI + (d < 0 ? 1 : -1)); });
  addEventListener('resize', () => vuVa(vuI));
  vuVa(0);
  }

  // ===== SECTION images : fin =====

  // ===== SECTION chiffres : début =====
  // tuiles
  if ($('#chiffres')) {
  if (window.gsap && !reduce) {
    gsap.from('.tuile', { y: 36, opacity: 0, duration: .9, ease: 'power3.out', stagger: .06, scrollTrigger: { trigger: '.grille', start: 'top 82%', once: true } });
    if ($('#pileNiv')) gsap.fromTo('#pileNiv', { width: '0%' }, { width: '100%', duration: 1.8, ease: 'power2.inOut', scrollTrigger: { trigger: '.t-autonomie', start: 'top 80%', once: true } });
  } else if ($('#pileNiv')) $('#pileNiv').style.width = '100%';
  }

  // ===== SECTION chiffres : fin =====

  // ===== SECTION finitions : début =====
  // NOMS : nom affiché de chaque finition (clés = data-f des boutons et des images)
  if ($('#finitions')) {
  const fiImgs = $$('.fi__vue img'), fiNom = $('#fiNom'), NOMS = { graphite: 'Finition 1', argent: 'Finition 2', ardoise: 'Finition 3' };
  $$('.fi__choix button').forEach((b) => b.addEventListener('click', () => {
    const f = b.dataset.f;
    $$('.fi__choix button').forEach((x) => x.setAttribute('aria-checked', x === b));
    fiImgs.forEach((im) => im.classList.toggle('on', im.dataset.f === f));
    fiNom.textContent = NOMS[f];
  }));
  }

  // ===== SECTION finitions : fin =====

  // ===== SECTION comparer : début =====
  // MODELES : une fiche par colonne (clés = data-m des colonnes de index.html) ; l = lignes [caractéristique, valeur]
  const MODELES = {
    produit: { nom: 'Produit', prix: 'À partir de 0\u00a0000\u00a0€', l: [['Caractéristique 1', 'Valeur'], ['Caractéristique 2', 'Valeur'], ['Caractéristique 3', 'Valeur'], ['Caractéristique 4', 'Valeur'], ['Caractéristique 5', 'Valeur'], ['Caractéristique 6', '—'], ['Caractéristique 7', 'Valeur']] },
    pro: { nom: 'Produit Pro', prix: 'À partir de 0\u00a0000\u00a0€', l: [['Caractéristique 1', 'Valeur'], ['Caractéristique 2', 'Valeur plus élevée'], ['Caractéristique 3', 'Valeur plus élevée'], ['Caractéristique 4', 'Valeur plus élevée'], ['Caractéristique 5', 'Valeur plus élevée'], ['Caractéristique 6', 'Inclus'], ['Caractéristique 7', 'Valeur']] },
  };
  $$('.co__col').forEach((col) => {
    const fiche = $('.co__fiche', col);
    const rend = () => {
      const m = MODELES[col.dataset.m];
      fiche.innerHTML = `<p class="co__nom">${m.nom}</p><p class="co__prix">${m.prix}</p><dl>${m.l.map(([a, b]) => `<dt>${a}</dt><dd>${b}</dd>`).join('')}</dl><a class="pastille" href="#acheter" data-modele="${m.nom}">Acheter</a>`;
    };
    rend();
  });

  // ===== SECTION comparer : fin =====

  // ===== SECTION acheter : début =====
  // Demande de commande (le site n'encaisse rien), sans aucune fausse confirmation :
  // data-envoi="https://…" sur le <form> = envoi réel (POST, FormData ; JSON avec data-format="json"), états « Envoi… »,
  // succès (accusé #acOk) ou erreur (message, bouton réactivé) ; sans data-envoi = e-mail prérempli vers data-email.
  const acForm = $('#acForm');
  if (acForm) {
    const btn = $('button[type=submit]', acForm), btxt = $('span', btn), etat = $('#acEtat'), texteBouton = btxt.textContent;
    const adresse = () => acForm.dataset.email || ($('a[href^="mailto:"]') || { href: 'mailto:' }).href.slice(7).split('?')[0];
    const dire = (html, sorte) => { etat.innerHTML = html; etat.dataset.sorte = sorte || ''; etat.hidden = !html; };
    // libellé affiché de chaque champ (légende du groupe ou texte du label, sans la mention entre parenthèses)
    const libelle = (nom) => {
      const el = acForm.querySelector(`[name="${nom}"]`), fs = el.closest('fieldset');
      return ((fs ? $('legend', fs) : $('span', el.closest('label'))) || { textContent: nom }).textContent.replace(/\(.*\)/, '').trim();
    };
    // les boutons « Acheter » du comparatif présélectionnent leur modèle
    document.addEventListener('click', (e) => {
      const a = e.target.closest('[data-modele]'); if (!a) return;
      const r = acForm.querySelector(`input[name=modele][value="${a.dataset.modele}"]`); if (r) r.checked = true;
    });
    acForm.addEventListener('input', (e) => e.target.removeAttribute('aria-invalid'));
    acForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (btn.disabled) return;
      const bad = $$('[required]', acForm).filter((el) => !el.value.trim() || !el.checkValidity());
      bad.forEach((el) => el.setAttribute('aria-invalid', 'true'));
      if (bad.length) { dire('Indiquez votre nom et une adresse e-mail valide.', 'erreur'); bad[0].focus(); return; }
      const champs = [...new FormData(acForm)].map(([k, v]) => [libelle(k), k, String(v).trim()]);
      const nom = (champs.find((c) => c[1] === 'nom') || [, , ''])[2], mail = adresse();
      const objet = `${acForm.dataset.objet || 'Demande depuis le site'}${nom ? ' — ' + nom : ''}`;
      if (!acForm.dataset.envoi) {
        const corps = champs.filter((c) => c[2]).map((c) => `${c[0]} : ${c[2]}`).join('\r\n');
        const lien = `mailto:${mail}?subject=${encodeURIComponent(objet)}&body=${encodeURIComponent(corps)}`;
        dire(`Votre messagerie s'ouvre avec votre demande… Rien ne s'ouvre ? Écrivez à <a href="${lien}">${mail}</a>.`, 'messagerie');
        const lienCache = document.createElement('a'); lienCache.href = lien; lienCache.hidden = true;
        document.body.appendChild(lienCache); lienCache.click(); lienCache.remove();
        return;
      }
      dire(''); btn.disabled = true; btn.setAttribute('aria-busy', 'true'); btxt.textContent = 'Envoi…';
      try {
        let body, headers = { Accept: 'application/json' };
        if (acForm.dataset.format === 'json') { body = JSON.stringify(Object.fromEntries([...champs.map((c) => [c[1], c[2]]), ['objet', objet]])); headers['Content-Type'] = 'application/json'; }
        else { body = new FormData(); champs.forEach((c) => body.append(c[1], c[2])); body.append('objet', objet); }
        const r = await fetch(acForm.dataset.envoi, { method: 'POST', body, headers });
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        acForm.hidden = true; const ok = $('#acOk'); ok.hidden = false; ok.focus({ preventScroll: true });
      } catch (err) {
        btn.disabled = false; btn.setAttribute('aria-busy', 'false'); btxt.textContent = texteBouton;
        dire(`L'envoi n'a pas abouti. Réessayez dans un instant, ou écrivez à <a href="mailto:${mail}">${mail}</a>.`, 'erreur');
      }
    });
  }
  // ===== SECTION acheter : fin =====
})();
