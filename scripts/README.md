# Outils du skill

Tous les outils se copient dans le dossier `tools/` du projet (macOS, Windows et Linux ; sous Windows, dans le
terminal Git Bash de Claude Code) :

```bash
cp scripts/*.py scripts/*.mjs scripts/*.sh scripts/*.json scripts/requirements.txt <projet>/tools/
cp scripts/logo3d.html scripts/cam.json <projet>/work/            # parcours marque
cd <projet>/tools && npm install                                    # puppeteer-core, playwright-core, three
cd .. && python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt
# Windows : python -m venv .venv && .venv/Scripts/pip install -r tools/requirements.txt
```

- Les scripts Python se lancent **depuis la racine du projet** avec le Python du `.venv` :
  `.venv/bin/python -I tools/<outil>.py …` (Windows : `.venv/Scripts/python -I tools/<outil>.py …`). Dans les tableaux,
  `python` désigne ce Python-là.
- Les scripts Node se lancent **depuis `<projet>/tools`** : `node <outil>.mjs …`, le site servi en local
  (`python3 tools/serveur_local.py` à la racine du projet, qui affiche `http://localhost:<port>/` ; `python` sous Windows).
- **Navigateur** (`chrome.mjs`, utilisé par tous les scripts Node) : aucun navigateur n'est téléchargé, on pilote celui
  qui est installé. Ordre de recherche : Google Chrome, puis Chromium (dont celui de Playwright, `~/.cache/ms-playwright`
  ou `$PLAYWRIGHT_BROWSERS_PATH`), puis Microsoft Edge (toujours présent sous Windows). Pour un autre navigateur :
  `CHROME=/chemin/vers/chrome node shot.mjs …` (Windows PowerShell : `$env:CHROME = "C:\…\chrome.exe"`). Si rien n'est
  trouvé, le script s'arrête en listant les chemins essayés.
  Carte graphique (`argsGPU()`) : `--use-angle=metal` sur Mac, `--use-angle=d3d11` sous Windows, rendu logiciel
  SwiftShader sous Linux (seul rendu WebGL correct sans carte graphique : sinon les vues 3D sortent noires).
  `GPU=logiciel` force le rendu logiciel partout ; `GPU=materiel` laisse Chrome utiliser la carte graphique sous Linux.
- **ffmpeg est facultatif** (`outils_media.py`, utilisé par tous les scripts Python vidéo et par `objet_check_take.sh`) :
  variable `FFMPEG` si elle est définie, sinon le ffmpeg installé, sinon celui du paquet pip `imageio-ffmpeg`
  (`requirements.txt`). **ffprobe n'est plus utilisé** : durée, nombre d'images, taille et cadence sont lus avec ffmpeg
  (`outils_media.py duree|images|infos video.mp4`).
- **potrace est facultatif** : `logo_vectorise.py` prend le programme `potrace` s'il est installé, sinon le paquet pip
  `potracer` (même algorithme, en Python ; mêmes fichiers de sortie). `--moteur potrace|python` force l'un ou l'autre.
- Les scripts qui **filment** la page (`produit_enregistre`, `produit_test_passage`, `produit_test_retour_gpu`,
  `produit_video_fin`, `produit_video_terrain`, `objet_enregistre`) ont besoin, une seule fois, de l'encodeur vidéo de
  Playwright (distinct du ffmpeg ci-dessus) : `cd tools && npx playwright-core install ffmpeg`.
- Prérequis : Node 20+, Python 3.10+, Chrome (ou Chromium, ou Edge). Facultatifs : `ffmpeg`, `potrace`.
- Dépendances Python (`requirements.txt`) : pillow, numpy, opencv-python-headless, fonttools, brotli, skia-pathops,
  imageio-ffmpeg, potracer.
- Polices : `marques_svg.py` utilise les polices classiques du Mac, sinon des polices proches de Windows ou de Linux,
  sinon Archivo (`assets/fonts/`) ; `planche_moods.py` : Arial, DejaVu Sans ou Liberation Sans, sinon la police de Pillow.
- Les fichiers texte (SVG, JSON, JS) sont écrits en UTF-8 sur tous les systèmes.

Chaque script commence par un commentaire : à quoi il sert, ligne d'usage, entrées et sorties.

## Communs (les deux parcours)

| Outil | Rôle | Usage |
|---|---|---|
| `fidelite.py` | fidélité de forme d'une image clé contre le contour 3D exact (part du contour à ≤ 2 px, échelle) | `python -I tools/fidelite.py image_cle masque_3d` |
| `smooth.py` | régularité du mouvement de chaque prise Kling (à-coups) | `python -I tools/smooth.py` |
| `shot.mjs` | capture d'une page (écran ou page entière) | `node shot.mjs url sortie.png [largeur] [hauteur] [pleine_page]` |
| `shots.mjs` | captures à des positions de défilement, film masquable | `node shots.mjs url dossier largeur hauteur 0,1.5,3 [masquer_film]` |
| `pairs.mjs` | captures par sélecteur (comparaison section à section avec un site de référence) | `node pairs.mjs url dossier largeur hauteur '[["nom","sel",0]]' [masquer_film]` |
| `record.mjs` | capture image par image à 60 i/s en temps virtuel, avec une chorégraphie de défilement | `NOVID=assets/video [MOBILE=1] node record.mjs url nom choreo.json` |
| `choreo-bureau.json`, `choreo-mobile.json` | chorégraphies d'exemple pour `record.mjs` (durée, trajets de défilement) | données |
| `package.json`, `requirements.txt` | dépendances Node et Python | `npm install` / `pip install -r` |
| `chrome.mjs` | module commun des scripts Node : chemin du navigateur (`cheminChrome()`, variable `CHROME`) et options de carte graphique selon le système (`argsGPU()`, variable `GPU`) | importé par les scripts : `import { cheminChrome, argsGPU } from './chrome.mjs'` |
| `prix.json` | **grille de prix unique** (crédits Higgsfield par modèle, résolution ou durée), vérifiée le 2026-12-15 ; à corriger ici si l'estimateur donne un autre prix | données, lues par `devis.py` |
| `devis.py` | devis d'un projet : `prix.json` × plan de fabrication (`work/plan-devis.json` : images {modele, resolution, nombre, note}, plans {nom, duree, prises}) ; tableau par poste, total, total de la formule essentielle ; Python 3.9+, bibliothèque standard seulement | `python3 tools/devis.py [work/plan-devis.json] [--prix tools/prix.json] [--md]` |
| `exemple-devis-marque.json`, `exemple-devis-produit.json` | plans d'exemple dont les totaux sont les budgets de référence de `references/higgsfield.md` § 4 (marque 269,75 ; produit inventé 358) | `python3 tools/devis.py tools/exemple-devis-marque.json` |
| `outils_media.py` | module commun des scripts Python vidéo : chemin de ffmpeg (système ou `imageio-ffmpeg`, variable `FFMPEG`), durée, nombre d'images et infos d'une vidéo sans ffprobe | importé par les scripts ; en ligne de commande : `python tools/outils_media.py ffmpeg \| duree video.mp4 \| images video.mp4 \| infos video.mp4` |

## Parcours marque (logo en verre, gabarit `template/marque/`)

| Outil | Rôle | Usage |
|---|---|---|
| `svg_raster.mjs` | logo SVG → PNG haute définition transparent | `node svg_raster.mjs ../sources/ref/logo.svg ../sources/ref/logo-raster.png [hauteur]` |
| `logo_vectorise.py` | logo → géométrie exacte : `-symbole.svg`, `-symbole_contours.json`, `_diff.png` (recouvrement ≥ 0,99) ; programme `potrace` s'il est installé, sinon paquet pip `potracer` | `python -I tools/logo_vectorise.py sources/ref/logo.png assets/img/marque [--seuil 0.5] [--moteur potrace\|python]` |
| `wordmark.py` | logotype en contours (Archivo) et bloc-marque | `python -I tools/wordmark.py wdth wght approche inclinaison assets/img/marque "Nom" assets/img/marque-symbole.svg` |
| `marques_svg.py` | mots-symboles blancs du carrousel de marques (noms fictifs par défaut) | `python -I tools/marques_svg.py [marques.json \| -] [dossier]` |
| `logo3d.html` + `cam.json` | logo extrudé en verre fumé (three.js), caméra commune | page chargée par `render3d.mjs` |
| `views.py` | liste des vues 3D à rendre (une vue + un masque par angle) | `python -I tools/views.py "A:-30,B:-15,C:0" > work/views.json` |
| `render3d.mjs` | rend les vues 3D et leurs masques en PNG | `ENV=… C=… node render3d.mjs ../work/views.json ../work/render` |
| `compose.py` | pose chaque rendu 3D sur le décor maître (référence pour GPT Image), place du logo | `python -I tools/compose.py sources/keyframes/plate-v1.png A B C` |
| `mesure.py` | dérive de forme d'une image clé (IoU, écarts de taille et de position) | `python -I tools/mesure.py image_cle plate masque_3d [planche.png]` |
| `overlay.py` | contour 3D exact superposé à une image clé | `python -I tools/overlay.py image_cle masque_3d sortie.png [marge]` |
| `pasteback.py` | recolle le logo d'une image GPT sur le décor maître | `python -I tools/pasteback.py image_gpt decor masque_3d sortie` |
| `grade.py` | étalonnage commun des images clés | `python -I tools/grade.py entree.png sortie.png` |
| `finalise.py` | image clé finale : sortie GPT telle quelle (aucun collage par défaut) + étalonnage commun + mesure de forme | `python -I tools/finalise.py sources/keyframes/plate-v1.png A B C G D E [--ambiance \| --lumineux \| --sans-grade] [--collage]` |
| `crop.py` | gros plans = recadrages des vues larges, puis masques et mesure | `python -I tools/crop.py prepare` puis `masques` |
| `kling_in.py` | images de début/fin pour Kling (2560×1440) et images du site | `python -I tools/kling_in.py` |
| `takes.py` | télécharge les prises Kling, planches, SSIM des extrémités | `python -I tools/takes.py` |
| `align.py` | mesure le décalage entre fins de prises et images clés | `python -I tools/align.py` |
| `build_film.py` | monte le film (raccords au pixel, table défilement → temps, encodages, `film-data.js` = `window.FILM_MARQUE`) | `python -I tools/build_film.py` |
| `steps_match.py` | images des 3 étapes de la méthode calées sur l'image clé A | `python -I tools/steps_match.py` |
| `ciel_roche.py` | contraste ciel / roche / logo d'un fond | `python tools/ciel_roche.py masque.png image…` |
| `niveau_base.py` | ramène un fond d'ambiance au niveau du fond de base | `python tools/niveau_base.py masque.png entree.png sortie.png [72]` |
| `verre_noir.py` | verre du logo plus noir et neutre sur une ambiance colorée | `python tools/verre_noir.py masque.png entree.png sortie.png` |
| `moods.mjs` | captures du héros dans chaque ambiance + mesure des textes | `node moods.mjs dossier [1440] [900] [url]` |
| `contraste.py` | contraste réel des textes dans chaque ambiance | `python tools/contraste.py dossier_de_moods` |
| `planche_moods.py` | planche légendée des ambiances | `python tools/planche_moods.py dossier sortie.jpg colonnes largeur` |
| `entree.mjs` | contrôle de l'entrée (cadre, texte, en-tête qui ne bouge pas) | `node entree.mjs dossier [url]` |
| `bento_survol.mjs` | grille de projets : noir et blanc puis survol en couleur | `node bento_survol.mjs [dossier] [url]` |
| `test_brief.mjs` | test du formulaire de brief (refus vide, choix unique ; sans `data-envoi` : e-mail prérempli intercepté ; avec `data-envoi` et `ENVOI=1` : accusé ou message d'erreur) | `[ENVOI=1] node test_brief.mjs [url]` |

## Parcours produit (objet filmé, gabarit `template/produit/`)

Deux familles d'outils servent au parcours produit : `objet_*` (montage, stabilisation et calques à partir d'un
détourage, sans maquette 3D) et `produit_*` (maquette 3D, masques exacts, transition finale et contrôles de la page).

**Maquette 3D et images clés**

| Outil | Rôle | Usage |
|---|---|---|
| `produit_previz.mjs` | rend la maquette 3D du produit (guides, masques, projections `_proj.json`) | `node produit_previz.mjs vues.json dossier` |
| `produit_planche_k.py` | planche guide 3D / essais avec contour et fidélité | `python -I tools/produit_planche_k.py K3 sortie.jpg` |
| `produit_overlay_masque.py` | contour exact de la maquette sur une image clé | `python -I tools/produit_overlay_masque.py image masque sortie.jpg [zone]` |
| `produit_efface_barres.py` | efface des barres de lumière du fond sans toucher au produit | `python -I tools/produit_efface_barres.py entree.png masque.png reflet.png sortie.png` |
| `produit_depart_noir.py` | image de départ dans le noir, au pixel près de l'image d'arrivée | `python -I tools/produit_depart_noir.py arrivee.png sortie.png` |

**Prises et montage**

| Outil | Rôle | Usage |
|---|---|---|
| `produit_controle_prise.py` | planche de 12 images, ressemblance des extrémités, pics d'écart | `python -I tools/produit_controle_prise.py prise.mp4 cle_debut.png cle_fin.png planche.jpg` |
| `objet_check_take.sh` | planche de 10 images et écarts image à image d'une prise | `bash tools/objet_check_take.sh prise.mp4 prefixe` |
| `objet_stabilise.py` | échelle constante pendant un plan | `python -I tools/objet_stabilise.py plan.mp4 plan_fixe.mp4` |
| `objet_montage_fondu.py` | monte les plans en un plan-séquence (maître, défilement, mobile) | `FADE=0.25 python -I tools/objet_montage_fondu.py p1.mp4 p2.mp4 … prefixe` |
| `objet_montage_coupe.py` | variante à coupes franches | `python -I tools/objet_montage_coupe.py p1.mp4 p2.mp4 … prefixe` |
| `objet_carte_temps.py` | carte défilement → temps calée sur le mouvement réel (aucune pause) | `python -I tools/objet_carte_temps.py film_maitre.mp4 carte.json [0-118:2.6]` |
| `produit_film_data.py` | écrit `assets/js/film-data.js` (`window.FILM`) | `python -I tools/produit_film_data.py montage.json carte.json assets/js/film-data.js` |

**Calques de fin, textes, photos**

| Outil | Rôle | Usage |
|---|---|---|
| `produit_calque_fin_masque.py` | calques détourés de la dernière image du film (entier et sans ses pièces tournantes) avec le masque exact recalé ; pièces retirées seulement dans le cercle de chaque axe de rotation | `python -I tools/produit_calque_fin_masque.py film.mp4 index K7.png masque.png masque_pieces.png "x,y;…" dossier` |
| `produit_repare_sans_pieces.py` | répare un calque sans pièces tournantes troué hors du cercle de ces pièces | `python -I tools/produit_repare_sans_pieces.py c7.webp c7-sans.webp "x,y;…" [rayon]` |
| `produit_pieces_fines.py` | pièces fines tournantes seules, une image par axe de rotation, pour le départ du produit | `python -I tools/produit_pieces_fines.py c7.webp c7-sans.webp dossier "x,y;…" [demi-côté]` |
| `objet_calque_fin.py` | calque détouré de la dernière image du film à partir d'un détourage (sans maquette 3D) | `python -I tools/objet_calque_fin.py film.mp4 index image_cle.png detoure.png sortie.webp` |
| `objet_nettoie.py`, `objet_bouche.py`, `objet_sol.py` | nettoyer un détourage (bords, trous, voile sous le sujet) | `python -I tools/objet_nettoie.py brut.png source.png sortie.png` (etc.) |
| `objet_grade.py` | assombrit le décor autour du sujet | `python -I tools/objet_grade.py entree.png masque.png sortie.png gain_mur gain_sol horizon` |
| `objet_contour_svg.py` | nom en SVG aux tracés fusionnés, animable (contour ou lettres pleines) | `python -I tools/objet_contour_svg.py police.woff2 "Nom" sortie.svg wght=600` |
| `produit_photos_vie.py` | photos en situation : grain léger + WebP | `python -I tools/produit_photos_vie.py entree.png sortie.webp [2400] [2.6]` |

**Contrôles de la page** (site servi en local ; adresse par `URL=…`, défaut `http://127.0.0.1:4496/`)

| Outil | Rôle | Usage |
|---|---|---|
| `produit_captures.mjs` | entrée, chaque chapitre, chiffres, départ, « Sur le terrain », sections | `node produit_captures.mjs dossier [mobile]` |
| `produit_sections.mjs` | sections après le film, bureau + mobile, débordement horizontal | `node produit_sections.mjs dossier` |
| `produit_page_shot.mjs` | capture pleine page d'une page du projet | `node produit_page_shot.mjs chemin sortie.png [largeur] [dpr]` |
| `produit_enregistre.mjs` | vidéo d'un vrai défilement de toute la page | `node produit_enregistre.mjs dossier [mobile]` |
| `produit_test_fin.mjs` | fin du film image par image : sauts, « deux produits », section qui monte trop tôt | `node produit_test_fin.mjs [continu\|coup\|lent\|retour\|arret] [mobile]` |
| `produit_test_retour_gpu.mjs` | remontée franche avec carte graphique et écran haute densité (bandes noires, lettres manquantes) | `node produit_test_retour_gpu.mjs dossier` |
| `produit_test_passage.mjs` | vidéo du passage départ du produit → première photo | `node produit_test_passage.mjs dossier` |
| `produit_calques.mjs` | nombre de calques composités à la fin du film | `node produit_calques.mjs` |
| `produit_video_fin.mjs` | vidéo de la fin du film au défilement régulier | `node produit_video_fin.mjs dossier [mobile]` |
| `produit_video_terrain.mjs` | vidéo de « Sur le terrain » au défilement régulier | `node produit_video_terrain.mjs dossier [mobile]` |
| `objet_captures.mjs` | captures à des positions du film données en écrans | `node objet_captures.mjs url dossier D [mobile] 3.4 9.8` |
| `objet_enregistre.mjs` | vidéo d'un défilement de toute la page | `node objet_enregistre.mjs url dossier [px] [ms]` |

## Exemples (à lire, pas à lancer tels quels)

| Dossier | Contenu |
|---|---|
| `exemple-logo/` | exemple de symbole en forme de F : `logo_opt.py` et `logo_fit.py` (redessin géométrique d'un logo en droites et congés quand `logo_vectorise.py` ne suffit pas), `crops.json` (cadres des 3 gros plans) |
| `exemple-maquette/` | gabarit de maquette paramétrique neutre (corps arrondi, face avant, commande, une pièce mobile qui pivote) : `maquette3d.html` (maquette 3D en millimètres à copier dans `work/previz/` et à redessiner : cotes `DIM`, pièces, matières ; crochets `window.*` à garder) et `vues.json` (liste de vues pour `produit_previz.mjs`) |

## Installation des outils (étape 0)
| Script | Rôle | Usage |
|---|---|---|
| `installer_outils.sh` | vérifie Node, Python et le navigateur ; installe ce qui manque dans `~/.3d-premium-website/` (Node 22, uv + Python 3.12, Chromium si aucun navigateur), sans droits administrateur, empreintes vérifiées ; écrit `env.sh` | `bash installer_outils.sh --verifier` puis `bash installer_outils.sh` ; ensuite `. ~/.3d-premium-website/env.sh` en tête de commande |
| `serveur_local.py` | sert le site sur `http://localhost:<port>/` : écoute sur 127.0.0.1 et ::1, port libre sur les deux, jamais sur le réseau ; `--strict` pour un port fixe | `python3 tools/serveur_local.py [dossier] [--port 4610] [--strict]` |
