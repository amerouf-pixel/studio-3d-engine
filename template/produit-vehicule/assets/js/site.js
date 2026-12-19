/* Gabarit « produit-vehicule » · comportement de la page
   Un véhicule (ou un produit qu'on vient essayer) révélé en studio : film en 4 plans piloté par le défilement
   (révélation, profil, arrière, montée au-dessus), relais vers un calque détouré, mot géant derrière le véhicule,
   chiffres clés, pause de lecture, départ du véhicule ; puis Sur la route, Intérieur, Versions et Essai.
   Chaque section est délimitée par les mêmes repères que dans index.html et site.css (« SECTION nom : début / fin »)
   et ne plante pas si son HTML est absent.
   Toutes les sections lisent la position réelle du défilement à chaque image (boucle commune en bas du fichier) :
   jamais d'état périmé après un saut d'ancre ou un rechargement. Le défilement n'est jamais bloqué ni forcé.
   RÉVÉLATION AUTOMATIQUE : le plan 1 (le véhicule sort du noir) se joue SEUL au chargement, sans défiler ; tout le reste
   (plans 2 à 4, transition finale, sections) reste piloté par le défilement. En haut de page = fin du plan 1. */
(() => {
  // ===== SECTION commun : début =====
  gsap.registerPlugin(ScrollTrigger);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const range = (p, a, b) => clamp((p - a) / (b - a));
  const sstep = (x) => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); };
  const outCubic = (t) => 1 - Math.pow(1 - clamp(t), 3);
  const racine = document.documentElement;
  const cssVar = (nom) => getComputedStyle(racine).getPropertyValue(nom).trim();

  // couleur de la barre du navigateur = fond du thème (sombre ou clair)
  const metaTheme = $('meta[name="theme-color"]');
  if (metaTheme && cssVar('--fond')) metaTheme.content = cssVar('--fond');

  // défilement lissé (Lenis, copie locale), relié au ticker de GSAP
  let lenis = null;
  if (!reduce && window.Lenis) {
    lenis = new Lenis({ lerp: 0.09, smoothWheel: true });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add((t) => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }

  // calque propre (will-change) seulement pendant qu'un élément bouge : jamais en permanence sur un élément caché
  const calque = (el, on, props = 'transform, opacity') => { const w = on ? props : ''; if (el._wc !== w) { el._wc = w; el.style.willChange = w; } };
  // élément vraiment caché (visibility) tant qu'il n'a rien à montrer
  const montre = (el, on) => { if (el._vu !== on) { el._vu = on; el.style.visibility = on ? '' : 'hidden'; } };
  // format des nombres en français ; une valeur provisoire à 0 garde son nombre de chiffres (« 000 », « 0,0 »)
  const formatN = (txt, d) => new Intl.NumberFormat('fr-FR', { minimumFractionDigits: d, maximumFractionDigits: d,
    minimumIntegerDigits: +txt === 0 ? clamp(String(txt).split('.')[0].length, 1, 21) : 1 });
  const mobileVue = matchMedia('(max-width:860px), (max-aspect-ratio:1/1)');

  // chaque section ajoute ici sa mesure (positions, refaites au redimensionnement) et sa mise à jour à chaque image
  const aMesurer = [], aChaqueImage = [];
  const mesurer = () => aMesurer.forEach((f) => f());
  const hautDe = (el) => el.getBoundingClientRect().top + scrollY;
  // lien entre sections : la section essai y range choisirVersion(nom), appelée par le bouton de la section versions
  const liens = {};
  // ===== SECTION commun : fin =====


  // ===== SECTION film : début =====
  const film = $('#film');
  if (film) {
    const v = $('#v'), plateau = $('#plateau'), calqueFin = $('#calque'), occl = $('#occl');
    const intro = $('#intro'), veil = $('#veil'), mot = $('#mot'), source = $('#source'), chiffres = $$('.chiffre', film);
    const cap = $('#cap'), capN = $('#capN'), capT = $('#capT');
    const piste = $('#piste'), pisteI = $$('i', piste), trainee = $('#trainee'), flouV = $('#flouV');
    const count = $('#count'), countN = $('#countN'), hint = $('#hint'), nav = $('#nav'), navA = $$('a', nav);

    // Carte de vitesse du film (scripts/objet_carte_temps.py) : U[i] = part du défilement atteinte à l'image i.
    // Calculée sur le mouvement mesuré image par image (lissé) : les passages presque immobiles défilent plus vite,
    // les grands mouvements plus lentement → caméra continue, aucun palier. Une valeur par image du film.
    // (Valeurs ci-dessous : réglage de référence, film de 463 images à 24 i/s, révélation ×2,4. À remplacer pour chaque film.)
    const U = [0.0,0.00151,0.00302,0.00454,0.00605,0.00756,0.00907,0.01058,0.01209,0.01361,0.01512,0.01663,0.01814,0.01965,0.02116,0.02268,0.02419,0.0257,0.02721,0.02872,0.03023,0.03175,0.03326,0.03477,0.03628,0.03779,0.0393,0.04082,0.04233,0.04384,0.04535,0.04686,0.04837,0.04989,0.0514,0.05291,0.05442,0.05593,0.05744,0.05896,0.06047,0.06198,0.06349,0.065,0.06651,0.06803,0.06954,0.07105,0.07256,0.07407,0.07559,0.0771,0.07861,0.08012,0.08163,0.08314,0.08466,0.08617,0.08768,0.08919,0.0907,0.09221,0.09373,0.09524,0.09675,0.09826,0.09977,0.10128,0.1028,0.10431,0.10582,0.10733,0.10884,0.11035,0.11187,0.11338,0.11489,0.1164,0.11791,0.11942,0.12094,0.12245,0.12396,0.12547,0.12698,0.12849,0.13001,0.13152,0.13303,0.13454,0.13605,0.13756,0.13908,0.14059,0.1421,0.14361,0.14512,0.14663,0.14814,0.14964,0.15115,0.15264,0.15414,0.15563,0.15711,0.15858,0.16004,0.16148,0.16292,0.16434,0.16574,0.16713,0.16851,0.16988,0.17125,0.17261,0.17398,0.17536,0.17677,0.1782,0.17968,0.18121,0.18279,0.18444,0.18617,0.18798,0.18988,0.19187,0.19397,0.19616,0.19846,0.20085,0.20336,0.20596,0.20865,0.21144,0.21432,0.21727,0.2203,0.2234,0.22656,0.22977,0.23303,0.23633,0.23967,0.24303,0.24642,0.24982,0.25325,0.25668,0.26012,0.26357,0.26702,0.27048,0.27394,0.2774,0.28086,0.28433,0.28779,0.29125,0.29472,0.29818,0.30165,0.30511,0.30858,0.31204,0.3155,0.31897,0.32243,0.32589,0.32935,0.33281,0.33627,0.33972,0.34317,0.34661,0.35004,0.35347,0.35688,0.36027,0.36364,0.36699,0.37031,0.37359,0.37683,0.38002,0.38316,0.38623,0.38924,0.39218,0.39504,0.39782,0.40052,0.40313,0.40565,0.40808,0.41042,0.41268,0.41484,0.41692,0.41892,0.42083,0.42267,0.42442,0.4261,0.42771,0.42925,0.43071,0.43211,0.43344,0.43471,0.43592,0.43706,0.43815,0.43919,0.44018,0.44112,0.44202,0.44288,0.44371,0.44451,0.44528,0.44603,0.44677,0.44749,0.44821,0.44893,0.44965,0.45038,0.45112,0.45188,0.45266,0.45347,0.45431,0.45519,0.4561,0.45706,0.45807,0.45914,0.46026,0.46144,0.4627,0.46402,0.46542,0.46689,0.46845,0.47011,0.47185,0.47369,0.47563,0.47767,0.47982,0.48208,0.48444,0.48691,0.48949,0.49216,0.49493,0.4978,0.50075,0.50378,0.50688,0.51005,0.51327,0.51654,0.51985,0.52319,0.52657,0.52996,0.53338,0.53681,0.54024,0.54369,0.54714,0.5506,0.55406,0.55752,0.56098,0.56445,0.56791,0.57138,0.57484,0.5783,0.58177,0.58523,0.5887,0.59216,0.59562,0.59908,0.60254,0.606,0.60945,0.61289,0.61632,0.61974,0.62315,0.62653,0.62989,0.63321,0.6365,0.63973,0.64291,0.64603,0.64907,0.65202,0.65489,0.65765,0.66031,0.66286,0.66529,0.66761,0.66982,0.6719,0.67388,0.67576,0.67753,0.67921,0.6808,0.68231,0.68375,0.68513,0.68644,0.6877,0.68891,0.69008,0.6912,0.69228,0.69332,0.69433,0.69532,0.69627,0.69721,0.69813,0.69904,0.69994,0.70086,0.70179,0.70275,0.70376,0.70482,0.70595,0.70718,0.7085,0.70994,0.7115,0.71321,0.71506,0.71706,0.71922,0.72153,0.72398,0.72658,0.72931,0.73216,0.73512,0.73817,0.74131,0.74452,0.74778,0.7511,0.75445,0.75783,0.76124,0.76466,0.7681,0.77154,0.77499,0.77845,0.78191,0.78537,0.78884,0.7923,0.79577,0.79923,0.8027,0.80616,0.80962,0.81309,0.81655,0.82002,0.82348,0.82695,0.83041,0.83387,0.83734,0.8408,0.84427,0.84773,0.8512,0.85466,0.85812,0.86159,0.86505,0.86852,0.87198,0.87544,0.8789,0.88236,0.88582,0.88927,0.89272,0.89615,0.89958,0.903,0.9064,0.90979,0.91315,0.91648,0.91977,0.92303,0.92624,0.92941,0.93251,0.93555,0.93852,0.94142,0.94423,0.94697,0.94961,0.95217,0.95463,0.95699,0.95926,0.96143,0.96351,0.96548,0.96737,0.96916,0.97085,0.97246,0.97398,0.97542,0.97678,0.97805,0.97926,0.9804,0.98147,0.98248,0.98344,0.98435,0.98522,0.98604,0.98683,0.98759,0.98833,0.98904,0.98974,0.99042,0.99109,0.99174,0.99239,0.99304,0.99368,0.99432,0.99495,0.99559,0.99622,0.99685,0.99748,0.99811,0.99874,0.99937,1.0];
    const FPS = 24, NI = U.length - 1;
    const T_END = NI / FPS;         // temps de la dernière image (vue du dessus), en secondes
    // Le plan 1 (révélation dans le noir) est joué par la révélation automatique (plus bas) : plus aucun défilement
    // « vide » au début, le défilement commence au plan 2.
    // T1 = temps du film à la fin du plan 1 = début du plan 2, avant son fondu (image 115 du film de référence :
    // `objet_montage_fondu.py` imprime le début de chaque plan, en images ; ÷ 24 pour des secondes)
    const T1 = 115 / FPS;
    // U1 = part de la carte U atteinte en T1 : le défilement parcourt U1 → 1 (la carte U elle-même ne change pas)
    const U1 = (() => { const f = clamp(T1 * FPS, 0, NI), i = Math.min(NI - 1, Math.floor(f)); return U[i] + (U[i + 1] - U[i]) * (f - i); })();
    const FIN = 7.9;                // écran où le film se termine (depuis le début du plan 2) : la vue du dessus enchaîne sur la transition
    const D = FIN + 2.8;            // écrans de défilement de la section (elle fait D + 1 écrans de haut)
    film.style.height = `${(D + 1) * 100}vh`;   // même valeur que .film { height: 1170vh } dans site.css
    // Transition finale pilotée par le défilement, avec une PAUSE sur les chiffres (on a le temps de les lire) :
    //   FIN → P1 : relais, studio qui s'efface, mot, recul, chiffres | P1 → P2 : rien ne bouge | P2 → D : le véhicule part
    const P1 = FIN + 1.3, P2 = FIN + 2.2;
    // progression Se de la transition : chiffres affichés (SB) | fin du départ (SEND)
    const SB = FIN + 2.4, SEND = FIN + 3.25;
    const progAt = (s) => s <= FIN ? s : s <= P1 ? FIN + (s - FIN) / (P1 - FIN) * (SB - FIN) : s <= P2 ? SB : SB + Math.min(1, (s - P2) / (D - P2)) * (SEND - SB);
    // rythme plafonné de Se (unités par seconde) : en avant seulement quand la vidéo montre sa dernière image
    const AVANCE = 1.6, RETOUR = 3.0;
    // chapitres : fenêtre de la légende en secondes de film (a → b), libellé, phrase
    const CH = [
      { a: 3.4, b: 6.3, n: '01 / Révélation', p: 'Une phrase factuelle sur ce qui rend le produit unique, dite pendant la révélation.' },
      { a: 8.3, b: 10.9, n: '02 / Profil', p: 'Une phrase chiffrée sur la silhouette vue de profil : longueur, hauteur, 000 unité.' },
      { a: 13.1, b: 15.7, n: '03 / Arrière', p: 'Une phrase chiffrée sur ce que montre l’arrière : rangement, capacité, 000 unité.' },
      { a: 17.4, b: 99, n: '04 / Au-dessus', p: 'Une phrase sur ce qu’on ne voit que d’en haut : toit, surface, 000 unité.' },
    ];
    const BORNES = [7.3, 12.0, 16.6];        // temps (s) où le menu et le compteur passent au chapitre suivant
    const CLICS = [T1, 9.7, 14.4, 18.9];     // temps (s) visé par un clic sur chaque chapitre du menu (T1 = haut de page)
    // écran portrait : le dernier plan grossit pendant la montée au-dessus, la bande fondue s'efface en même temps
    const ZOOM_M = 2.5, ZOOM_T = [14.4, 19.2], BANDE_T = [14.4, 18.4];

    // défilement s (écrans) → temps du film : s = 0 → T1 (fin de la révélation), s = FIN → dernière image
    const timeAt = (s) => {
      if (s <= 0) return T1; if (s >= FIN) return T_END;
      const u = U1 + (s / FIN) * (1 - U1);
      let lo = 0, hi = NI;
      while (hi - lo > 1) { const m = (lo + hi) >> 1; if (U[m] <= u) lo = m; else hi = m; }
      return (lo + (u - U[lo]) / Math.max(1e-6, U[hi] - U[lo])) / FPS;
    };
    const sAt = (t) => { const f = clamp(t * FPS, 0, NI), i = Math.min(NI - 1, Math.floor(f)); return clamp((U[i] + (U[i + 1] - U[i]) * (f - i) - U1) / (1 - U1)) * FIN; };
    const chAt = (t) => { let i = 0; while (i < BORNES.length && t >= BORNES[i]) i++; return i; };
    const portrait = matchMedia('(max-aspect-ratio: 1/1)');
    const zoomAt = (t) => (portrait.matches ? 1 + (ZOOM_M - 1) * sstep(range(t, ZOOM_T[0], ZOOM_T[1])) : 1);

    // mesures (refaites au redimensionnement) : position de la section, recul du plan (--recul change en portrait)
    let filmTop = 0, filmCourse = 1, reculCss = 1;
    aMesurer.push(() => { filmTop = hautDe(film); filmCourse = Math.max(1, film.offsetHeight - innerHeight); reculCss = parseFloat(cssVar('--recul')) || 1; });
    const yDe = (s) => filmTop + (s / D) * filmCourse;

    // mot d'intro en tracés : chaque lettre se dessine, puis le trait se pose (couleurs prises dans le thème)
    const introP = $$('path', intro);
    introP.forEach((p) => { const L = p.getTotalLength(); p.style.strokeDasharray = `${L} ${L}`; p.style.strokeDashoffset = reduce ? 0 : L; });
    if (!reduce) {
      gsap.timeline({ delay: 0.3 })
        .to(introP, { strokeDashoffset: 0, duration: 2.2, ease: 'power2.inOut', stagger: 0.09 })
        .fromTo(introP, { stroke: cssVar('--intro-trait') }, { stroke: cssVar('--intro-pose'), duration: 1.4, ease: 'power2.out', stagger: 0.09 }, 0.9);
    }
    // mot géant découpé en lettres : chaque lettre a son propre départ, du centre vers les bords
    const motL = [...mot.textContent].map((c) => { const s = document.createElement('span'); s.textContent = c; return s; });
    mot.textContent = ''; motL.forEach((s) => mot.appendChild(s));
    const mid = (motL.length - 1) / 2 || 1;

    let S = -1, target = 0, cur = 0, seeking = false, ready = false, sansFilm = false, curCh = -1, capOn = false, counted = false;
    v.addEventListener('seeked', () => { seeking = false; });
    v.addEventListener('error', () => { if (!ready) sansFilm = true; });
    // le film est chargé en entier (blob) : un serveur local simple ne gère pas les requêtes partielles.
    // Écran portrait : film allégé. Sans film (pas encore tourné), la transition se joue quand même, sans image.
    fetch(portrait.matches ? v.dataset.srcMobile : v.dataset.src)
      .then((r) => { if (!r.ok) throw new Error(`film absent (${r.status})`); return r.blob(); })
      .then((b) => { v.addEventListener('loadeddata', () => { ready = true; }, { once: true }); v.src = URL.createObjectURL(b); })
      .catch(() => { sansFilm = true; });

    /* ---------- révélation automatique du plan 1 (au chargement, sans défiler) ---------- */
    // Le plan 1 (le véhicule sort du noir, ses arêtes s'allument, la lumière du studio monte) se joue SEUL au
    // chargement ; le défilement prend la main au plan 2 (en haut de page = fin du plan 1, temps T1). Jamais de blocage :
    // si on défile pendant la révélation, elle se termine en accéléré (≈ REV_ACCEL s, sans saut d'image), puis le film
    // rejoint la position du défilement. Une seule fois par chargement : remonter en haut = fin de la révélation, jamais
    // le noir. Pas de révélation en mouvement réduit (fin de la révélation affichée d'emblée), ni si la page est déjà plus
    // bas au chargement (rechargement au milieu), ni sans film. Les textes d'ouverture (mot d'intro, indication) ne
    // dépendent que du défilement : ils restent affichés pendant et après la révélation, et partent au premier défilement.
    const REV_ATTENTE = 0.6;          // s après le chargement avant de lancer la révélation (le mot commence à se dessiner)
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
    // temps du film permis par la révélation (Infinity quand elle est finie) ; cible = temps visé par le défilement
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

    function setChapter(i) {
      if (i === curCh) return; curCh = i;
      navA.forEach((a, k) => { a.classList.toggle('on', k === i); a.toggleAttribute('aria-current', k === i); });
      countN.style.transform = 'translateY(-100%)'; countN.style.filter = 'blur(4px)';
      setTimeout(() => {
        countN.textContent = String(i + 1).padStart(2, '0'); countN.style.transition = 'none'; countN.style.transform = 'translateY(100%)';
        requestAnimationFrame(() => { countN.style.transition = ''; countN.style.transform = ''; countN.style.filter = ''; });
      }, 300);
    }
    function showCap(i, on) {
      capOn = on;
      if (on) {
        capN.textContent = CH[i].n; capT.textContent = CH[i].p;
        gsap.fromTo(cap, { opacity: 0, y: 24, filter: 'blur(6px)' }, { opacity: 1, y: 0, filter: 'blur(0px)', duration: 0.9, ease: 'power3.out', overwrite: true });
      } else gsap.to(cap, { opacity: 0, y: -8, duration: 0.35, ease: 'power2.in', overwrite: true });
    }
    function countUp() {
      $$('.n', film).forEach((el, k) => {
        const n = +el.dataset.n, d = +(el.dataset.d || 0), o = { v: 0 }, fmt = formatN(el.dataset.n, d);
        gsap.to(o, { v: n, duration: 2.4, delay: k * 0.12, ease: 'power4.out', onUpdate: () => { el.textContent = fmt.format(o.v); } });
      });
    }

    // chapitre et légende d'après le temps visé à l'écran (révélation automatique, puis défilement) : à chaque image
    function majChapitre(tt, s) {
      const i = chAt(tt), vis = tt >= CH[i].a && tt <= CH[i].b && s < FIN + 0.05;
      if (i !== curCh) { if (capOn) showCap(curCh, false); setChapter(i); }
      if (vis !== capOn) showCap(i, vis);
    }
    // position du défilement dans le film → temps visé par le défilement, menu, compteur, mot d'intro
    function filmUpdate(s) {
      S = s; target = timeAt(s);
      const filmOn = s < FIN;      // menu et compteur masqués dès que le film est fini
      nav.style.opacity = filmOn ? 1 : 0; nav.style.pointerEvents = filmOn ? '' : 'none';
      count.style.opacity = filmOn ? 1 : 0;
      veil.style.opacity = filmOn ? 1 : 0;
      hint.style.opacity = s > 0.04 ? 0 : 1;
      intro.style.opacity = (1 - sstep(range(s, 0.12, 0.7))).toFixed(3);
      intro.style.transform = `translate(-50%,-50%) scale(${(1 + 0.05 * range(s, 0, 0.7)).toFixed(4)})`;
    }

    // TRANSITION depuis la vue du dessus : tout suit UNE seule progression « se » (jamais deux horloges différentes,
    // sinon le véhicule de la vidéo et le véhicule détouré se superposent)
    function trans(s) {
      // mot géant derrière le véhicule : lettre par lettre, du flou au net, du centre vers les bords
      const sortie = 1 - sstep(range(s, FIN + 1.75, FIN + 2.25));
      motL.forEach((l, k) => {
        const d = Math.abs(k - mid) / mid, a = FIN + 0.7 + d * 0.38;
        const p = sstep(range(s, a, a + 0.5));
        l.style.opacity = (p * sortie).toFixed(3);
        l.style.filter = p < 1 ? `blur(${((1 - p) * 14).toFixed(2)}px)` : 'none';
        l.style.transform = `translateY(${((1 - p) * 14).toFixed(2)}%)`;
        calque(l, (p > 0 && p < 1) || (p >= 1 && sortie > 0 && sortie < 1), 'transform, opacity, filter');
      });
      mot.style.transform = `translate(-50%,-50%) scale(${(1.04 - 0.04 * sstep(range(s, FIN + 0.7, FIN + 1.65))).toFixed(4)})`;
      // le véhicule recule (×0,6), les chiffres arrivent
      const k = outCubic(range(s, FIN + 1.25, FIN + 2.05));
      // le véhicule démarre : accélération vers le haut, flou de vitesse vertical, traînée du feu arrière, reflets qui filent
      const r = range(s, FIN + 2.55, FIN + 3.2), dy = 150 * r * r * r, vit = 3 * r * r;  // vit ≈ vitesse relative (0 → 3)
      calqueFin.style.transform = `translateY(${(-dy).toFixed(2)}vh) scale(${(reculCss * zoomAt(T_END) * (1 - 0.4 * k)).toFixed(4)})`;
      calqueFin.style.filter = vit > 0.02 ? 'url(#flouVitesse)' : '';
      calque(calqueFin, (k > 0 && k < 1) || (r > 0 && r < 1), 'transform');
      montre(calqueFin, r < 1);
      flouV.setAttribute('stdDeviation', `0 ${(vit * 9).toFixed(2)}`);
      trainee.style.height = `${(Math.min(1, vit) * 60 + vit * 25).toFixed(1)}%`;
      trainee.style.opacity = Math.min(0.85, vit * 1.1).toFixed(3);
      const po = sstep(range(s, FIN + 2.5, FIN + 2.85)) * (1 - sstep(range(s, FIN + 3.05, FIN + 3.25)));
      piste.style.opacity = po.toFixed(3);
      montre(piste, po > 0);
      const def = 900 * r * r * r * 3.2;
      pisteI.forEach((el, n) => { el.style.transform = `translateY(${((def * (1 + n * 0.15)) % 520).toFixed(1)}px)`; });
      const c = sstep(range(s, FIN + 1.6, FIN + 2.2));
      const cOut = 1 - sstep(range(s, FIN + 2.55, FIN + 3.05));
      chiffres.forEach((el, n) => { el.style.opacity = (c * cOut).toFixed(3); el.style.transform = `translateY(${((1 - c) * (22 + n * 6)).toFixed(1)}px)`; });
      if (s > FIN + 1.6 && !counted) { counted = true; countUp(); }
      source.style.opacity = (sstep(range(s, FIN + 1.9, FIN + 2.4)) * cOut).toFixed(3);
    }

    // à chaque image : le temps du film rattrape la cible (lissage indépendant de la fréquence d'écran)
    let lastAm = -1, Se = 0, lastBa = '', finT0 = null, premier = true;
    const tCharge = performance.now();
    const vidCover = v.parentNode;
    aChaqueImage.push((now, dt, y) => {
      const s = clamp((y - filmTop) / filmCourse) * D;
      if (s !== S) filmUpdate(s);
      // révélation automatique : son horloge plafonne le film tant qu'elle n'a pas rejoint la position du défilement
      const hRev = revelation(now, dt / 1000, S, target, ready);
      const te = Math.min(target, hRev);                 // temps visé : révélation, puis défilement
      // 1re image (au noir si la révélation va se jouer) ; page déjà plus bas au chargement : pas de rattrapage depuis 0
      if (premier || rev.saut) { premier = false; rev.saut = false; cur = te; }
      cur += (te - cur) * (1 - Math.pow(0.8, dt / 16.667));
      if (Math.abs(te - cur) < 0.0005) cur = te;
      majChapitre(te, S);
      // en fin de course, on vise franchement la dernière image (le navigateur s'arrêterait sinon sur l'avant-dernière)
      const visee = ready ? (te >= T_END && T_END - cur < 0.02 ? v.duration - 0.001 : Math.min(v.duration - 0.001, cur)) : 0;
      if (ready && !seeking && Math.abs(v.currentTime - visee) > 0.008) { seeking = true; v.currentTime = visee; }
      // le détouré n'apparaît que lorsque la vidéo montre vraiment la dernière image (celle dont il est tiré),
      // jamais pendant un seek ; ensuite seulement le studio s'efface et le mot peut passer derrière le véhicule
      const fin = S >= FIN && (sansFilm || (ready && !seeking && v.currentTime >= T_END - 0.004));
      if (portrait.matches) {
        plateau.style.transform = `scale(${zoomAt(cur).toFixed(4)})`;
        // la bande fondue s'efface pendant la montée : au relais, vidéo et détouré ont exactement le même bord
        const ba = sstep(range(cur, BANDE_T[0], BANDE_T[1])).toFixed(3);
        if (ba !== lastBa) { lastBa = ba; const mk = `linear-gradient(180deg,rgba(0,0,0,${ba}),#000 16%,#000 78%,rgba(0,0,0,${ba})),linear-gradient(90deg,rgba(0,0,0,${ba}),#000 6%,#000 94%,rgba(0,0,0,${ba}))`; vidCover.style.webkitMaskImage = mk; vidCover.style.maskImage = mk; }
      }
      // TRANSITION FINALE : elle suit le défilement (jamais de page figée ni de retour forcé), avec une pause sur les chiffres
      if (fin && finT0 === null) finT0 = now; if (!fin) finT0 = null;
      const tf = fin ? now - finT0 : 0;
      if (S < FIN) Se = S;
      else {
        if (Se < FIN) Se = FIN;                          // saut d'ancre par-dessus le film : la transition part de FIN
        const cible = progAt(S);
        // page déjà sous le film au chargement (rechargement en bas) : transition posée finie, rien ne se rejoue
        if (now - tCharge < 2500 && y > filmTop + filmCourse + 4) Se = SEND;
        const pret = fin || Se > FIN + 0.001;            // attend que la vidéo montre la dernière image
        if (cible < Se) Se = Math.max(cible, Se - RETOUR * dt / 1000);
        else if (pret) Se = Math.min(cible, Se + AVANCE * dt / 1000);   // rythme plafonné : rien ne saute
      }
      trans(Se);   // état lisible pour les tests (avec la révélation automatique)
      window.__film = { Se, S, cur, te, vt: ready ? v.currentTime : -1, rev: rev.etat, h: rev.h, T1, REV_DUREE, FIN, D };
      // fondu enchaîné EXACT au relais : la vidéo (au-dessus) s'efface pendant que le détouré (en dessous) apparaît ;
      // durée minimale de 1,3 s depuis le relais, même après un saut de défilement
      const apres = fin || Se > FIN + 0.001;
      const pv = apres ? 1 - sstep(Math.min(range(Se, FIN + 0.1, FIN + 0.7), (fin ? tf : 1e9) / 1300)) : 1;
      plateau.style.opacity = pv.toFixed(3);
      montre(plateau, pv > 0);                         // vidéo effacée = vraiment cachée
      occl.style.opacity = apres ? (1 - pv).toFixed(3) : 0;
      // le détouré garde le fondu de bord du plan, puis le perd pendant que le studio s'efface (1,4 s au moins)
      const am = fin ? sstep(Math.min(range(Se, FIN + 0.15, FIN + 0.9), Math.max(0, tf - 150) / 1400)) : 0;
      if (am !== lastAm) { lastAm = am; const a = am.toFixed(3);
        const mk = `linear-gradient(90deg,rgba(0,0,0,${a}),#000 9%,#000 91%,rgba(0,0,0,${a})),linear-gradient(180deg,rgba(0,0,0,${a}),#000 10%,#000 72%,rgba(0,0,0,${a}))`;
        const m2 = am >= 1 ? 'none' : mk; calqueFin.style.webkitMaskImage = m2; calqueFin.style.maskImage = m2; }
      montre(mot, apres);                              // le mot n'existe qu'après le relais (sinon il transparaît)
    });

    // clic sur un chapitre : défilement lissé jusqu'au temps du chapitre
    navA.forEach((a) => a.addEventListener('click', (e) => {
      e.preventDefault();
      const y = yDe(sAt(CLICS[+a.dataset.ch]));
      lenis ? lenis.scrollTo(y, { duration: 1.6 }) : scrollTo({ top: y, behavior: 'smooth' });
    }));
    // crochets pour les tests : position (en px) d'un écran s du film, état de la révélation automatique
    window.__yDe = yDe; window.__rev = rev;
  }
  // ===== SECTION film : fin =====


  // ===== SECTION route : début =====
  const route = $('#route');
  if (route) {
    const roStage = $('.route__stage', route), scenes = $$('.scene', route), scImgs = scenes.map((s) => s.firstElementChild);
    const rts = $$('.rt', route), traits = $$('.route__traits li', route);
    const roVoile = $('.route__voile', route), roKick = $('.route__kicker', route), roTraits = $('.route__traits', route);
    const N = scenes.length, ENTREE = 0.11;      // part du défilement consacrée à la sortie du noir de la 1re scène
    let rtOn = -1, roTop = 0, roCourse = 1, lastProg = -1, precharge = false;
    aMesurer.push(() => { roTop = hautDe(route); roCourse = Math.max(1, route.offsetHeight - innerHeight); lastProg = -1; });

    const majRoute = (prog) => {
      // avant son début, la section chevauche la fin de la scène du film sans rien montrer : display:none
      roStage.style.display = prog > 0 ? '' : 'none';
      if (prog <= 0) return;
      const e = sstep(range(prog, 0.01, ENTREE));                   // sortie du noir
      const q = range(prog, ENTREE, 0.97) * (N - 1);               // 0 → 3 : avancement dans les scènes
      // la 1re sort du noir en fondu ; les suivantes montent par le bas avec un BORD FONDU (jamais de fondu enchaîné :
      // deux photos du véhicule en transparence = deux véhicules superposés) ; la scène quittée s'assombrit
      const as = scenes.map((sc, i) => (i === 0 ? e : sstep(range(q, i - 0.7, i - 0.04))));
      scenes.forEach((sc, i) => {
        const a = as[i];
        if (i === 0) sc.style.opacity = e.toFixed(3);
        else {
          sc.style.opacity = a > 0 ? 1 : 0;
          const b = (a * 118 - 18).toFixed(2);                                    // bord fondu sur 18 % de la hauteur
          const mk = a >= 1 ? 'none' : `linear-gradient(0deg,#000 ${b}%,transparent ${(+b + 18).toFixed(2)}%)`;
          sc.style.webkitMaskImage = mk; sc.style.maskImage = mk;
        }
        const suivante = i < N - 1 ? sstep(range(q, i + 0.3, i + 0.96)) : 0;    // assombrie quand la suivante monte
        const entree = a, tenue = clamp(q - i + 0.05, 0, 1);
        const sc0 = 1.14 - 0.14 * entree + 0.04 * tenue;                         // l'image se pose puis pousse un peu
        const flou = i === 0 ? (1 - e) * 10 : 0;
        scImgs[i].style.transform = `scale(${sc0.toFixed(4)}) translateY(${(i ? (1 - a) * 6 : 0).toFixed(2)}%)`;
        const f = [];
        if (flou > 0.05) f.push(`blur(${flou.toFixed(2)}px)`);
        if (suivante > 0.01) f.push(`brightness(${(1 - 0.6 * suivante).toFixed(3)})`);
        scImgs[i].style.filter = f.length ? f.join(' ') : 'none';
        // scène entièrement recouverte par la suivante = cachée ; calque propre seulement pour une scène visible
        const vue = a > 0 && !(i < N - 1 && as[i + 1] >= 1);
        montre(sc, vue);
        calque(scImgs[i], vue && prog < 1, 'transform, filter');
      });
      roVoile.style.opacity = e.toFixed(3);
      roKick.style.opacity = sstep(range(prog, 0.07, 0.15)).toFixed(3);
      roTraits.style.opacity = sstep(range(prog, 0.07, 0.15)).toFixed(3);
      traits.forEach((t, i) => t.style.setProperty('--p', (i === 0 ? e : clamp(q - i + 0.6, 0, 0.6) / 0.6).toFixed(3)));
      const k = prog < ENTREE * 0.7 ? -1 : Math.min(N - 1, Math.max(0, Math.round(q)));
      if (k !== rtOn) {
        rts.forEach((rt, i) => { rt.classList.toggle('on', i === k); rt.classList.toggle('passe', k >= 0 && i < k); });
        rtOn = k;
      }
    };
    aChaqueImage.push((now, dt, y) => {
      // photos chargées en avance (pendant la fin du film) : la section est cachée tant qu'elle ne montre rien
      if (!precharge && y > roTop - 3 * innerHeight) { precharge = true; scImgs.forEach((im) => { im.loading = 'eager'; }); }
      const p = clamp((y - roTop) / roCourse);
      if (p !== lastProg) { lastProg = p; majRoute(p); }
    });
  }
  // ===== SECTION route : fin =====


  // ===== SECTION interieur : début =====
  const interieur = $('#interieur');
  if (interieur) {
    const inImg = $('.interieur__fond img', interieur), inVoile = $('.interieur__voile', interieur);
    const inTxt = $$('.interieur__txt>*', interieur), inCartes = $$('.carte-i', interieur);
    let inTop = 0, inH = 1, lastP = -1;
    aMesurer.push(() => { inTop = hautDe(interieur); inH = Math.max(1, interieur.offsetHeight); lastP = -1; });
    // p = 0 quand la section entre par le bas de l'écran, 1 à sa fin : l'animation commence dès son entrée
    const majInterieur = (p) => {
      const z = sstep(range(p, 0.05, 0.55));                          // l'image recule depuis le pare-brise (on entre)
      inImg.style.transform = `scale(${(1.3 - 0.3 * z).toFixed(4)})`;
      const d = sstep(range(p, 0.55, 0.8));                           // l'image s'assombrit quand les vues montent
      inImg.style.filter = d > 0.01 ? `brightness(${(1 - 0.45 * d).toFixed(3)})` : 'none';
      calque(inImg, p > 0.04 && p < 0.81, 'transform, filter');
      inVoile.style.opacity = (0.5 + 0.5 * sstep(range(p, 0.3, 0.55))).toFixed(3);
      inTxt.forEach((el, i) => { const t = sstep(range(p, 0.32 + i * 0.04, 0.46 + i * 0.04)); el.style.opacity = t.toFixed(3); el.style.transform = `translateY(${((1 - t) * 22).toFixed(1)}px)`; });
      inCartes.forEach((c, i) => { const t = sstep(range(p, 0.58 + i * 0.07, 0.8 + i * 0.07)); c.style.opacity = t.toFixed(3); c.style.transform = `translateY(${((1 - t) * 60).toFixed(1)}px)`; calque(c, t > 0 && t < 1); });
    };
    aChaqueImage.push((now, dt, y) => {
      if (mobileVue.matches) return;                                   // mobile : empilé, sans animation
      const p = clamp((y - (inTop - innerHeight)) / inH);
      if (p !== lastP) { lastP = p; majInterieur(p); }
    });
  }
  // ===== SECTION interieur : fin =====


  // ===== SECTION versions : début =====
  const versions = $('#versions');
  if (versions) {
    const bBtns = $$('.bascule button', versions), curseur = $('.bascule__curseur', versions), sps = $$('.sp', versions);
    const veDesc = $('#veDesc'), veCta = $('#veCta');
    const NOMS = ['Version 1', 'Version 2'];   // = valeurs (value) des cartes de version du formulaire d'essai
    const DESC = ['Une phrase qui résume la version 1 : ce qui la distingue de l’autre.', 'Une phrase qui résume la version 2 : ce qui la distingue de l’autre.'];
    const ESSAYER = ['Essayer la version 1', 'Essayer la version 2'];
    let veV = 1;                                // version affichée au départ (0 ou 1)
    const placeCurseur = () => { const b = bBtns[veV]; curseur.style.width = `${b.offsetWidth}px`; curseur.style.transform = `translateX(${b.offsetLeft}px)`; };
    // bascule : les chiffres glissent vers les valeurs de la version choisie (data-a = version 1, data-b = version 2)
    const afficheV = (n, anime) => {
      veV = n; bBtns.forEach((b, i) => b.setAttribute('aria-selected', String(i === n))); placeCurseur();
      veDesc.textContent = DESC[n]; if (veCta) $('span', veCta).textContent = ESSAYER[n];
      sps.forEach((el, k) => {
        const d = +(el.dataset.d || 0), brut = n ? el.dataset.b : el.dataset.a, f = formatN(brut, d);
        const cible = +brut, o = { x: anime ? +(el.dataset.cur || cible) : 0 };
        el.dataset.cur = cible;
        gsap.to(o, { x: cible, duration: anime ? 0.9 : 1.8, delay: anime ? k * 0.04 : 0.2 + k * 0.08, ease: 'power3.out', onUpdate: () => { el.textContent = f.format(o.x); } });
      });
    };
    bBtns.forEach((b, i) => b.addEventListener('click', () => { if (i !== veV) afficheV(i, true); }));
    addEventListener('resize', placeCurseur);
    document.fonts?.ready.then(placeCurseur); placeCurseur();
    ScrollTrigger.create({ trigger: versions, start: 'top 65%', once: true, onEnter: () => afficheV(veV, false) });
    gsap.from($$('.versions__tete>*, .specs>div, .versions__pied', versions), { opacity: 0, y: 28, duration: 1, stagger: 0.06, ease: 'power3.out', scrollTrigger: { trigger: versions, start: 'top 70%', once: true } });
    // le bouton présélectionne la version affichée dans le formulaire d'essai, puis y défile
    if (veCta) veCta.addEventListener('click', (e) => {
      e.preventDefault();
      liens.choisirVersion?.(NOMS[veV]);
      const essai = $('#essai'); if (!essai) return;
      lenis ? lenis.scrollTo(essai, { duration: 1.4 }) : essai.scrollIntoView({ behavior: 'smooth' });
    });
  }
  // ===== SECTION versions : fin =====


  // ===== SECTION essai : début =====
  const form = $('#form');
  if (form) {
    const PRODUIT = 'Produit';     // nom du produit dans le message de confirmation
    const PREFIXE_REF = 'REF';     // préfixe de la référence envoyée avec la demande et affichée (ex. REF-4821)
    /* décodage discret du libellé de la section (la seule touche « tech » de la page) */
    const GL = 'ABCDEFGHJKLMNPRSTUVXYZ0123456789#/<>_=+';
    const decode = (el, { dur = 700, delay = 0 } = {}) => {
      if (!el) return;
      const txt = el.dataset.txt ?? (el.dataset.txt = el.textContent);
      if (reduce) { el.textContent = txt; return; }
      cancelAnimationFrame(el._dec);
      const n = txt.length, t0 = performance.now() + delay;
      const at = [...txt].map((c, i) => t0 + (i / n) * dur * 0.65 + Math.random() * dur * 0.35);
      let last = 0, cache = [...txt];
      const tick = (now) => {
        if (now - last > 45) { last = now; cache = [...txt].map((c) => (c === ' ' ? ' ' : GL[(Math.random() * GL.length) | 0])); }
        let s = '', done = true;
        for (let i = 0; i < n; i++) { if (now >= at[i]) s += txt[i]; else { done = false; s += now >= t0 + i * 10 ? cache[i] : (txt[i] === ' ' ? ' ' : ''); } }
        el.textContent = s;
        if (!done) el._dec = requestAnimationFrame(tick);
      };
      el._dec = requestAnimationFrame(tick);
    };
    const essai = $('#essai');
    ScrollTrigger.create({ trigger: essai, start: 'top 85%', once: true, onEnter: () => decode($('.label', essai)) });
    gsap.from($$('.essai__col>*:not(.label), .fo__bloc, .fo__pied', essai), { opacity: 0, y: 26, duration: 1, stagger: 0.07, ease: 'power3.out', scrollTrigger: { trigger: essai, start: 'top 75%', once: true } });

    const btn = $('#envoyer'), recu = $('#recu'), fDate = $('#fDate'), rcImg = $('#rcImg');
    const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
    const demain = new Date(); demain.setDate(demain.getDate() + 1);
    fDate.min = iso(demain);                     // date au plus tôt : demain
    const jolieDate = (val) => val ? new Intl.DateTimeFormat('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }).format(new Date(val + 'T12:00')) : '—';
    // récapitulatif en direct (l'image suit la version choisie : data-img de chaque carte)
    const majRecap = () => {
      const f = new FormData(form), ver = form.querySelector('input[name=version]:checked');
      if (ver && rcImg.getAttribute('src') !== ver.dataset.img) { rcImg.style.opacity = 0; setTimeout(() => { rcImg.src = ver.dataset.img; rcImg.style.opacity = 1; }, 220); }
      $('#rcV').textContent = f.get('version') || '—';
      $('#rcL').textContent = f.get('lieu') || '—';
      $('#rcD').textContent = jolieDate(f.get('date'));
      $('#rcC').textContent = f.get('creneau') || '—';
    };
    form.addEventListener('input', majRecap); form.addEventListener('change', majRecap);
    liens.choisirVersion = (nom) => { const r = form.querySelector(`input[name=version][value="${nom}"]`); if (r) { r.checked = true; majRecap(); } };

    // validation : message sous chaque champ, effacé dès que le champ est corrigé
    const controles = [
      ['#fLieu', (el) => !!el.value], ['#fDate', (el) => !!el.value && el.value >= el.min],
      ['[name=creneau]', () => !!form.querySelector('[name=creneau]:checked')],
      ['#fPrenom', (el) => el.value.trim().length > 0], ['#fNom', (el) => el.value.trim().length > 0],
      ['#fMail', (el) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(el.value.trim())],
    ];
    const valide = (montrer) => {
      let premier = null;
      controles.forEach(([sel, ok]) => {
        const el = form.querySelector(sel), champ = el.closest('.champ'), bon = ok(el);
        if (montrer || champ.classList.contains('err')) champ.classList.toggle('err', !bon);
        if (!bon && !premier) premier = el;
      });
      const caseOk = form.accord.checked, bloc = form.accord.closest('.fo__bloc');
      if (montrer || bloc.classList.contains('err-case')) bloc.classList.toggle('err-case', !caseOk);
      if (!caseOk && !premier) premier = form.accord;
      return premier;
    };
    form.addEventListener('input', () => valide(false)); form.addEventListener('change', () => valide(false));

    // envoi, sans aucune fausse confirmation : data-envoi="https://…" sur le <form> = envoi réel (POST, FormData ; JSON
    // avec data-format="json"), états « Transmission… », succès (accusé #recu) ou erreur (message, bouton réactivé) ;
    // sans data-envoi = la messagerie de l'internaute s'ouvre avec un e-mail prérempli vers data-email.
    // La référence est créée ici et part avec la demande (objet de l'e-mail et champ « reference »).
    const etat = $('#foEtat'), texteBouton = $('span', btn).textContent;
    const adresse = () => form.dataset.email || ($('a[href^="mailto:"]') || { href: 'mailto:' }).href.slice(7).split('?')[0];
    const dire = (html, sorte) => { if (!etat) return; etat.innerHTML = html; etat.dataset.sorte = sorte || ''; etat.hidden = !html; };
    const occupe = (oui) => { btn.disabled = oui; btn.classList.toggle('envoi', oui); btn.setAttribute('aria-busy', String(oui)); $('span', btn).textContent = oui ? 'Transmission…' : texteBouton; };
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (btn.disabled) return;
      const premier = valide(true);
      if (premier) { premier.focus({ preventScroll: true }); lenis ? lenis.scrollTo(premier.closest('.fo__bloc'), { offset: -120, duration: 0.9 }) : premier.scrollIntoView({ block: 'center' }); return; }
      const f = new FormData(form), ref = `${PREFIXE_REF}-${String(Math.floor(1000 + Math.random() * 9000))}`;
      const champs = [['Référence', 'reference', ref], ['Version', 'version', f.get('version')], ['Lieu', 'lieu', f.get('lieu')],
        ['Date', 'date', jolieDate(f.get('date'))], ['Créneau', 'creneau', f.get('creneau')], ['Prénom', 'prenom', f.get('prenom')],
        ['Nom', 'nom', f.get('nom')], ['E-mail', 'email', f.get('email')], ['Téléphone', 'tel', f.get('tel')],
        ['Accord pour être contacté', 'accord', f.get('accord') ? 'oui' : 'non']].map(([l, n, v]) => [l, n, String(v || '').trim()]);
      const mail = adresse(), objet = `${form.dataset.objet || 'Demande d’essai'} ${ref} — ${f.get('prenom').trim()} ${f.get('nom').trim()}`;
      if (!form.dataset.envoi) {
        const corps = champs.filter((c) => c[2]).map((c) => `${c[0]} : ${c[2]}`).join('\r\n');
        const lien = `mailto:${mail}?subject=${encodeURIComponent(objet)}&body=${encodeURIComponent(corps)}`;
        dire(`Votre messagerie s’ouvre avec votre demande… Rien ne s’ouvre ? Écrivez à <a href="${lien}">${mail}</a>.`, 'messagerie');
        const lienCache = document.createElement('a'); lienCache.href = lien; lienCache.hidden = true;
        document.body.appendChild(lienCache); lienCache.click(); lienCache.remove();
        return;
      }
      dire(''); occupe(true);
      try {
        let body, headers = { Accept: 'application/json' };
        if (form.dataset.format === 'json') { body = JSON.stringify(Object.fromEntries([...champs.map((c) => [c[1], c[2]]), ['objet', objet]])); headers['Content-Type'] = 'application/json'; }
        else { body = new FormData(); champs.forEach((c) => body.append(c[1], c[2])); body.append('objet', objet); }
        const r = await fetch(form.dataset.envoi, { method: 'POST', body, headers });
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        form.hidden = true; recu.hidden = false;
        $('#recuT').textContent = `Merci ${f.get('prenom').trim()}. Votre demande d’essai du ${PRODUIT} (${f.get('version')}) à ${f.get('lieu')}, ${jolieDate(f.get('date'))} à ${f.get('creneau')}, est bien envoyée.`;
        $('#recuRef').textContent = `Référence ${ref}`;
        recu.focus({ preventScroll: true });
        gsap.from(recu, { opacity: 0, y: 16, duration: 0.6, ease: 'power3.out' });
      } catch (err) {
        occupe(false);
        dire(`L’envoi n’a pas abouti. Réessayez dans un instant, ou écrivez à <a href="mailto:${mail}">${mail}</a>.`, 'erreur');
      }
    });
    $('#recuRetour').addEventListener('click', () => {
      recu.hidden = true; form.hidden = false; occupe(false); dire('');
    });
    majRecap();
  }
  // ===== SECTION essai : fin =====


  // ===== SECTION commun : début =====
  // barre de progression de la page
  const bar = $('#bar');
  if (bar) ScrollTrigger.create({ start: 0, end: 'max', onUpdate: (s) => { bar.style.transform = `scaleX(${s.progress.toFixed(4)})`; } });
  // largeur du trait lumineux qui traverse les boutons au survol
  $$('.bouton').forEach((b) => b.addEventListener('mouseenter', () => b.style.setProperty('--w', `${b.offsetWidth}px`)));
  // mesures, puis boucle d'affichage commune : chaque section lit la position réelle du défilement à chaque image
  mesurer();
  addEventListener('resize', mesurer); addEventListener('load', mesurer); ScrollTrigger.addEventListener('refresh', mesurer);
  let tPrec = performance.now();
  const boucle = (now) => {
    const dt = clamp(now - tPrec, 0, 64); tPrec = now;
    const y = scrollY;
    for (const f of aChaqueImage) f(now, dt, y);
    requestAnimationFrame(boucle);
  };
  requestAnimationFrame(boucle);
  // ===== SECTION commun : fin =====
})();
