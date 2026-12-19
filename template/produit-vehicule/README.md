# Gabarit « produit-vehicule » (véhicule révélé en studio, puis demande d'essai)

Pour **un véhicule, ou tout produit qu'on vient essayer**, qui existe en plusieurs versions et se termine par une
demande d'essai. Le véhicule se révèle dans un studio, la caméra en fait le tour au défilement (4 plans), finit au-dessus,
puis le véhicule détouré reste seul, son nom apparaît derrière lui, les chiffres clés se comptent autour, une pause
laisse le temps de les lire, et le véhicule **part vers le haut** comme s'il roulait. Viennent ensuite Sur la route,
Intérieur, Versions et Essai (un vrai formulaire).

L'autre gabarit, `template/produit/`, sert à **un objet** (pièces tournantes puis montée vers la caméra, ou recul dans le noir pour un objet
posé) : film en 7 plans, départ vers la caméra, Sur le terrain, chiffres en tuiles, carrousel « Filmé avec », finitions, comparaison,
achat. Les sections des deux gabarits se transplantent de l'un à l'autre (voir « Sections » plus bas).

Le code seulement : `index.html`, `assets/css/site.css`, `assets/js/site.js`, GSAP + ScrollTrigger + Lenis 1.2.3 en
copie locale (`assets/js/vendor/`), polices locales (`assets/fonts/`). **Aucune image ni vidéo** : `assets/img/` et
`assets/video/` sont vides, tout est fabriqué pour chaque projet. Aucun CDN, aucune requête vers un autre site.

Tous les textes sont **provisoires** : ils disent quoi écrire (« Titre de la section… », « Une phrase factuelle et
chiffrée… », « Version 1 / Version 2 », chiffres « 000 unité », « Ville 1… », marque « Marque », produit « Produit »,
e-mail `contact@exemple.fr`). La structure, les animations et les valeurs sont validées.

## Comment la page fonctionne
- **Révélation automatique** : au chargement, le plan 1 (le véhicule sort du noir, ses arêtes s'allument, la lumière
  du studio monte) **se joue seul, sans défiler** (≈ 6,5 s, à 0,9 × la vitesse réelle, départ en douceur et ralenti
  final), avec la légende du chapitre 1. Elle démarre dès que le film est prêt et que le mot d'intro a commencé à se
  dessiner (0,6 s). Le défilement prend ensuite la main **au plan 2** : en haut de page, le film est sur la fin du
  plan 1 (aucun défilement « vide » au début). **Le défilement n'est jamais bloqué** : si on défile pendant la
  révélation, elle se termine en accéléré (≈ 0,57 s mesuré, sans saut d'image ni retour en arrière), puis le film
  rejoint la position du défilement. Une seule fois par chargement : remonter en haut = fin de la révélation, jamais le
  noir. Pas de révélation en mouvement réduit (fin de la révélation affichée d'emblée), ni si la page est déjà plus bas
  au chargement (rechargement au milieu, saut d'ancre), ni sans film. **Les textes d'ouverture** (mot d'intro,
  « Découvrir ») ne dépendent que du défilement : ils restent affichés pendant et après la révélation et partent au
  premier défilement. Le clic sur le chapitre 1 du menu ramène en haut, sur la fin de la révélation.
- **Film épinglé** (`#film`, hauteur `(D + 1) × 100vh` posée par le script) : le défilement pilote le temps de la vidéo
  au travers d'une **carte de vitesse** `U` mesurée sur le film (caméra continue, aucun palier), lissé à chaque image,
  jamais de seek pendant un seek. Le plan est **reculé** (`--recul`) avec des bords fondus vers le fond et un vignettage :
  le véhicule occupe environ 60 % de la largeur.
- **Menu vertical des chapitres** à droite, **légende** en bas à gauche pendant le mouvement, **compteur odomètre**
  (« 01 / 04 ») en bas à droite. Menu et compteur disparaissent à la fin du film.
- **Mot d'intro** en tracés SVG qui se dessinent au chargement (pendant la révélation automatique), puis s'efface au
  premier défilement.
- **Relais vidéo → calque détouré** : le calque (tiré de la dernière image du film) est posé **sous** la vidéo, avec le
  même fondu de bord et le même vignettage ; il ne s'affiche que quand la vidéo montre exactement la dernière image ;
  fondu enchaîné exact (vidéo 1 → 0, calque 0 → 1) d'au moins 1,3 s.
- **Une seule horloge** pour toute la transition : `Se`, au rythme plafonné (1,6 unité/s en avant, 3 en arrière).
  Mot géant derrière le véhicule (lettre par lettre, du flou au net, du centre vers les bords), recul du véhicule
  (×0,6), 4 chiffres comptés, **pause dans le défilement** (0,9 écran où rien ne bouge), puis **départ** : montée
  accélérée, flou de vitesse vertical (filtre SVG `#flouVitesse`), traînée du feu arrière, reflets du sol qui filent.
- **Jamais de défilement bloqué ni forcé** : pas de `lenis.stop()`, pas de retour automatique sur les chiffres (il
  fait clignoter la page en allers-retours). Un grand coup de molette laisse simplement la transition se jouer à son
  rythme. Rechargement sous le film : la transition est posée finie. Saut d'ancre par-dessus le film : elle repart de `FIN`.
- **Position réelle lue à chaque image** : une boucle commune (`aChaqueImage`) donne `scrollY` à chaque section ; les
  positions sont mesurées au chargement et au redimensionnement (`aMesurer`). Aucun état périmé après un saut d'ancre.
- **Mémoire graphique** : aucun `will-change` permanent ; `calque(el, on)` le pose seulement pendant qu'un élément bouge,
  `montre(el, on)` cache pour de bon ce qui n'a rien à montrer (vidéo effacée, scène recouverte, mot avant le relais).
  La scène de Sur la route est en `display: none` tant que la section chevauche la fin du film sans rien montrer (ses
  photos sont quand même chargées en avance, 3 écrans avant).
- **Sans film** (pas encore tourné, ou fichier absent) : la page marche quand même, la transition se joue sans image.
- **Mobile** (portrait) : film allégé en bande fondue de 112vw, dernier plan qui grossit (×2,5) pendant la montée
  au-dessus pendant que le fondu de la bande s'efface (relais invisible) ; Sur la route en bande de 50vh fondue ;
  Intérieur empilé sans animation ; Versions et Essai sur une colonne.

## Thème clair
`<html data-theme="clair">` (par défaut `sombre`). Tout le site passe en clair, film compris : **le film doit alors
être tourné dans un studio blanc ou gris clair** (le gabarit ne change que les couleurs). Fond `#f5f5f7` / `#ffffff`,
texte `#1d1d1f` / `#6e6e73`, filets `rgba(0,0,0,.10)`, accent plus foncé `#D70015` (lisible en petit sur clair),
boutons `#1d1d1f` texte blanc, mot géant en acier foncé, vignettages et voiles vers le fond clair. Gris neutres froids,
jamais de beige ni de crème. Toutes les couleurs sont des variables dans `:root` (sombre) et `[data-theme="clair"]`
en tête de `site.css` : on change une valeur à un seul endroit. L'en-tête est en `mix-blend-mode: difference` (texte
blanc) : il reste lisible sur les deux fonds et sur les photos. La couleur de la barre du navigateur (`theme-color`)
suit le thème (script).
Contrastes mesurés sur le gabarit (texte sur le fond du thème) : sombre ≥ 5,06:1, clair ≥ 4,6:1 pour tout petit texte.
Les textes posés sur une photo (Sur la route, Intérieur) dépendent de la photo : vérifier avec les vraies images.

## Médias à produire (liste complète des fichiers référencés)
Les outils `objet_*` et `produit_*` sont dans `scripts/` du skill (copiés dans `tools/` du projet). Les images clés
du film viennent de GPT Image : chaque angle est une **édition de l'image maîtresse** passée en référence, jamais une
génération libre (sinon ce n'est plus le même véhicule). Choisir un sujet rigide aux formes simples (un objet fin et
complexe morphe en vidéo IA).

| Fichier | Où il sert | Rôle | Outil qui le produit |
|---|---|---|---|
| `assets/video/film.mp4` | `#v` (`data-src`) | film bureau 1920×1080, 24 i/s, 4 plans : révélation (départ noir → maîtresse), orbite vers le profil, vers l'arrière, montée au-dessus (nez vers le haut) | Kling 4.0 (image de départ + image de fin = images clés GPT Image) ; contrôle des prises `objet_check_take.sh`, `produit_controle_prise.py` ; échelle de la révélation `objet_stabilise.py` ; montage `objet_montage_fondu.py plan1 … prefixe` → `<prefixe>_scroll.mp4` renommé `film.mp4` (image clé toutes les 4 images, BT.709) |
| `assets/video/film-mobile.mp4` | `#v` (`data-src-mobile`) | même film 1280×720, chargé sur écran portrait | `objet_montage_fondu.py` → `<prefixe>_mobile.mp4` renommé |
| `assets/img/affiche.webp` | `poster` de `#v` | **1re image du film final** (sinon le plan dézoome au premier défilement) | ffmpeg (1re image de `film.mp4`) → WebP |
| `assets/img/calque-fin.webp` | `#occl img` | véhicule détouré tiré de la **dernière image du film** (vue du dessus), même taille et même cadrage que le film | détoureur (ex. Higgsfield `image_background_remover`) sur l'image clé du dessus → `objet_nettoie.py` → `objet_bouche.py` → `objet_sol.py` → `objet_calque_fin.py film_scroll.mp4 <index dernière image> cle.png detoure.png calque-fin.webp` |
| `assets/img/route-1.webp` … `route-4.webp` | `#route .scene` | 4 photos de vie à l'extérieur, une étape par scène (un parcours dans l'ordre, pas des mots-clés), lumière naturelle, plaque vierge | GPT Image (maîtresse ou vue arrière en référence, brief « vraie prise de vue » : pas de HDR, pas de ciel dramatique) → `produit_photos_vie.py` (grain + WebP 2400 px) |
| `assets/img/interieur.webp` | `.interieur__fond` | intérieur plein écran vu de l'arrière vers le pare-brise (l'image recule : on entre) | GPT Image (thème sombre : garder l'ambiance sombre du site, le « plein jour » est refusé pour l'intérieur) → `produit_photos_vie.py` |
| `assets/img/interieur-detail-1.webp`, `-2.webp` | `.carte-i` (4:3) | deux détails de l'intérieur | GPT Image → `produit_photos_vie.py` |
| `assets/img/versions-fond.webp` | `.versions__fond` | gros plan de matière, affiché à 16 % en niveaux de gris | GPT Image |
| `assets/img/version-1.webp`, `version-2.webp` | récapitulatif de l'essai (`data-img` des cartes de version) | photo studio qui suit la version choisie (ex. profil / trois-quarts) ; seule exception à « une photo = un seul emploi » | images clés du film recadrées en 16:9 → WebP |
| SVG du mot d'intro | `.intro__svg` dans `index.html` | nom en contour qui se dessine | `objet_contour_svg.py assets/fonts/contour-produit-200.woff2 "NOM" work/intro.svg` puis coller le `<svg>` ; largeur `.intro` ≈ 6,6vw par lettre |
| mot géant | texte de `#mot` | nom derrière le véhicule | changer le texte (police `Contour Produit` déjà fournie) |
| favicon | `<link rel="icon">` (SVG `data:`) | icône | à redessiner |

Toute image ou vidéo régénérée en cours de projet : la versionner (`?v=2`) pour ne pas garder une version abîmée en cache.

## Constantes à adapter
**`assets/js/site.js`, SECTION film**
- `U` : carte de vitesse, **une valeur par image du film** (`objet_carte_temps.py <prefixe>_maitre.mp4 carte.json 0-116:2.4`,
  la plage bonus garde la révélation lisible ; coller le tableau de `carte.json` dans `const U`). `FPS = 24`. `T_END`
  (temps de la dernière image) en découle.
- `T1 = 115 / FPS` : temps du film (s) à la **fin du plan 1** = début du plan 2, avant son fondu (image 115 du film de
  référence ; `objet_montage_fondu.py` imprime le début de chaque plan en images, ÷ 24 pour des secondes). Le plan 1
  doit finir immobile : c'est l'image affichée en haut de page.
- `U1` : part de la carte `U` atteinte en `T1`, calculée. Le défilement parcourt `U1 → 1` : `timeAt(0) = T1`,
  `timeAt(FIN) = T_END`. La carte `U` produite par les outils ne change pas.
- `FIN = 7.9` : écran où le film se termine, **compté depuis le début du plan 2** (avant la révélation automatique :
  9,8 avec `S0 = 0,25` et le plan 1) ; `D = FIN + 2.8` : écrans de la section (hauteur posée par le script **et**
  `.film { height: 1170vh }` dans `site.css`, = `(D + 1) × 100vh`, à changer ensemble).
- **Quand le film change** : nouvelle carte `U`, nouveau `T1` (début du plan 2 en secondes) ; recalculer `FIN` :
  ≈ 2,4 écrans × nombre de plans après le plan 1, ou, pour garder exactement la vitesse d'un réglage pensé avec le
  plan 1 au défilement (`FIN₁`, `S0₁`) : `FIN = (FIN₁ − S0₁) × (1 − U1)` (référence : (9,8 − 0,25) × (1 − 0,1726) = 7,9) ;
  puis la hauteur de `.film` dans `site.css`.
- **Révélation automatique** (bloc « révélation automatique du plan 1 » de la SECTION film) :

  | Réglage | Valeur | Rôle |
  |---|---|---|
  | `REV_ATTENTE` | 0.6 | s après le chargement avant de lancer la révélation (le mot commence à se dessiner) |
  | `REV_VITESSE` | 0.9 | vitesse de lecture au milieu de la révélation (1 = vitesse réelle du film) |
  | `REV_ELAN` | 0.06 | part de la durée pour le départ en douceur |
  | `REV_FREIN` | 0.3 | part de la durée pour le ralenti final (courbe douce en fin) |
  | `REV_DUREE` | calculée | `T1 × REV_VPLAT / REV_VITESSE` (≈ 6,5 s pour un plan de 4,8 s ; `REV_VITESSE = 1` et `REV_FREIN = 0.2` → ≈ 5,8 s) |
  | `REV_ACCEL` | 0.5 | s : fin accélérée quand on défile pendant la révélation (≈ 0,57 s mesuré jusqu'à la fin du plan 1) |
  | `REV_RAMPE` | 0.15 | s : montée en vitesse au début de cette fin accélérée |
  | `REV_VMIN` | 3 | s de film par seconde au moins pour rejoindre ensuite la position du défilement |
  | `REV_ARRIVEE` | 14 | 1/s : freinage à l'approche de la position du défilement (arrivée sans à-coup) |
  | `REV_LIMITE` | 1 | écrans : page déjà plus bas que ça au chargement → pas de révélation |

  L'horloge de la révélation plafonne le temps visé (`te = min(target, horloge)`) tant qu'elle n'a pas rejoint le
  défilement ; le lissage, la règle « jamais de seek pendant un seek » et le relais ne changent pas. Le chapitre et la
  légende suivent `te` à chaque image (`majChapitre`, sinon la légende 01 s'afficherait dès le chargement) ; la 1re image
  pose `cur = te` (au noir si la révélation va se jouer). Un bond de plus de 0,5 écran en une image (rechargement,
  ancre) pose le film directement à sa place.
- Transition : `P1 = FIN + 1.3` (fin de « relais, mot, recul, chiffres »), `P2 = FIN + 2.2` (fin de la **pause**),
  `SB = FIN + 2.4` et `SEND = FIN + 3.25` (valeurs de `Se` chiffres affichés / départ fini), `progAt(s)` (zone 1 ×1,85,
  pause, départ). Rythme `AVANCE = 1.6`, `RETOUR = 3.0` unités/s.
- `CH` : un chapitre par plan, `a` → `b` = **fenêtre de la légende en secondes de film**, pendant le mouvement de la
  caméra (jamais d'arrêt), `n` = libellé, `p` = phrase. Repères : `objet_montage_fondu.py` imprime le début de chaque plan
  (en images, ÷ 24 pour des secondes). Valeurs de référence : plans vers 0 / 4,8 / 9,6 / 14,4 s, légendes 3,4-6,3 / 8,3-10,9 /
  13,1-15,7 / 17,4-fin.
- `BORNES = [7.3, 12.0, 16.6]` : temps où le menu et le compteur passent au chapitre suivant (entre deux légendes).
- `CLICS = [T1, 9.7, 14.4, 18.9]` : temps visé par un clic sur chaque chapitre du menu (une image représentative ;
  chapitre 1 = `T1` = haut de page, fin de la révélation).
  Changer le nombre de chapitres = `CH`, `BORNES`, `CLICS`, les liens `#nav a` (`data-ch`, `data-n`) et « / 04 » du compteur.
- Portrait : `ZOOM_M = 2.5` (grossissement du dernier plan), `ZOOM_T = [14.4, 19.2]` (pendant la montée au-dessus),
  `BANDE_T = [14.4, 18.4]` (le fondu de la bande s'efface) ; `zoomAt(t)` les applique.
- Dans `trans()` (en unités de `Se` après `FIN`) : lettres du mot `a = FIN + 0.7 + d × 0.38` sur 0,5, échelle
  1,04 → 1 entre +0,7 et +1,65, sortie +1,75 → +2,25 ; recul `outCubic(+1,25 → +2,05)`, ×(1 − 0,4k) ; chiffres
  +1,6 → +2,2 (comptage à +1,6), sortie +2,55 → +3,05 ; source +1,9 → +2,4 ; départ `r = +2,55 → +3,2`, montée
  `150 r³` vh, vitesse `3 r²`, flou `vitesse × 9`, reflets du sol +2,5 → +3,25.
- Relais : vidéo effacée entre `FIN + 0.1` et `FIN + 0.7` (au moins 1 300 ms), bord du calque retiré entre `FIN + 0.15`
  et `FIN + 0.9` (au moins 1 400 ms). Lissage du temps : rattrapage de 20 % par image ; seuil de seek 0,008 s.
- Crochets de test (à garder) : `window.__film = { Se, S, cur, te, vt, rev, h, T1, REV_DUREE, FIN, D }` (`vt` = temps
  de la vidéo, `rev` = état de la révélation `attente/joue/accel/finie`), `window.__rev`, `window.__yDe(s)` (position
  en px de l'écran `s`).

**Autres sections (`site.js`)**
- Sur la route : `ENTREE = 0.11` (sortie du noir de la 1re scène, courte : pas de long passage noir après le film), bord fondu de 18 % (`b = a × 118 − 18`),
  scène quittée assombrie à 40 %, image qui se pose `1,14 → 1` puis pousse de 4 %.
- Versions : `NOMS` (= `value` des cartes de version du formulaire), `DESC`, `ESSAYER`, version affichée au départ `veV`.
  Chiffres : `data-a` (version 1), `data-b` (version 2), `data-d` (décimales). Chiffres du film : `data-n`, `data-d`.
  Une valeur à 0 garde son texte provisoire (« 000 ») ; une vraie valeur est comptée.
- Essai : `PRODUIT` (nom dans le message de confirmation), `PREFIXE_REF` (préfixe de la référence envoyée avec la demande), villes (`<select id="fLieu">`), créneaux
  (pastilles `name="creneau"`), règles de validation `controles`.

**`assets/css/site.css`**
- Thèmes : variables en tête (`:root` sombre, `[data-theme="clair"]`). `--accent` = seule couleur d'accent.
- `--recul: .68` (1 en portrait), `.plateau { transform-origin: 50% 45% }`, bords fondus 9 %/91 % × 10 %/72 %,
  vignettage `.stage::after`. `--ratio: 1.7684` = format des images clés (2688 × 1520).
- `.intro { width: min(42vw, 845px) }` (≈ 6,6vw par lettre ; 54vw en portrait) ; `.mot` (taille du mot géant).
- `.chiffre.g1/.g2/.d1/.d2` (coins à 24vh / 58vh) ; `.trainee i` (`left`, `width`, `top` = position du feu arrière
  sur le calque de fin, ici au milieu du bord bas) ; `.piste i` (position des reflets du sol).
- Hauteurs : Sur la route `520vh` et `margin-top: -100vh` (460vh / −100vh sur mobile : la route prend le relais dès que le film se décroche), Intérieur `300vh`.

## Sections
Chaque section est délimitée par les **mêmes repères** dans les trois fichiers :
`<!-- ===== SECTION nom : début ===== -->` … `<!-- ===== SECTION nom : fin ===== -->`,
`/* ===== SECTION nom : début ===== */` … `/* ===== SECTION nom : fin ===== */`,
`// ===== SECTION nom : début =====` … `// ===== SECTION nom : fin =====`.
`commun` apparaît deux fois en HTML et en JS (en haut et en bas du fichier). Le JS de chaque section ne fait rien si
son HTML est absent : **retirer une section = supprimer ses trois blocs** (rien ne plante si on oublie le CSS ou le JS).

| Section | HTML | CSS | JS | Dépendances |
|---|---|---|---|---|
| `commun` | en-tête `.top` (logo, bouton « Réserver un essai » → `#essai`), barre `#bar`, mention `.mention` ; en bas : filtre SVG `#flouVitesse`, pied `.pied`, scripts | polices, variables des deux thèmes, base, `.label`, `.titre`, `.texte`, `.bouton`, en-tête, barre, mention, pied | outils `$`, `$$`, `clamp`, `range`, `sstep`, `outCubic`, `cssVar`, Lenis, `calque`, `montre`, `formatN`, `mobileVue`, `hautDe`, listes `aMesurer` et `aChaqueImage`, objet `liens` ; en bas : barre de progression, survol des boutons, mesures et **boucle commune** | requis par toutes les sections |
| `film` | `#film` : menu `.chap#nav`, scène `.stage` (vidéo, mot d'intro, mot géant, reflets, calque, chiffres, légende, compteur) | `.film`, `.stage`, `.cover`, `.plateau`, vignettage, `.intro`, `.mot`, légende, compteur, chiffres, départ, ordre des calques, `.chap`, mobile | carte `U`, constantes (`T1`, `U1`, `FIN`…), `timeAt`, révélation automatique (`REV_*`, `revelation()`), `majChapitre`, `filmUpdate`, `trans`, mise à jour par image, clics du menu | commun : Lenis, `calque`, `montre`, `formatN`, `cssVar`, `hautDe`, `aMesurer`, `aChaqueImage` ; filtre `#flouVitesse` (HTML commun) ; variables `--recul`, `--ratio`, `--mot-degrade`, `--intro-*`, `--piste`, `--trainee*`, `--accent` ; polices `contour-produit-*` ; médias `film.mp4`, `film-mobile.mp4`, `affiche.webp`, `calque-fin.webp` |
| `route` | `#route` (4 `.scene`, voile, titre, 4 textes `.rt`, traits) | `.route` … `.route__traits`, mobile | `majRoute`, préchargement, mise à jour par image | commun : `calque`, `montre`, `hautDe`, `aMesurer`, `aChaqueImage` ; `.label` ; `margin-top: -35vh` suppose une scène collante juste avant (sinon la retirer) ; médias `route-1…4.webp` |
| `interieur` | `#interieur` (fond, voile, texte, 2 cartes) | `.interieur*`, `.carte-i*`, mobile | `majInterieur`, mise à jour par image | commun : `calque`, `hautDe`, `mobileVue`, `aMesurer`, `aChaqueImage` ; `.label`, `.titre`, `.texte` ; médias `interieur.webp`, `interieur-detail-1/2.webp` |
| `versions` | `#versions` (fond, bascule, `.specs`, bouton `#veCta`) | `.versions*`, `.bascule*`, `.specs`, mobile | bascule, chiffres qui glissent, apparitions, bouton | commun : `formatN`, Lenis, `liens.choisirVersion` (fourni par `essai`, facultatif) ; `.label`, `.titre`, `.bouton` ; GSAP ScrollTrigger ; média `versions-fond.webp` |
| `essai` | `#essai` (récapitulatif collant, formulaire `#form` en 3 blocs, état `#foEtat`, accusé `#recu`) | `.essai*`, `.recap*`, `.fo*`, `.champ*`, `.choix*`, `.pastilles`, `.case-a-cocher*`, `.recu*`, mobile | décodage du libellé, récapitulatif, validation, envoi réel ou e-mail prérempli, `liens.choisirVersion` | commun : Lenis, `liens` ; `.label`, `.titre`, `.texte`, `.bouton` ; `[hidden]{display:none!important}` (commun) ; médias `version-1/2.webp` ; bouton de l'en-tête `href="#essai"` |

**Transplanter une section** d'un gabarit produit à l'autre : copier ses trois blocs, puis vérifier ses dépendances
dans le tableau. Les outils de base (`$`, `$$`, `clamp`, `range`, `sstep`, `outCubic`, Lenis) existent sous le même nom
dans les deux gabarits ; `calque`, `montre`, `formatN`, `hautDe`, `aMesurer`, `aChaqueImage` et `liens` sont propres à
celui-ci (les copier depuis la SECTION commun s'ils manquent, et appeler `aChaqueImage` / `aMesurer` depuis la boucle de
l'autre gabarit). Les couleurs viennent des variables de thème (`--fond`, `--texte`, `--texte2`, `--accent`…) : les
définir ou les remplacer par celles de l'autre gabarit.

## Le formulaire d'essai
Aucune fausse confirmation. À l'envoi, le script valide les champs (message sous chaque champ, effacé dès qu'il est
corrigé ; le premier champ en erreur est atteint en défilement lissé), crée une référence (`PREFIXE_REF-1234`) qui part
avec la demande, puis, selon les attributs du `<form id="form">` :
- `data-email="contact@exemple.fr"` : **sans `data-envoi`**, la messagerie de l'internaute s'ouvre avec un e-mail
  prérempli vers cette adresse (objet « Demande d'essai REF-… — Prénom Nom », tous les champs dans le corps) et le
  message « Votre messagerie s'ouvre avec votre demande… » s'affiche sous le bouton (`#foEtat`) ; aucun accusé.
- `data-envoi="https://…"` : **envoi réel** (`fetch` POST, `FormData` : `reference`, `version`, `lieu`, `date`,
  `creneau`, `prenom`, `nom`, `email`, `tel`, `accord`, `objet` ; `data-format="json"` pour du JSON). « Transmission… »
  et bouton désactivé pendant l'envoi ; accusé personnalisé avec la référence seulement après une réponse positive ;
  sinon message d'erreur et bouton réactivé. « Modifier la demande » réaffiche le formulaire rempli.
- `data-objet` : début de l'objet de l'e-mail.
**Avant la mise en ligne** : mettre l'adresse du client dans `data-email` (ou brancher `data-envoi` et le tester),
écrire la phrase sur les données personnelles (`.fo__note`) et la politique de confidentialité, retirer la mention
« Maquette » (`.mention`, pied de page) et `<meta name="robots" content="noindex">`.

## Polices
- `mona-sans-var.woff2` : Mona Sans variable (largeur 75-125, graisse 200-900), sous-ensemble latin de Google Fonts.
- `contour-produit-200.woff2`, `contour-produit-300.woff2` (versions modifiées de Mona Sans, renommées comme l’exige sa licence : voir `assets/fonts/OFL.txt`) : instances figées de Mona Sans (largeur 125, graisses 200 et 300)
  aux tracés fusionnés (`fontTools`, overlap REMOVE), pour les contours propres et le mot géant.
- Licence SIL Open Font License 1.1, © 2022 The Mona Sans Project Authors (https://github.com/github/mona-sans),
  texte de la licence : https://openfontlicense.org.

## Vérifier
`python3 <skill>/scripts/serveur_local.py <ce dossier>`, puis ouvrir l'adresse affichée (`http://localhost:<port>/`) (thème sombre et
thème clair, bureau 1440×900 et mobile 390×844, défilement complet). Sans médias, la console ne doit montrer que des
404 d'images et de vidéos absentes, aucune exception, aucun débordement horizontal, aucune requête hors du site.
Avec les médias : relais vidéo → calque à contrôler par un enregistrement vidéo du défilement (les captures d'écran
sans interface n'affichent pas la vidéo), et test avec la carte graphique (peu de calques composités au moment
critique ; protocole des tests `produit_*.mjs` du skill, à adapter aux sections de ce gabarit).
