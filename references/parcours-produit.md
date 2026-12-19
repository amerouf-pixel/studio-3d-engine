# Parcours produit : étapes 2 à 8

Un produit (réel ou inventé) se révèle dans un studio noir ; le défilement pilote un film Kling 4.0 qui en fait le
tour, avec des gros plans sur ses détails, et finit sur une vue « signature » (le dessus) qui devient la transition :
le studio s'efface, un mot géant apparaît derrière le produit, les chiffres clés se comptent, puis le produit part.
Ensuite, des photos de vie racontent son usage. Gabarit : `template/produit/` (objet) ; véhicule :
`template/produit/variantes/depart-vehicule.md` ou `template/produit-vehicule/`.

Différence avec le parcours marque : on ne refait pas un logo en 3D. La forme du produit vient de sa **source de
vérité** (`coherence.md` § 1) : l'image maîtresse validée pour un produit réel, une maquette 3D en millimètres pour un
produit inventé.

## Étape 2 — Le plan → VALIDATION 1 (0 crédit)

### 2a. Le sujet
- Produit réel : vérifier l'identité exacte (marque, modèle, version, couleur). La marque réelle d'un tiers (pas celle
  de la personne) reste en local, maquette non officielle.
- **Sujet rigide et lisible** de préférence : faces planes, arêtes nettes. Un véhicule tient en vidéo IA ; un objet
  à pièces fines (petites ouvertures répétées, arêtes très minces) morphe. Prévenir si le produit a des pièces fines, transparentes, du texte ou des pièces qui
  se replient (prévoir plus de prises).

### 2a bis. Produit réel : une maquette de volumes aide aussi
Même pour un produit réel, une maquette de volumes simple (rapports mesurés sur les photos) sert à choisir les angles
du film, à faire les guides de caméra et la planche de la validation 1. **La vue finale du film ne montre que des faces
documentées** : si aucune photo ne montre le dessus, on ne l'invente pas (finir par exemple sur un profil incliné de
30° plutôt que sur une vue du dessus).

### 2b. Produit inventé : la maquette 3D
Partir du gabarit `scripts/exemple-maquette/maquette3d.html` (three.js, paramétrique, en millimètres : un corps
arrondi, une face avant, une commande, une pièce mobile qui pivote) et de `scripts/exemple-maquette/vues.json` (une vue
par image clé : lacet, tangage, distance, cible). Le copier dans `work/previz/maquette3d.html` et le redessiner pour le
produit ; `tools/produit_previz.mjs vues.json dossier` le rend en PNG (autre nom de page : variable `PAGE`). Ce que la maquette doit contenir :
- **les parties en millimètres** : un objet `DIM` (cotes de chaque pièce), sol en y = 0, avant du produit vers +z ;
  un bloc par pièce ; les pièces mobiles dans leur propre groupe, avec leur axe ;
- **les crochets attendus par `produit_previz.mjs`** : `window.ready = true` une fois la scène prête ;
  `window.renderView(v)` → image PNG en data URL ; `window.project(pts)` → positions en px, dans la dernière vue
  rendue, de points 3D en mm (cotes, centres des pièces qui tournent) ; utiles en plus : `window.setFold(f)`
  (0 = déployé, 1 = rangé), `window.setFinish(nom)`, `window.bbox(f)` ;
- **les modes de `renderView`** : `beauty` (studio noir, sol laqué), `mask` (silhouette blanche sur noir, pour les
  masques exacts), `lines` (arêtes, pour les guides), `clay` (volumes gris) ; `only: 'pieces'` ne rend que les pièces
  marquées comme telles (masque des pièces fines ou mobiles).
- **`vues.json`** : une liste `[{ name, w, h, yaw, pitch, dist, target, fov, fold, mode, ortho, finish, stagger,
  exposure, floor, pts }, …]` (lacet et tangage en degrés, distance et cible en mm) : vues de la planche de design
  (`d_*`), une vue par image clé (`k0_noir`, `k1_replie` … `k7_dessus`), une par finition (`f_*`).
- Dessiner un produit original avec **un détail signature** repris partout (ex. un biseau poli de 4,5 mm,
  « fil d'argent », repris sur les charnières, les boutons et les bagues) et, si un accent est choisi, la lumière
  ou la matière qui le porte (`couleurs.md` § 4).
- Fixer les dimensions (déployé, rangé), les pièces mobiles et leurs collisions, les finitions (2 ou 3 teintes).
- Écrire la **liste des comptages** (ex. 2 pièces mobiles, 4 pièces fines, 1 grille, 4 LED + 1 bouton, 4 pieds) et
  les **rapports** (pièce mobile / corps 0,56 ; détail / face 0,68 ; largeur / longueur 0,47).
- Pièges de modélisation : sens d'un contour qui inverse un retrait (corps évasé, LED cachées) ; vue du dessus avec
  le vecteur « haut » (0, 0, 1) pour avoir l'avant en haut ; vérifier quel côté est la droite du produit dans le repère
  three.js avant d'écrire « droite » ou « gauche » dans un prompt.
- Nom inventé vérifié (`questionnaire.md`).

### 2c. Le plan des animations (à faire valider)
Une planche par sujet, en pages HTML locales capturées (`scripts/produit_page_shot.mjs`), avec le coût en bas :
1. **Design** : vues de la maquette (ou photos de référence annotées), détail signature, ce qu'on comptera, finitions.
2. **Plans du film** : pour chaque plan, image de début → image de fin (rendus de la maquette, `produit_previz.mjs`),
   mouvement, durée, légende. Schéma par défaut, **un seul tour dans un seul sens** :
   1. révélation dans le noir (seul le détail poli s'allume, puis la lumière du plafond) ;
   2. (si le produit en a) la pièce mobile en action, caméra qui recule (mécanisme qui se déploie, ouverture) ;
   3. à 5. trois gros plans en orbite sur les points forts (objectif, commandes, mécanisme…) ;
   6. trois-quarts arrière ;
   7. montée au-dessus jusqu'à la vue du dessus, produit orienté vers le haut du cadre.
3. **Transition finale** (variante selon le produit) : studio qui s'efface, mot géant derrière, recul, chiffres, pause,
   puis départ (objet à pièces tournantes : elles démarrent et il monte vers la caméra ; véhicule : départ vers le
   haut ; objet posé : il s'éloigne dans le noir et la section suivante monte par-dessus).
4. **Plan du site** : maquettes miniatures de chaque section (`sections-produit.md`) avec l'animation de chacune et son
   statut dans `animations.md` (✅ par défaut ; 🟡 signalé « nouveau »).
5. **Coût** : devis estimé avec `tools/devis.py` (modèle `scripts/exemple-devis-produit.json`) : images du studio
   (Nano Banana 3 4k, 2 crédits l'image, 2 essais par vue : 28 pour la maîtresse et 6 vues, + 6 de finitions), film
   (plans de 5 s × 2 prises × 18,75 en formule complète ; 1 prise en formule essentielle), photos de vie (≈ 24).
   Référence pour un produit inventé en 7 plans : 358 crédits au total, formule complète (`higgsfield.md` § 4).
6. **Avec une inspiration** : la direction tirée de l'inspiration côte à côte avec le style par défaut, et la liste
   « repris / gardé par défaut » (`direction-artistique.md` § 3).
Attendre le « oui ». Corriger et remontrer autant que nécessaire.

## Étape 3 — Les images clés → VALIDATION 2

Images du studio (tout ce qui précède la vidéo) en **Nano Banana 3** (`nano_banana_3`, `resolution: 4k`, `aspect_ratio: 16:9`, `thinking_level: high`, jusqu'à 14 images de référence, 2 crédits l'image) ; prompts : `prompts.md` § Produit ; règles de `coherence.md`
appliquées sans exception. Nouveau modèle : si une vue dérive malgré les références, la refaire avec GPT Image 2.6
(high, 4k, 3,25 crédits), éprouvé. Les photos de mise en situation restent en GPT Image 2.6.
1. **Image maîtresse** (trois-quarts avant, caméra légèrement basse, produit grand) :
   - produit réel : avec une capture d'un studio de référence comme référence de **style** seulement ;
   - produit inventé : avec le rendu guide de la maquette en 1re référence (géométrie et caméra exactes).
   2 essais, garder la plus fidèle, contrôler à 200 %.
2. **Studio plus sombre** si besoin (« seul l'objet se révèle par la lumière ») : édition de la maîtresse, pas un
   assombrissement local au masque (le mur vu à travers une vitre reste clair).
3. **Autres vues** (une par fin de plan) : guide en 1re référence, maîtresse en 2e, recadrage du détail en 3e pour un
   gros plan ; produit réel : édition « the same … now seen from … ». « No visible light source in the frame. »
4. **Départ dans le noir** au cadrage exact de l'image d'arrivée, jamais rapproché (un départ zoomé de × 1,10 « pour
   faire reculer la caméra » donne un dézoom refusé) : fabriqué en local (`produit_depart_noir.py`, 0 crédit), ou par
   édition « lights switched off » de la maîtresse puis vérifié par ECC (décalage 0).
5. Sources de lumière visibles dans le fond : `produit_efface_barres.py` (masques exacts), pas d'inpainting.
6. Finitions : une vue dédiée en teinte principale, puis « change only the colour of the anodized aluminium » pour les
   autres teintes. Ces images ne servent qu'à la section Finitions.
7. **Thème clair** (si choisi) : même méthode, mais studio blanc ou gris clair (« bright seamless light-grey photo
   studio, no visible floor line, soft contact shadow, neutral colour, no beige »), produit toujours la chose la plus
   contrastée du cadre. La révélation part alors du **blanc** au lieu du noir : image d'arrivée fondue vers le blanc,
   fabriquée en local sur le principe de `produit_depart_noir.py`. Mesurer la couleur moyenne du fond (aucune dérive
   chaude). Nouveau : le montrer sur la planche de la validation 1.
8. **Mesurer** chaque vue (contour contre le masque, témoins, comptages, rapports : `coherence.md` § 3) ; planche à la
   même échelle (`produit_planche_k.py`) ; devis du film (`tools/devis.py`, prix confirmé par l'estimateur) en deux
   options, formule complète et formule essentielle. **VALIDATION 2 : aucune vidéo sans un accord qui nomme le
   montant.**

## Étape 4 — Le film (Kling 4.0)

- `generate_video` : `model: kling4_0, mode: image-to-video, resolution: 1080p, duration: 5, aspect_ratio: 16:9`,
  `medias: [start_image, end_image]` ; prises : tableau « Décisions de production » de `SKILL.md` (formule complète :
  2 par plan, 37,5 crédits le plan). Images envoyées en 2 560 × 1 440 JPEG 95,
  mêmes fichiers d'un plan à l'autre. Prompts et suffixe de rigidité : `prompts.md` § Produit.
- Contrôle de chaque prise : `produit_controle_prise.py` (ressemblance début/fin ≥ 0,96, pics d'écart, planche de 12
  images) + régularité (un à-coup isolé écarte la prise) + regard à 200 % (`coherence.md` § 5).
- Pièces fines qui se déploient : prompt d'appoint, et prévoir une reprise.
- Avant de payer la révélation, on peut faire valider son ambiance par un aperçu local (image d'arrivée + son alpha,
  lumière qui monte en rendu sous-pixel ; jamais le `zoompan` d'ffmpeg, qui saccade au pixel).

## Étape 5 — Montage et moteur

1. `objet_montage_fondu.py` (FADE 0,25 s ; 1re image de chaque plan retirée) : coupe à la 1re image redessinée + fondu
   de 6 images **en plein mouvement**. Sorties : film bureau 1 920 × 1 080 (image clé toutes les 4 images, BT.709) et
   film mobile 1 280 × 720. Géométrie aux raccords < 0,3 px (ECC) ; un « saut » restant vient de l'exposition.
2. Plan qui change d'échelle (recul pendant la révélation) : `objet_stabilise.py`.
3. **Carte de vitesse** `objet_carte_temps.py` : le défilement suit le mouvement réel, **aucun palier**. Un plan où le
   sujet est petit ou où seule la lumière change reçoit trop peu ou trop de défilement : bonus par plage d'images
   (exemple : `0-118:2.6 119-232:3.6 690-804:1.6`) jusqu'à 11-17 % du défilement par plan. Résultat dans
   `assets/js/film-data.js` (`window.FILM`).
4. Lissage du temps : rattrapage 20 % par image corrigé de la fréquence, jamais de seek pendant un seek, viser
   `duration − 0,001` en fin de course.
4 bis. **La révélation (plan 1) se joue toute seule au chargement** ; tout le reste suit le défilement :
   - la vidéo avance seule de 0 à la fin du plan 1 (`T1`, juste avant le fondu vers le plan 2), à 0,9 × la vitesse
     réelle avec un départ et une fin en douceur (≈ 6,5 s pour un plan de 5 s), 0,6 s après le chargement ;
   - la carte de vitesse ne change pas : en haut de page le film est sur `T1`, et le défilement va de la part de la
     carte atteinte en `T1` jusqu'à la fin ; la page ne garde plus de défilement pour le plan 1 (réduire `FIN` d'autant) ;
   - **jamais de blocage** : si la personne défile pendant la révélation, elle se termine en accéléré (≈ 0,55 s, sans
     saut ni recul) puis le film suit le défilement ; plus tard, en remontant tout en haut, on reste sur `T1` (jamais
     le noir) ; rien ne se joue si la page est rechargée plus bas, après un saut d'ancre, sans film ou en mouvement
     réduit (image de fin de révélation directement) ;
   - **les textes d'ouverture restent affichés** (nom, phrase, invitation à défiler) pendant et après la révélation, et
     ne partent qu'au premier défilement ;
   - la légende du chapitre 1 suit le temps réellement affiché (elle n'apparaît pas avant que le produit soit révélé) ;
     le clic sur le chapitre 1 ramène en haut, sur `T1`.
   Réglages (`REV_ATTENTE`, `REV_VITESSE`, `REV_ELAN`, `REV_FREIN`, `REV_ACCEL`…) : `README.md` des gabarits produit.
   Si un mot d'ouverture reste par-dessus le produit éclairé, le placer au-dessus du sujet ou l'alléger.
5. Plateau reculé : sujet ≈ 60 % de la largeur, bords fondus à 0 + vignettage radial doux (sinon on voit un cadre).
6. Menu vertical des chapitres à droite, légendes en bas à gauche **pendant le mouvement**, vignettage pour les lire.
7. Affiche = 1re image du film final.

## Étape 6 — La transition finale (pilotée par le défilement)

Constantes et code : `template/produit/README.md`. Principe (validé) :
- Zones en écrans après la fin du film `FIN` : `FIN → P1` (studio qui s'efface, mot, recul, chiffres), `P1 → P2`
  **pause** de 0,8 à 0,9 écran (rien ne bouge, « Faire défiler » réapparaît), `P2 → fin` (départ). Une seule
  progression `Se` qui suit le défilement à rythme plafonné (gabarit produit : 2,4 unités/s en avant, 4 en arrière ; gabarit
  véhicule : 1,6 et 3, en avant seulement une fois la dernière image du film affichée). Le film reste sur sa dernière image tant
  que `Se > FIN`. **Aucun blocage, aucun retour automatique** (un retour forcé au milieu de la pause fait clignoter la
  page en allers-retours). Rechargement en bas de
  page : la transition est posée finie.
- Calque détouré de la dernière image (`produit_calque_fin_masque.py` ou `objet_calque_fin.py`), **sous** la vidéo en
  fondu enchaîné. Durée du fondu du studio selon la mesure du studio (exemple : studio à 0,3/255, fondu sur 0,3 unité).
- Mot géant derrière le produit, visible seulement après le relais : lettres depuis le centre (départ `FIN + 0,7 +
  d × 0,38`, sur 0,5 unité), du flou (14 px) au net + montée de 12-14 % ; dégradé acier en `background-clip: text`
  (studio noir mat : `#55585e → #141518` ; acier brillant : `#F4F5F6 8 %, #BFC3C9 52 %, #80858D 96 %`).
- Recul du produit (× 0,6 à × 0,64, `outCubic`), puis 4 chiffres autour (coins à 24vh et 58vh, 44-84 px, unités en
  accent en exposant) comptés en 2,4 s (`power4.out`, décalage 0,12, format local), une petite source centrée en bas
  (« chiffres constructeur… » ou « à confirmer »). Les chiffres sortent avant le départ.
- Départ :
  - **objet à pièces tournantes** (gabarit produit par défaut) : les vraies pièces fines découpées
    (`produit_pieces_fines.py`) tournent de plus en plus vite (sens alternés, traîne de 4 copies), puis disques flous ;
    le souffle chasse le mot et les chiffres ; le produit se soulève, flotte en horloge réelle, montée vers la caméra avec flou de mise au point ; puis le produit, réduit à une surface floue, se
    dissout dans la première photo de vie (fondu déclenché au seuil puis mené à terme seul en 1,1 s) ;
  - **véhicule** : accélération vers le haut, flou de vitesse vertical, traînée du feu arrière, reflets du sol qui
    filent (`template/produit/variantes/depart-vehicule.md`) ; court ;
  - **objet posé** (validé) : il recule (`échelle × (1 − 0,42·r)`, `r = sstep(range(w, 0.05,
    1.25))`), s'assombrit (`brightness(1 − 0,4·r)`) et s'efface (`opacité 1 − 0,35·sstep(range(w, 0.7, 1.3))`), le mot et
    les chiffres s'effacent en montant de 16 px avec un flou de 8 px, et la 1re photo se déclenche plus tôt (`Se − SB >
    1.0`) ; l'objet reste visible jusqu'au relais (sinon 1,6 s d'écran presque noir) ;
  - **autre idée propre au produit** (obturateur qui se ferme, lumière qui envahit l'écran, aiguilles qui
    s'emballent…) : catalogue dans `animations.md` § 7, à proposer à la validation 1 chaque fois qu'une bonne idée existe.
- Tester tous les gestes : `produit_test_fin.mjs` (continu, lent, coup, retour, arrêt, mobile), `produit_test_passage.mjs`,
  `produit_video_fin.mjs`, et `produit_test_retour_gpu.mjs` avec carte graphique.

## Étape 7 — La page après le film

`sections-produit.md` : photos de vie racontées dans l'ordre, chiffres en tuiles, images « filmées par le produit »,
finitions, comparaison côte à côte, achat ou essai, pied de page. Prompts des photos : `prompts.md` § Produit.

## Étape 8 — Contrôles, puis livraison (le lien du site n'est donné qu'ici)

- Vrai défilement enregistré (`produit_enregistre.mjs` ou `objet_enregistre.mjs`, Chrome système, molette) et planches à
  3 images/s : aucun écran noir > 0,5 s, aucun saut aux raccords, relais invisible (écart < 1/255 sur le sujet).
- Captures bureau 1 440 × 900 et mobile 390 × 844 DPR 2 à chaque chapitre (`produit_captures.mjs`), page film masqué,
  console sans erreur, mouvement réduit (aucune vidéo, images fixes).
- **Carte graphique + Retina** : `produit_test_retour_gpu.mjs`, comptage des calques (`produit_calques.mjs`, ≈ 10 au
  plus) ; voir `pieges-techniques.md` § 3.
- Mobile : film allégé, la vue du dessus grossit (×1,75 gabarit produit, ×2,5 gabarit véhicule) pendant la montée, chiffres en haut et en
  bas, menu masqué, légende sous l'image, aucun débordement (mesuré 0 px).
- `NOTES.md` : retours dans l'ordre, prises retenues et pourquoi, mesures, journal des crédits, défauts restants
  honnêtes. Puis livraison (`SKILL.md` § Livraison).
