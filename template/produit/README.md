# Gabarit « produit » (objet filmé au scroll)

Le code seulement : `index.html`, `assets/css/site.css`, `assets/js/site.js`, `assets/js/film-data.js`, GSAP +
ScrollTrigger + Lenis en copie locale (`assets/js/vendor/`), police Inter (`assets/fonts/inter-var.woff2`).
**Aucune image ni vidéo** : `assets/img/` et `assets/video/` sont vides, tout est fabriqué pour chaque produit.

**Textes provisoires** : la page ne présente aucune marque ni aucun produit, même fictif. Chaque texte dit quoi écrire
(« Titre de la galerie. », « Une phrase courte sur ce que montre ce plan. », « Atout 1 », chiffres « 00 » ou « 0,0 »
avec une unité générique, marque « Marque », produit « Produit », modèles « Produit » et « Produit Pro », finitions
« Finition 1/2/3 »). Tout est à réécrire pour le produit du client (liste des zones plus bas). La structure, les
animations et le moteur sont validés. Gabarit pour un objet : la transition finale par défaut fait tourner ses
pièces tournantes puis fait monter le produit vers la caméra (objet à pièces tournantes) ; pour un objet posé, la
remplacer par le recul dans le noir (`references/parcours-produit.md`, étape 6) ; pour un véhicule, voir `variantes/depart-vehicule.md`
ou le gabarit `template/produit-vehicule/`.

## Deux thèmes
- **Sombre** (par défaut) : studio noir, texte clair.
- **Clair** : `<html lang="fr" data-theme="clair">`. Tout le site passe en clair, film compris : le film est alors tourné
  dans un studio blanc ou gris clair (le gabarit ne fournit que les couleurs). Fonds `#ffffff` (page) et `#f5f5f7`
  (scène du film, panneaux), texte `#1d1d1f`, secondaire `#6e6e73`, filets `rgba(0,0,0,.10)`, gris neutres froids
  (jamais de beige). Fondus du cadre, vignettage des légendes, fondu vers la section suivante : vers le fond clair.
  Mot géant en dégradé acier foncé, boutons `#1d1d1f` à texte blanc (survol `#3a3a3d`). La section « terrain » garde
  son texte blanc sur photos voilées dans les deux thèmes. Accent par défaut en clair : `#8a6d00` (4,9:1 sur blanc).
- Toutes les couleurs passent par les variables de `:root` (SECTION commun de `site.css`), redéfinies en bloc pour
  `[data-theme="clair"]`. À régler par projet : `--scene` (couleur exacte du fond du studio, mesurée sur le film, pour
  que les bords fondus du cadre ne se voient pas), `--jaune` (seule couleur d'accent), `--mot-haut/-milieu/-bas`.
- En clair, changer aussi `<meta name="theme-color">` (`#ffffff`) et `<meta name="color-scheme">` (`light`).
- Contrastes mesurés en clair (petit texte ≥ 4,5:1, grand ≥ 3:1) : `#6e6e73` = 5,1:1 sur `#fff` et 4,7:1 sur `#f5f5f7` ;
  texte principal 16,8:1 ; boutons 16,8:1.

## Comment la page fonctionne
- **Révélation automatique** : au chargement, le plan 1 (le produit sort du noir, ses arêtes s'allument, la lumière du
  studio monte) **se joue seul, sans défiler** (≈ 6,5 s, à 0,9 × la vitesse réelle, départ en douceur et ralenti
  final), avec la légende du chapitre 1. Elle démarre dès que le film est prêt et que le nom d'ouverture a commencé à
  se dessiner (0,6 s). Le défilement prend ensuite la main **au plan 2** : en haut de page, le film est sur la fin du
  plan 1 (aucun défilement « vide » au début). **Le défilement n'est jamais bloqué** : si on défile pendant la
  révélation, elle se termine en accéléré (≈ 0,55 s mesuré, sans saut d'image ni retour en arrière), puis le film
  rejoint la position du défilement. Une seule fois par chargement : remonter en haut = fin de la révélation, jamais le
  noir. Pas de révélation en mouvement réduit (fin de la révélation affichée d'emblée), ni si la page est déjà plus bas
  au chargement (rechargement au milieu, saut d'ancre), ni sans film. **Les textes d'ouverture** (nom, phrase,
  « Faire défiler ») ne dépendent que du défilement : ils restent affichés pendant et après la révélation et partent
  au premier défilement. Le clic sur le chapitre 1 du menu ramène en haut, sur la fin de la révélation.
- **Film épinglé** (`#film`) : le défilement pilote ensuite le film Kling (plans 2 à 7 : mécanisme qui se déploie, 4 gros
  plans, vue du dessus), lissé à chaque image. Avant le tournage, la page marche en **mode « images »** : la révélation fond K0
  dans K1 au chargement, puis les images clés `k2…k7` se succèdent au défilement (fondus). Le mode « vidéo » s'active
  dès que `window.FILM` existe (`assets/js/film-data.js`) et que le mouvement n'est pas réduit.
- **Transition finale pilotée par le défilement** (jamais de défilement bloqué) : le studio s'efface, il ne reste que
  le produit détouré (calque tiré de la dernière image du film), le mot géant apparaît derrière lui lettre par lettre,
  4 chiffres sont comptés, **pause** (on lit), puis le produit part (ici : pièces tournantes qui démarrent, montée vers la caméra)
  et se fond dans la première photo de la section suivante.
- Une seule horloge pour toute la transition : `Se` (progression, en « écrans »), plafonnée en vitesse dans la boucle.
- `assets/js/film-data.js` livré ici est une carte de temps de référence (film de 7 plans) : il fait tourner la page et
  est **régénéré** pour chaque produit (voir plus bas). Le supprimer = mode « images ».

## Textes provisoires à remplacer (toutes les zones)

| Zone | Où | Texte provisoire actuel |
|---|---|---|
| Titre et description | `<title>`, `<meta name="description">` | « Produit — Accroche du produit… », description de 150 caractères |
| Favicon | `data:` en tête de `index.html` | cercle provisoire, à redessiner |
| En-tête | `.gnav` (SECTION commun) | marque « Marque », liens Produit / Chiffres / Images / Finitions / Comparer, bouton « Acheter » |
| Nom d'ouverture | `.intro__svg` (tracés) + `.intro__sous` | « Produit » + « Ce qu'est le produit, en une phrase courte. » |
| Images clés | `alt` des `.k` | « Produit, plan N : ce que montre l'image (angle, détail) » |
| Menu du film | `#chap` (`data-ch` 0 à 6) | « Chapitre 1 » … « Chapitre 7 » |
| Légendes du film | `LEG` dans `site.js` | « 01 Chapitre 1 » + « Une phrase courte sur ce que montre ce plan… » |
| Mot géant | `#mot` | « PRODUIT » (capitales ; la taille suit le nombre de lettres) |
| 4 chiffres de la transition | `#chiffresFilm` | « 00 min », « 0,0 unité », « 00 % », « 000 g » + « Libellé du chiffre N » |
| Terrain | `#terrain` | « En situation » / « Titre de la section, en une phrase. », 4 étapes « Étape N » + phrase, `alt` des 4 photos |
| Chiffres | `#chiffres` | « Le produit en chiffres. », 8 tuiles « Atout N » avec « 00 », « 0,0 », « 000 » et unités génériques |
| Images | `#images` | « Titre de la galerie. », 4 légendes « Légende de l'image N » + « Détail technique ou contexte », `alt` |
| Finitions | `#finitions` + `NOMS` dans `site.js` | « Trois finitions. », « Finition 1/2/3 » (boutons `aria-label`, `alt`, nom affiché) |
| Comparer | `#comparer` + `MODELES` dans `site.js` | « Quel modèle pour vous ? », fiches « Produit » et « Produit Pro », « Caractéristique N » / « Valeur », prix « 0 000 € » |
| Achat | `#acheter` | « Produit », « Atout 1. Atout 2. Atout 3. », « À partir de 0 000 € », demande de commande (modèles « Produit » / « Produit Pro », note « Une phrase sur la suite… », accusé « Demande envoyée. »), adresse `data-email="contact@exemple.fr"` du `#acForm` |
| Pied de page | `.pied` (SECTION commun) | « Marque », liens, « Maquette · textes provisoires » |

Chiffres de la transition : `data-n` = valeur comptée (nombre entier), `data-txt` = valeur affichée telle quelle, en
fondu (« 4/3 », « 0,0 »). Les provisoires utilisent `data-txt` ; pour un vrai chiffre compté, mettre la valeur dans
`data-n` et retirer `data-txt`. Espaces insécables dans les nombres (`0&nbsp;000&nbsp;€`).

## Médias à produire (liste complète des fichiers référencés)

Les outils `objet_*`, `produit_*`, `fidelite.py` sont dans `scripts/` du skill (copiés dans `tools/` du projet).
Les noms de fichiers ci-dessous sont ceux qu'attend le gabarit (on peut les garder).

| Fichier | Où il sert | Rôle | Outil qui le produit |
|---|---|---|---|
| `assets/img/affiche.webp` | `index.html` (`.k[data-k="0"]`) | 1re image affichée (départ dans le noir ou le clair) avant que la vidéo soit prête | avant le film : `produit_depart_noir.py` (depuis K1) ; après : 1re image du film final (ffmpeg) |
| `assets/img/k1.webp` … `k7.webp` | `index.html` (`.k`) | images clés de fin de chaque plan (mode « images », et raccords du film) | maquette 3D du projet (gabarit `scripts/exemple-maquette/maquette3d.html` + `vues.json`, rendue par `produit_previz.mjs`) → GPT Image « re-render, exact geometry » ; contrôle `fidelite.py`, `produit_planche_k.py`, `produit_overlay_masque.py` ; nettoyage `produit_efface_barres.py` si des barres de lumière apparaissent ; contrôle des prises `produit_controle_prise.py` |
| `assets/img/c7.webp` | `index.html` (`#netA`) | produit détouré, dernière image du film (relais vidéo → calque invisible) | `produit_calque_fin_masque.py` (masque exact de la maquette, recalé par ECC) |
| `assets/img/c7-sans.webp` | `index.html` (`#netB`) | même calque sans les pièces tournantes (pour le départ) | `produit_calque_fin_masque.py` ; réparation sans tout refaire : `produit_repare_sans_pieces.py` |
| `assets/img/piece-0.webp` … `piece-3.webp` | `index.html` (`.piece`, 4 copies par axe de rotation) | pièces tournantes seules, qui tournent au départ | `produit_pieces_fines.py` (affiche les `--x`, `--y`, `--d` à recopier dans le `style` de chaque `.piece`) |
| (pas de fichier) `.disque` | `index.html` | disques flous des pièces en rotation | positions `--x`, `--y` = `centres_pourcent` affichés par `produit_calque_fin_masque.py` |
| `assets/img/terrain-montagne.webp`, `terrain-littoral.webp`, `terrain-ville.webp`, `terrain-main.webp` | `index.html` (`#terrain .sc`) | 4 photos en situation, dans l'ordre d'un usage réel | GPT Image (photos de vie, le produit en référence) → `produit_photos_vie.py` (grain léger + WebP 2400 px) |
| `assets/img/t-detail-1.webp`, `t-detail-2.webp`, `t-detail-3.webp` | `index.html` (tuiles de `#chiffres`) | gros plans des tuiles | recadrages des images clés ou d'images du film |
| `assets/img/image-1.webp` … `image-4.webp` | `index.html` (`#images`) | carrousel de 4 images (ce que le produit produit, permet ou montre) | GPT Image → `produit_photos_vie.py` |
| `assets/img/f-graphite.webp`, `f-argent.webp`, `f-ardoise.webp` | `index.html` (`#finitions`) | une vue par finition (clés `data-f` : `graphite`, `argent`, `ardoise`, simples identifiants) | GPT Image : une vue (guide 3D + image maîtresse), puis retouche de couleur seule pour les autres |
| `assets/img/achat.webp` | `index.html` (`#acheter`) | image de la section achat | une image du film (ffmpeg, image choisie) en WebP : aucune image n'est répétée d'une section à l'autre |
| `assets/video/film.mp4` | `film-data.js` (`bureau`) | film bureau 1920×1080 | `objet_montage_fondu.py` → `<préfixe>_scroll.mp4`, renommé `film.mp4` |
| `assets/video/film-mobile.mp4` | `film-data.js` (`mobile`) | film portrait/mobile 1280×720 | `objet_montage_fondu.py` → `<préfixe>_mobile.mp4`, renommé `film-mobile.mp4` |
| `assets/js/film-data.js` | `index.html` | `window.FILM` : `fps`, `U` (carte défilement → image), `debuts`, `fins`, chemins des deux films | `objet_montage_fondu.py` (imprime `debuts`/`fins` → `montage.json`) + `objet_carte_temps.py` (→ `carte.json`) → `produit_film_data.py montage.json carte.json assets/js/film-data.js` |
| SVG du nom d'ouverture (dans `index.html`, `.intro__svg`) | `index.html` | nom en lettres pleines : le trait se dessine puis la lettre se remplit | `objet_contour_svg.py assets/fonts/inter-var.woff2 "Nom" work/intro.svg opsz=32,wght=600 -0.015` puis coller le `<svg>` (réglages du gabarit : Inter opsz 32, graisse 600, approche −0,015) |
| favicon (`data:` en tête de `index.html`) | `index.html` | icône | à redessiner (SVG en ligne) |

Contrôles du site (scripts `produit_*.mjs`, voir `scripts/README.md`) : captures, enregistrement d'un vrai
défilement, test de la fin (`produit_test_fin.mjs`), remontée avec carte graphique (`produit_test_retour_gpu.mjs`),
calques composités (`produit_calques.mjs`), sections et débordement mobile (`produit_sections.mjs`).

## La demande de commande (section achat, aucune fausse confirmation)
Le site n'encaisse rien. Sous le prix, un formulaire court (modèle en choix unique, nom, e-mail, message facultatif),
réglé par attributs sur `#acForm` :
- `data-email="contact@exemple.fr"` : **sans `data-envoi`**, la messagerie de l'internaute s'ouvre avec un e-mail
  prérempli vers cette adresse (objet « Demande de commande — Nom » + tous les champs) et le message « Votre messagerie
  s'ouvre avec votre demande… » s'affiche ; aucun accusé. À remplacer par l'adresse du client.
- `data-envoi="https://…"` : **envoi réel** (`fetch` POST, `FormData` : `modele`, `nom`, `email`, `message`, `objet` ;
  `data-format="json"` pour du JSON). « Envoi… » et bouton désactivé pendant l'envoi ; accusé `#acOk` seulement après
  une réponse positive ; sinon message d'erreur et bouton réactivé.
- `data-objet` : début de l'objet de l'e-mail.
- Les boutons « Acheter » du comparatif portent `data-modele` (= `value` d'une option du formulaire) et la
  présélectionnent. Modèles : les `value` des boutons radio `name="modele"`.
- Client qui vend en ligne : remplacer le formulaire par `<a class="pastille pastille--grande" href="<page de la
  boutique>">Acheter</a>`.

## Mot géant et nom d'ouverture : tailles automatiques
- **Mot géant** (`#mot`) : `site.js` pose `--lettres` = nombre de lettres du mot ; `site.css` en déduit la taille :
  `font-size: min(calc(138vw / var(--lettres)), calc(252vh / var(--lettres)))` (6 lettres → `min(23vw, 42vh)`, la
  taille de référence ; 9 lettres → `min(15,3vw, 28vh)`), et sur mobile `calc(162vw / var(--lettres))` (6 lettres →
  27vw). Un mot long ne déborde plus. Pour un mot très étroit (I, L) ou très large (M, W), ajuster 138 / 252 / 162.
- **Nom d'ouverture** : `.intro__svg` occupe la largeur de `.intro` mais sa hauteur est plafonnée
  (`max-height: min(7.6vw, 110px)`, mobile `9.9vw`) : un nom court garde la même taille de lettres qu'un nom long.

## Sections (repères, transplantation)
Chaque section est délimitée par les **mêmes repères** dans les trois fichiers (même convention que
`template/produit-vehicule/`) :
`<!-- ===== SECTION nom : début ===== -->` … `<!-- ===== SECTION nom : fin ===== -->`,
`/* ===== SECTION nom : début ===== */` … `/* ===== SECTION nom : fin ===== */`,
`// ===== SECTION nom : début =====` … `// ===== SECTION nom : fin =====`.
`commun` apparaît deux fois dans le HTML (en-tête en haut, pied de page et scripts en bas). Chaque bloc CSS contient
ses règles de base, ses règles mobiles (`max-width: 734px`) et ses règles « mouvement réduit ». Le JS des sections
après le film ne fait rien si son HTML est absent : **retirer une section = supprimer ses trois blocs** (rien ne plante
si on oublie le JS).

| Section | HTML | CSS | JS | Dépendances |
|---|---|---|---|---|
| `commun` | en haut : barre `#bar`, en-tête `.gnav` (logo, liens, `.pastille` « Acheter » → `#acheter`) ; en bas : pied `.pied`, scripts | police Inter, variables des deux thèmes (et alias `--texte`, `--texte2`, `--accent`), base, Lenis, `.bar`, `.pastille`, `.tete`, `.panneau`, `.gnav`, `.pied` | `reduce`, `$`, `$$`, `clamp`, `range`, `sstep`, `outCubic`, Lenis, `allerA` | requis par toutes les sections ; l'apparition de `.gnav` et la barre `#bar` sont pilotées par la boucle de la SECTION film |
| `film` | `#film` : scène `.scene`, cadre `.cadre` (images clés `.k`, vidéo `#v`), mot géant `#mot`, calque `#net` (pièces tournantes, disques), vignettage `.ombre`, nom d'ouverture `.intro`, chiffres `#chiffresFilm`, menu `#chap`, légende `#legende`, indice | `.film`, `.scene`, `.plateau`, `.cadre`, `.mot`, `.depart`, `.disque`, `.piece`, `.intro`, `.chiffres`, `.chap`, `.ombre`, `.legende`, `.indice`, mobile | éléments, réglages (`NK`, `S0`, `FIN`, `T1`, `U1`, `P1`, `P2`, `D`, `PE`, `SB`, `SEND`, `LEG`), mode vidéo, intro, révélation automatique (`REV_*`, `revelation()`), `--lettres`, légendes, `frames`, `trans`, `compte`, **boucle** `loop`, clics du menu ; crochets de test `window.__film`, `__produit`, `__rev`, `__yDe`, `__sAtP`, `__seForce` | commun ; `window.FILM` (`film-data.js`, facultatif) ; section suivante `#terrain` facultative (sans elle, le produit se fond dans le fond de la page) ; appelle `majTerrainBoucle` si elle existe ; médias `affiche.webp`, `k1…k7.webp`, `c7.webp`, `c7-sans.webp`, `piece-0…3.webp`, `film.mp4`, `film-mobile.mp4` |
| `terrain` | `#terrain` (4 `.sc`, voile, titre, 4 textes `.tt`, traits) | `.terrain` … `.terrain__traits`, mobile, mouvement réduit | `majTerrain`, `majTerrainFixe`, `majTerrainBoucle` (appelée par la boucle du film avec `passe`) | commun ; **film** (sa boucle l'anime : `passe`, `ENTREE`) ; `margin-top: -130vh` suppose la scène collante du film juste avant ; médias `terrain-*.webp` |
| `chiffres` | `#chiffres` (`.tete`, `.panneau`, 8 `.tuile`, pile `#pileNiv`) | `.tu`, `.grille`, `.tuile`, `.t__*`, `.t-*`, `.pile`, `.jaune`, mobile | apparition des tuiles, remplissage de la pile (GSAP ScrollTrigger) | commun (`.tete`, `.panneau`, `--jaune`) ; `.tu { margin-top: -30vh }` passe au-dessus de la dernière photo de `terrain` (sans `terrain` : retirer ce `margin-top`) ; médias `t-detail-1.webp`, `t-detail-2.webp`, `t-detail-3.webp` |
| `images` | `#images` (`.tete`, piste `#vuPiste`, 4 `figure.vu__img`, traits `#vuTraits`, flèches `.vu__f`) | `.vu*`, mobile, mouvement réduit | carrousel `vuVa` (flèches, traits, glisser) | commun ; médias `image-*.webp` |
| `finitions` | `#finitions` (`.tete`, `.fi__vue` 3 images, `.fi__choix` 3 boutons `data-f`, `#fiNom`) | `.fi*`, mobile, mouvement réduit | `NOMS`, choix de la finition | commun ; médias `f-*.webp` |
| `comparer` | `#comparer` (`.panneau--co`, 2 `.co__col` avec `data-m`) | `.co*`, `.panneau--co`, mobile | `MODELES` (fiches écrites dans `.co__fiche`) | commun (`.panneau`, `.pastille`) ; lien `href="#acheter"` dans les fiches |
| `acheter` | `#acheter` (image, nom, titre, prix, formulaire `#acForm` : modèle, nom, e-mail, message, bouton `#btAcheter`, état `#acEtat` ; accusé `#acOk` ; lien `#comparer`) | `.ac*`, `.lien`, mobile | demande de commande : validation, envoi réel (`data-envoi`) ou e-mail prérempli (`data-email`) ; les liens `[data-modele]` du comparatif présélectionnent le modèle | commun (`.pastille`, `--erreur`) ; média `achat.webp` ; lien vers `#comparer` |

**Transplanter une section** depuis ou vers `template/produit-vehicule/` : copier ses trois blocs, puis vérifier ses
dépendances. Les outils de base (`$`, `$$`, `clamp`, `range`, `sstep`, `outCubic`, Lenis) ont le même nom dans les deux
gabarits. Couleurs : celui-ci utilise `--porcelain` (texte), `--ash` (secondaire), `--jaune` (accent), `--fond`,
`--carbon`… et définit les alias `--texte`, `--texte2`, `--accent` ; une section venue de l'autre gabarit qui utilise
d'autres variables les trouve ou doit les recevoir dans `:root` (et dans `[data-theme="clair"]`). Une section qui
s'anime image par image (comme `terrain`) doit être appelée depuis la boucle du film du gabarit d'arrivée.

## Constantes à adapter dans `assets/js/site.js`

**Film**
- `NK = 7` : index de la dernière image clé = nombre de plans. Les images `.k` de `index.html` vont de 0 à `NK`.
- `S0 = 0` : plus de défilement sur le fond au début (le plan 1 est joué par la révélation automatique ; gardé pour
  les tests). Le nom d'ouverture s'efface au premier défilement, entre 0,1 et 0,55 écran (`intro` dans la boucle).
- `FIN = 7.4` : écrans de défilement du film, **du début du plan 2 à la vue du dessus** (≈ 1,2 écran par plan de
  5 s ; avant la révélation automatique : 8,6 avec le plan 1). À changer si le nombre de plans change.
- `T1 = FILM.debuts[1]` : temps du film (s) à la fin du plan 1 = début du plan 2, avant son fondu (4,792 s pour la
  carte de référence). Lu dans `film-data.js` : rien à régler si `debuts` est juste. Mode « images » : 4,8 (durée
  nominale de la révélation).
- `U1` : part de la carte `U` atteinte en `T1`, calculée. Le défilement parcourt `U1 → 1` : `timeAt(0) = T1`,
  `timeAt(FIN) = T_END`. La carte `U` produite par les outils ne change pas.
- **Quand le film change** : `film-data.js` régénéré donne la fin du plan 1 (`debuts[1]`, en secondes = `T1`) ;
  recalculer `FIN` : ≈ 1,2 écran × nombre de plans après le plan 1, ou, pour garder exactement la vitesse d'un réglage
  pensé avec le plan 1 au défilement (`FIN₁`, `S0₁`) : `FIN = (FIN₁ − S0₁) × (1 − U1)` (référence :
  (8,6 − 0,35) × (1 − 0,1027) = 7,4). Le plan 1 doit finir immobile : c'est l'image affichée en haut de page.
- **Révélation automatique** (bloc « révélation automatique du plan 1 » de la SECTION film) :

  | Réglage | Valeur | Rôle |
  |---|---|---|
  | `REV_ATTENTE` | 0.6 | s après le chargement avant de lancer la révélation (le nom commence à se dessiner) |
  | `REV_VITESSE` | 0.9 | vitesse de lecture au milieu de la révélation (1 = vitesse réelle du film) |
  | `REV_ELAN` | 0.06 | part de la durée pour le départ en douceur |
  | `REV_FREIN` | 0.3 | part de la durée pour le ralenti final (courbe douce en fin) |
  | `REV_DUREE` | calculée | `T1 × REV_VPLAT / REV_VITESSE` (≈ 6,5 s pour un plan de 4,8 s ; `REV_VITESSE = 1` et `REV_FREIN = 0.2` → ≈ 5,8 s) |
  | `REV_ACCEL` | 0.5 | s : fin accélérée quand on défile pendant la révélation (≈ 0,55 s mesuré jusqu'à la fin du plan 1) |
  | `REV_RAMPE` | 0.15 | s : montée en vitesse au début de cette fin accélérée |
  | `REV_VMIN` | 3 | s de film par seconde au moins pour rejoindre ensuite la position du défilement |
  | `REV_ARRIVEE` | 14 | 1/s : freinage à l'approche de la position du défilement (arrivée sans à-coup) |
  | `REV_LIMITE` | 1 | écrans : page déjà plus bas que ça au chargement → pas de révélation |

  L'horloge de la révélation plafonne le temps visé (`target = min(timeAt(S), horloge)`) tant qu'elle n'a pas rejoint
  le défilement ; le lissage du temps vidéo et la règle « jamais de seek pendant un seek » ne changent pas. Un bond de
  plus de 0,5 écran en une image (rechargement, ancre) pose le film directement à sa place.
- `LEG` : légende de chaque chapitre `['NN Nom', 'phrase']` (le dernier chapitre, la vue du dessus, n'en a pas).
  Si le nombre de chapitres change, adapter aussi dans la boucle : `clamp(Math.round(p - 1), 0, 6)` (chapitre
  courant du menu), `Math.min(5, ci)` et `ci <= 5` (dernière légende = `LEG.length - 1`).
- Fenêtres des légendes (dans la boucle, `const vis = …`) : en mode vidéo, la légende du chapitre `ci` est visible
  pour `p` entre `ci + 0.5` et `ci + 1.32` ; en mode images entre `ci + 0.85` et `ci + 1.6`.
- Vignette de lecture `ombre` : affichée quand `p > 2.4` (à partir des gros plans).
- Menu des chapitres : le chapitre 1 ramène en haut de page (fin de la révélation) ; les autres vont à
  `sAtP(numéro + 1.2)` (un peu après l'image clé du chapitre).
- `frames()` (mode images) : chaque image est tenue puis fondue dans la suivante à partir de la moitié du plan
  (`range(f, 0.5, 1)`), la révélation (jouée seule au chargement) plus longuement (`range(f, 0.05, 1)`).
- `zoomAt` : zoom du dernier plan sur écran portrait, `1 + 0.75 * sstep(range(p, 6.15, 7))` (la vue du dessus
  grossit pour remplir la hauteur du téléphone). Sur bureau : 1.
- Lissage du temps vidéo : `cur += (target - cur) * (1 - 0.8^(dt·60))` (rattrapage de 20 % par image).

**Transition finale** (en écrans de défilement après `FIN`)
- `P1 = FIN + 1.1` : fin de la première zone (studio qui s'efface, mot, recul, chiffres).
- `P2 = FIN + 1.9` : fin de la **pause** (rien ne bouge, « Faire défiler » réapparaît après 0,7 s).
- `D = FIN + 3.35` : écrans de la section (elle mesure `D + 1` écrans, hauteur posée par le script).
- `PE = D + 0.12` : fin du départ dans le défilement.
- `SB = FIN + 2.0`, `SEND = FIN + 3.8` : valeurs de la progression `Se` quand les chiffres sont affichés et quand le
  produit est parti. `progAt(s)` convertit le défilement en `Se` (zone 1 → `SB`, pause = `SB`, départ → `SEND`).
- Vitesses de `Se` : au plus 2,4 unités/s en avant (4 si la page quitte déjà la scène), 4 en arrière.
- Dans `trans()` : fondu du studio `range(u, 0.05, 0.35)` ; recul du détouré `outCubic(range(u, 0.85, 1.65))` et
  `0.36` (36 % plus petit) ; lettres du mot `a = 0.3 + ad * 0.38` (apparition, du centre vers les bords) et
  `b = 0.25 + ad * 0.2` (chassées par le souffle) ; chiffres `range(u, 1.2, 1.8)`, comptage quand `u > 1.2`.
- Départ (`w` = progression depuis la pause) : vitesse de rotation `rps = 0.2 + 16 * (w / 0.8)^2.4` ; pièces nettes
  jusqu'à 4,5 tr/s puis disques flous entre 3 et 10 tr/s ; `SENS` (sens de rotation de chaque axe, ordre des
  `.piece` dans le HTML) ; `TRAIN` (opacité des 4 copies de chaque pièce : **autant de valeurs que de copies** par
  axe dans `index.html`) ; `DIR` (coin vers lequel chaque chiffre est chassé, ordre `h1, b1, h2, b2`) ; le produit se
  soulève `range(w, 0.55, 0.95)`, montée vers la caméra `range(w, 0.85, 1.5)` avec un grossissement jusqu'à ×15.
- Passage vers la première photo : déclenché quand `Se - SB > 1.32`, puis mené au bout seul, dans un sens ou dans
  l'autre (fondu complet en 1,1 s : `dt / 1.1` dans la boucle) : on ne peut pas s'arrêter sur une image à moitié
  fondue.

**Sections**
- Terrain : `ENTREE = 0.16` (part du défilement pour la sortie du fond de la 1re photo) ; les textes s'effacent entre
  0,9 et 0,98 de la section. Dans `site.css` : `.terrain { height: 520vh; margin-top: -130vh }` (460vh sur mobile) —
  la section commence 1,3 écran avant la fin du film — et `.tu { margin-top: -30vh }` (les chiffres passent
  par-dessus la dernière photo).
- `NOMS` (finitions), `MODELES` (comparatif), `compte()` (format des nombres : `toLocaleString('fr-FR')`).
- Crochets pour les tests, à garder : `window.__film` (avec `T1`, `REV_DUREE`), `window.__produit` (avec `cur`, `vt`
  = temps de la vidéo, `rev` = état de la révélation `attente/joue/accel/finie`), `window.__rev`, `window.__yDe`,
  `window.__sAtP`, `window.__seForce` (lus par `scripts/produit_*.mjs`).

**Dans `index.html` et `site.css`**
- `.disque` et `.piece` : `--x`, `--y` (centre, en % du calque) et `--d` (diamètre) donnés par les outils.
- `site.css` : couleurs dans `:root` et `[data-theme="clair"]` (`--jaune` = seule couleur d'accent, un seul chiffre),
  position du produit `.plateau { top: 52% }`, largeur mobile `.plateau { width: 172vw }`, place des 4 chiffres
  `.chiffre.h1/.b1/.h2/.b2`.

## Désactiver une section
Supprimer ses trois blocs (HTML, CSS, JS) entre les repères « SECTION nom : début / fin ». Le JS de chaque section
vérifie que son HTML existe : oublier le JS ne fait pas planter la page. Ensuite, vérifier :

| Section | À vérifier ensuite |
|---|---|
| `terrain` | `site.css` : retirer `margin-top: -30vh` de `.tu` et réduire son haut ; le produit se fond alors dans le fond de la page |
| `chiffres` | liens `href="#chiffres"` (en-tête, pied) ; les tests `produit_test_fin.mjs` et `produit_test_retour_gpu.mjs` lisent `#chiffres` (prendre la section suivante) |
| `images` | lien `href="#images"` (en-tête) ; `produit_calques.mjs` et `produit_sections.mjs` lisent `#images` |
| `finitions` | liens `href="#finitions"` |
| `comparer` | liens `href="#comparer"` (en-tête, section achat) ; `produit_test_retour_gpu.mjs` clique sur ce lien |
| `acheter` | bouton « Acheter » de l'en-tête et des fiches du comparatif (liens `#acheter`) |

## Variante véhicule
`variantes/depart-vehicule.md` : remplacer le départ par défaut par celui d'un véhicule vu du dessus (accélération vers le
haut, flou de vitesse vertical, traînée des feux arrière, reflets du sol qui filent). Pour un site complet de véhicule
(versions, demande d'essai), partir plutôt de `template/produit-vehicule/`.

## Vérifier
`python3 <skill>/scripts/serveur_local.py <ce dossier>`, puis ouvrir l'adresse affichée (`http://localhost:<port>/`) (et la même page avec
`data-theme="clair"`). Sans médias, la console ne doit montrer que des 404 d'images et de vidéos absentes, aucune
erreur JavaScript.
