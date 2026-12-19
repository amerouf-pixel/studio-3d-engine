# Parcours marque : étapes 2 à 8

Le logo du client, refait exactement en 3D (panneaux de verre fumé creux, fines arêtes d'aluminium poli), flotte
au-dessus d'un sommet de roche sombre sous un ciel couvert. Au chargement le cadre s'ouvre et le logo tourne seul, très
lentement ; au défilement, un film Kling 4.0 en 5 plans enchaîne des gros plans du logo qui continue de tourner, un
chapitre par service, avec des textes fixes. Puis une page courte et dense. Gabarit :
`template/marque/`. Détail technique du film : `film-marque.md` ; la page : `sections-marque.md`.

## Étape 2 — Le plan → VALIDATION 1 (0 crédit)

### 2a. Le logo, exactement
1. SVG fourni → `cd tools && node svg_raster.mjs ../sources/ref/logo.svg ../sources/ref/logo-raster.png` ; PDF ou EPS
   → export PNG 2 400 px.
2. Isoler **le symbole** (sans le nom). Sans symbole : l'initiale dessinée du logotype, ou le logotype entier s'il est
   court (≤ 6 lettres). Le dire au plan.
3. `.venv/bin/python -I tools/logo_vectorise.py sources/ref/logo.png assets/img/marque` → `marque-symbole.svg`,
   `marque-symbole_contours.json` (plus grande dimension = 800 unités), `_diff.png`. **Cible : recouvrement ≥ 0,99**,
   aucun écart systématique dans `_diff.png` (un liseré de 1 px des deux côtés = anticrénelage, normal). Sinon :
   `--seuil`, ou redessin géométrique en droites et congés (modèle `scripts/exemple-logo/logo_opt.py`, valeur de référence 0,998).
4. Logotype : le vectoriser pareil, ou le composer (`tools/wordmark.py` : planche de 4 essais de largeur, graisse et
   approche dans la police du site). Bloc-marque = symbole à 1,32 × la hauteur de capitale, espace 0,42 ×.
5. « Je n'ai pas de logo » : dessiner un symbole géométrique simple (droites et congés, une forme lisible à 16 px, pas
   de symétrie d'ordre 4, une contre-forme), le montrer au plan avec 2 variantes.

### 2b. Les angles du film, en 3D locale
- `.venv/bin/python -I tools/views.py "A:-30,B:-15,C:0,G:7.5,D:15,E:30" > work/views.json`, puis
  `cd tools && C=../assets/img/marque-symbole_contours.json node render3d.mjs ../work/views.json ../work/render`
  (sans `ENV` à ce stade : fond neutre). Caméra commune `work/cam.json`, verre et profondeur dans `work/logo3d.html`
  (`depth` ≈ 21 % de la largeur du logo, moins pour un logo très fin). Logo fourni en SVG avec un fond blanc : retirer
  le `<path>` du fond avant `svg_raster.mjs`, sinon la vectorisation prend le carré du fond (« recouvrement 1,0000 »).
- Choisir les **3 gros plans** : trois détails signature réels du logo, différents (une extrémité, la plus belle
  courbe, un point de rencontre), cadres 16:9, zoom ×2,4 à ×3 (`film-marque.md` § 1).

### 2b bis. Le positionnement
Si les services donnés et l'activité annoncée ne collent pas (ex. « cabinet d'architecture » avec des services de
rendu 3D, de vidéo et de site web), proposer un positionnement explicite au plan (« studio de visualisation
architecturale »), marqué « à confirmer ».

### 2c. Ce qu'on montre à la validation 1
Une planche (pages locales capturées) : le symbole vectorisé avec sa mesure de recouvrement, les 6 vues 3D à la même
échelle avec les cadres des gros plans dessinés, le storyboard des 5 plans (début → fin, mouvement, durée, chapitre),
le plan du site (`sections-marque.md`, une miniature par section), la palette et l'ambiance du décor (`couleurs.md`
§ 3), le texte du héros et des 4 chapitres en version courte, et le devis estimé (`tools/devis.py`, modèle
`scripts/exemple-devis-marque.json`) : images du film 28,75 crédits (décor, 6 vues, 3 agrandissements), ambiances 13
si un accent est choisi, images de section 18, film 210 en **formule complète** (2 prises sur les 4 mouvements de
caméra) ou 120 en **formule essentielle** (1 prise par plan). Avec une inspiration : la direction tirée de
l'inspiration côte à côte avec le style par défaut (`direction-artistique.md` § 3). Autre univers que la signature
éprouvée (verre fumé sur sommet sombre) : le dire « non éprouvé » et prévoir l'image clé d'essai
(`direction-artistique.md` § 4). Attendre le « oui ».

## Étape 3 — Décor et images clés → VALIDATION 2

1. **Décor maître** : `generate_image` (`prompts.md` § 1, gris basalte) → `sources/keyframes/plate-v1.png`. Toujours le
   point de départ, même si une ambiance couleur est choisie (§ 7 ci-dessous). Univers non éprouvé validé au plan :
   d'abord la seule image clé d'essai A dans cet univers, mesurée et montrée, puis le reste.
2. Rendus 3D avec reflets du décor : `ENV=../sources/keyframes/plate-v1.png C=… node render3d.mjs …`, puis
   `.venv/bin/python -I tools/compose.py sources/keyframes/plate-v1.png A B C G D E` ; régler `work/cam.json` jusqu'à un
   logo grand, centré, bien au-dessus du sommet (≈ 50 % de la hauteur du cadre).
3. Chaque `work/render/compX.jpg` → envoi → `generate_image` « re-render, EXACT geometry » (`prompts.md` § 2) →
   `sources/keyframes/X-gpt-v1.png`. Vérifier le modèle dans chaque réponse.
4. `.venv/bin/python -I tools/finalise.py sources/keyframes/plate-v1.png A B C G D E [--ambiance]` : sortie GPT telle
   quelle + étalonnage commun, mesure. **Aucun collage** du logo sur le décor (refusé : halo et liseré sur les gros
   plans). **Vues larges ≥ 93 % du contour à ≤ 2 px, échelle < 1,6 % ; écart > 10 % = image refaite.** `overlay.py`
   pour regarder.
5. **Gros plans** : `work/crops.json` → `tools/crop.py prepare` → envoi de chaque recadrage → `upscale_image` (4k) →
   `sources/keyframes/final/X2-up.png` → `tools/crop.py masques` (mesure). Puis `tools/kling_in.py` (images Kling
   2 560 × 1 440 + affiches du site) ; `work/film-config.json` si les noms diffèrent de A, B, C2, G2, D2, E.
6. **Maquette sans vidéo** (pour soi et pour les captures de la validation 2 ; on ne donne pas son lien) : la page avec les images clés (`film-data.js` vide : chaque chapitre montre son image) et
   les vrais textes ; captures bureau 1 440 × 900, mobile 390 × 844, et film masqué (`tools/pairs.mjs … 1`).
7. **VALIDATION 2** : planche des 6 images clés à la même échelle, cadres des gros plans, mesures, maquette, devis du
   film (`work/plan-devis.json` → `python3 tools/devis.py work/plan-devis.json --md`, prix confirmé par l'estimateur,
   solde lu avant) en deux options : formule complète 210, formule essentielle 120 (risque : un plan raté coûte une
   prise de plus). **Aucune vidéo sans un accord qui nomme le montant** (« formule complète », « go 120 »…).

## Étape 4 — Le film (Kling 4.0)
5 appels `generate_video` (`higgsfield.md`, prompts `prompts.md` § 3 : les détails du logo décrits en mots physiques).
Images de raccord = les mêmes fichiers d'un plan à l'autre. Vérifier `model: kling4_0` dans chaque réponse, noter
chaque job dans le journal.

## Étape 5 — Prises et montage
`work/takes.json` → `tools/takes.py` (téléchargement, planches image par image, SSIM des extrémités) → chaque planche
regardée à 200 % : **aucune déformation**, rien d'incrédible dans le verre → `tools/smooth.py` (régularité) →
`work/choix.json` → `tools/build_film.py` (raccords au pixel, table défilement → temps, encodages, `film-data.js`) →
vérifier `work/raccords.txt` (SSIM 1,000 aux jonctions). « Double » visible : `tools/align.py` ; **jamais de fondu vers
l'image clé fixe.** Détail : `film-marque.md` § 3-4.

## Étape 6 — La page
Partir de `template/marque/index.html` (textes provisoires) et réécrire chaque section selon `sections-marque.md`, avec
les choix de la direction artistique ; à la fin, chercher qu'aucun texte provisoire ne reste (« Titre du », « Service 1 »,
« 0,0 unité », `exemple.fr`…) et renseigner l'adresse de contact dans `data-email` du formulaire. Images de
section : 3 sculptures abstraites pour la méthode (`steps_match.py`), 6 photos de campagne pour les projets
(`prompts.md` § 6). Chiffres et prix non fournis : plausibles, « à confirmer » dans `NOTES.md`. Entrée du cadre,
textes fixes, hauteurs des chapitres et en-tête sans mouvement sont déjà dans le gabarit : ne pas les casser.

## Étape 6 bis — Transition créative de fin de film (si une bonne idée a été validée à la validation 1)
Par défaut, la page monte par-dessus la dernière image du film (validé). Si une transition créative a été choisie
(`animations.md` § 7 : le logo rejoint l'en-tête, la caméra traverse le verre, le logo se sépare en icônes…), la
fabriquer depuis le calque détouré de l'image clé E (masque exact du rendu 3D), pilotée par le défilement, sans pause
bloquante ; la tester lente, rapide et en retour arrière avec la carte graphique. Nouveau : la montrer avant de la
généraliser.

## Étape 7 — Ambiance couleur (si un accent a été choisi)
Aperçu sans vidéo dès que l'image clé A est finie : recoloration de A (`prompts.md` § 5, 3,25 crédits), mesures
(`fidelite.py`, `ciel_roche.py`), verre noir (`verre_noir.py`), sélecteur `?ambiances` dans la page, lisibilité
calculée par `assets/js/mood.js`. Pour tourner tout le film dans cette ambiance : refaire le décor maître dans la
couleur avec le gris en référence, relancer l'étape 3 dessus, `verre_noir.py` sur chaque image clé, puis les gros plans.
Tout le détail et les seuils : `ambiances.md`.

## Étape 8 — Contrôles et livraison
- Entrée : `node tools/entree.mjs work/entree` (cadre ouvert en 1,6 s, texte à 0,9 s, en-tête en fondu seul de 1,3 à
  2,1 s, position verticale de l'en-tête 0 px à chaque instant).
- Brief : `node tools/test_brief.mjs <url>` (envoi vide refusé, champs signalés, un seul choix par groupe, e-mail
  prérempli vers `data-email` ou, avec `data-envoi` et `ENVOI=1`, accusé ou message d'erreur, zéro erreur). Projets : `bento_survol.mjs`.
- Captures 1 440 × 900 et 390 × 844 de chaque section (défilement progressif), page **film masqué**, zoom à 200 % sur
  chaque visuel et chaque raccord, mobile sans débordement, mouvement réduit (aucune vidéo, gros plans fixes), test avec
  carte graphique (`pieges-techniques.md` § 3).
- Ambiances : `node tools/moods.mjs work/moods-d 1440 900` et `… 390 844`, puis `contraste.py` (aucun élément sous la
  cible) et `planche_moods.py`.
- Vidéos de démonstration en temps virtuel : `cd tools && NOVID=assets/video node record.mjs <url> scroll-desktop
  ../work/rec/choreo-bureau.json` (et `MOBILE=1 … scroll-mobile ../work/rec/choreo-mobile.json`), puis
  `ffmpeg -framerate 60 -i _raw/<nom>/f_%05d.jpg -c:v libx264 -pix_fmt yuv420p -crf 20 ../rendu/<nom>.mp4`. Adapter la
  chorégraphie aux sections du client.
- `NOTES.md` à jour, puis livraison (`SKILL.md` § Livraison).

## Décliner le site pour un autre métier (même logo, même film)
0 crédit hors images de section. Le métier doit **incarner le mood** (épique, premium, cinématique : studio de
production, tech premium, fonds d'investissement…). En cas de doute, proposer 3 ou 4 positionnements avant d'écrire.
