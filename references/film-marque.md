# Parcours marque : le film du logo (conception, fabrication, moteur)

## 1. Conception (storyboard)

Une seule scène, un seul objet : le symbole du client en verre fumé creux, immobile au-dessus d'un sommet, qui
**tourne lentement sur lui-même dans un seul sens** de −30° à +30° pendant tout le film. La caméra le parcourt :
plan large → gros plans sur des détails réels du logo → recul final. Chaque chapitre = un service.

### Angles (valeurs de référence, à garder sauf raison forte)
| Image clé | Rotation (yaw) | Cadre | Rôle |
|---|---|---|---|
| A | −30° | large | début du héros |
| B | −15° | large | fin du héros (8 s de rotation lente) |
| C → C2 | 0° | gros plan = recadrage de C | chapitre 1 |
| G → G2 | +7,5° | gros plan = recadrage de G | chapitre 2 |
| D → D2 | +15° | gros plan = recadrage de D | chapitre 3 |
| E | +30° | large | fin du chapitre 4 (recul) |

Dans `film.js` : `YAW = [[-30,-15],[-15,0],[0,7.5],[7.5,15],[15,30]]` (sert au code de télémétrie, qui n'est pas affichée sur la page par défaut).

### Choisir les gros plans
Chaque gros plan cadre un **détail signature réel du logo**, différent d'un chapitre à l'autre, et la caméra passe de
l'un à l'autre par un mouvement simple et lisible :
- C2 : une extrémité marquante (ex. le bout arrondi d'une barre, zoom ×2,4) → travelling avant depuis B ;
- G2 : la plus belle courbe (ex. un grand arrondi extérieur, ×2,67) → la caméra longe la forme ;
- D2 : un point de rencontre ou de tension (ex. la jonction en damier de deux pièces, ×3) → la caméra descend ;
- E : recul jusqu'au plan large.
Règles : boîte de recadrage en 16:9 exact, zoom ×2,4 à ×3 (au-delà, l'agrandissement invente du détail), le détail
occupe le cadre, jamais deux gros plans sur la même zone. `work/crops.json` (exemple : `scripts/exemple-logo/crops.json`).

### Plans Kling (5)
| Plan | Début → fin | Durée | Prises (formule complète) | Mouvement |
|---|---|---|---|---|
| P1 | A → B | 8 s | 1 | caméra fixe, rotation lente ~15° (joue seule au chargement) |
| P2 | B → C2 | 6 s | 2 | travelling avant vers le détail 1 |
| P3 | C2 → G2 | 6 s | 2 | la caméra longe la forme jusqu'au détail 2 |
| P4 | G2 → D2 | 6 s | 2 | la caméra descend jusqu'au détail 3 |
| P5 | D2 → E | 6 s | 2 | recul jusqu'au plan large |
Les images de raccord sont **les mêmes fichiers** d'un plan à l'autre (fin de N = début de N+1).
Coût (`scripts/prix.json`) : P1 30 + 4 × 2 × 22,5 = **210 crédits en formule complète** (par défaut, 2 prises sur
les mouvements de caméra), **120 en formule essentielle** (1 prise par plan, seulement si la personne la choisit à la
validation 2). Durées et prises : tableau « Décisions de production » de `SKILL.md`. Prompts exacts : `prompts.md`.

**Storyboard à montrer avant toute vidéo** : planche des 6 images clés à la même échelle, cadres des recadrages
dessinés sur les vues larges (`crop.py prepare` → `work/render/crops.jpg`), mouvement et texte de chaque chapitre.
Puis demander l'accord explicite avec le devis (`tools/devis.py`).

## 2. Fabrication des images clés (anti-dérive)

1. Décor seul généré une fois (4K, centre du ciel vide, prompt `prompts.md`) → `sources/keyframes/plate-v1.png`.
2. Logo extrudé exact rendu en three.js (`work/logo3d.html` + `tools/render3d.mjs`, Chrome sans interface), une vue +
   un masque blanc par angle, caméra commune `work/cam.json` (réglage de référence : `{"pitch":-10,"dist":2650,"looky":-150,
   "elev":-6,"fov":30}`, logo incliné de 10°, profondeur 170 pour un logo de 800 unités de large, verre teinte
   `0x0d0e10` opacité 0,5, arêtes 4,2). Reflets : `ENV=../sources/keyframes/plate-v1.png` (le décor lui-même).
3. `tools/compose.py` : rendu posé sur le décor → `work/render/compX.jpg` ; régler `cam.json` jusqu'à ce que le logo
   soit grand et bien placé au-dessus du sommet.
4. Envoi de chaque composition à GPT Image 2.6 (high, 4K, 16:9) avec le prompt « re-render, EXACT geometry ».
   GPT garde la silhouette mais redessine un peu les nuages : c'est accepté.
5. `tools/finalise.py` : sortie GPT telle quelle + étalonnage commun (`--ambiance` pour un film en couleur sombre, `--lumineux` pour une ambiance claire et lumineuse)
   → `sources/keyframes/final/X.png`, puis mesure `fidelite.py` (contour 3D exact → arête la plus proche).
   **Aucun collage par défaut** : la méthode `--collage` (logo GPT recollé sur le décor maître) laisse un halo puis un
   liseré visibles sur les gros plans ; ne la proposer qu'annoncée, avec un avant/après.
   Seuils : vues larges ≥ 93 % du contour à ≤ 2 px, échelle à < 1,6 % (valeurs de référence : 97-100 %) ; gros plans ×3
   88-96 % sans dérive à la superposition. Écart > 10 % : on refait l'image. `overlay.py` pour l'œil ; l'échelle
   optimale peut être tirée vers 0,97 par les arêtes intérieures du verre : regarder la superposition avant de refaire.
6. Gros plans : `crop.py prepare` → upload du recadrage → `upscale_image` (bytedance, 4k, 2 crédits) →
   `sources/keyframes/final/X2-up.png` → `crop.py masques` (masque recadré + mesure).
7. `tools/kling_in.py` : images envoyées à Kling en 2560×1440 JPEG 95 (`work/kling-in/`) + affiches 1920×1080.

## 3. Prises et montage

- Télécharger les prises dans `sources/video/raw/P1-1.mp4`… (`work/takes.json` + `tools/takes.py` : planches image
  par image `work/sheets/`, SSIM début/fin contre les images clés).
- Choisir une prise par plan : **aucune déformation du logo** (planches image par image, à 200 %), extrémités les plus
  proches des images clés, mouvement le plus régulier (`tools/smooth.py`). Exemple de prise à écarter : une montagne peu crédible
  dessinée dans le verre. Choix dans `work/choix.json`.
- `tools/build_film.py` (config : `work/film-config.json`, voir l'en-tête du script) :
  - 24 i/s, 1920×1080 ; **aucun fondu en fin de plan** ; les 5 premières images d'un plan partent de la dernière image
    réelle du précédent (lissage `smoothstep`) → jonctions SSIM 1,000 (`work/raccords.txt`) ;
  - `remap` (101 valeurs) par plan, calculé sur le mouvement image par image lissé sur 13 images, plancher 20 % de la
    médiane ; P1 linéaire ;
  - bureau : `libx264 -preset slow -crf 22`, `keyint=4:min-keyint=2:scenecut=0:bframes=3:ref=5`, sans son, faststart ;
  - mobile : recadrage 760×1080 centré sur le logo (`mobile_cx`) → 720×1024, CRF 24, keyint 4 ;
  - écrit `assets/js/film-data.js` : `window.FILM_MARQUE = {clips, mobile, remap, motion}`.
- Contrôle dédoublement : `tools/align.py` mesure échelle et décalage des fins Kling (valeur de référence : 1,000 / 0 px) → si un
  double apparaît, il vient du montage, pas de Kling.

## 4. Moteur de défilement (`assets/js/scrub.js`, réglé dans `film.js`)

Scroll natif + sticky + une seule boucle requestAnimationFrame (pas de Lenis, pas de GSAP pour le film), vidéo
chargée en blob, lissage corrigé de la fréquence d'écran `k = 1 − 0,8^(dt/16,67)`.
Options passées par `film.js` :
- `idle: { seconds: 14, max: .62 }` : le plan 1 avance seul au chargement (62 % en 14 s) tant qu'on n'a pas défilé ;
- `play: [1,1,1,1,1]` : chaque plan couvre **tout** le défilement de son chapitre (jamais < 1 : sinon « pause ») ;
- `navAt: [0,.5,.5,.5,.5]` : où atterrit un clic dans le menu des chapitres ;
- par chapitre : `clip`, `mobileClip`, `remap` (lus dans `film-data.js`) ;
- `onFrame(i, cur, target, segs)` : `showChapter()` (textes fixes) ; la mise à jour de télémétrie `[data-rot]` reste
  dans le code, sans effet (télémétrie retirée de la page).
Hauteur des bandes : `200 × mouvement / moyenne`, bornée 170-250 vh (`film.js`, à partir de `motion`) ; les `height`
écrits dans le HTML sont écrasés. Exemple : `motion = [13.8, 192.0, 141.7, 271.6, 205.2]` → héros 180 vh (HTML), puis
190 / 170 / 250 / 203 vh. La dernière image remonte de 0,2 × l'écran pendant que la page la recouvre.
Sans `film-data.js` rempli, chaque chapitre montre son image clé : le site se monte avant le film.

### Entrée et textes
- Entrée du cadre : `gsap.fromTo(stage, {clipPath:'inset(7% 7% 7% 7% round 6px)'}, {clipPath:'inset(0% 0% 0% 0% round
  0px)', duration:1.6, delay:.25, ease:'expo.inOut'})` + `--z` de 1,16 à 1 (2,2 s, expo.out) sur l'image. Le texte du
  héros attend l'ouverture. L'en-tête et la barre de progression apparaissent ensuite par **un simple fondu d'opacité**
  (`autoAlpha` 0 → 1, 0,8 s, délai 1,3 s : dès que le cadre est ouvert à 97 % ; à 1,7 s il arrive « un peu trop tard ») : **jamais de mouvement vertical** sur l'en-tête.
- Textes fixes : `showChapter(k)` (sortie 0,38 s floutée vers le haut, entrée après 0,3 s : lignes qui montent,
  le reste du flou au net).
- Voile `.film__veil` (radial bas-gauche + haut + bas) et grain animé ; avec une ambiance non basalte, le voile est
  calculé par `mood.js` (voir `ambiances.md`).

## 5. Mobile
- Même film, recadré 760×1080 autour du logo, affiché en **bande centrée de 142,1vw de haut** (`translateY(-47%)`),
  fondue en haut et en bas par un masque `linear-gradient(transparent 0, #000 14%, #000 86%, transparent 100%)`.
- En-tête : bloc-marque 120 px, colonnes `minmax(0,1fr) auto`, menu plein écran ; chapitres masqués.

## 6. Pièges (ne pas les refaire)
- Textes du film en `position: sticky` dans des bandes de 90vh → ils remontent en haut de l'écran : passer les
  `.band__pin` en `position: fixed`, visibilité gérée par `showChapter`.
- La section suivante recouvre le film trop tôt → `.film__hold { height: 200vh }` + `.film { margin-bottom: -100vh }`.
- Débordement horizontal sur mobile → `.sec { overflow-x: clip }`.
- Bloc-marque mobile à 406 px de large → largeur fixe 120 px.
- Voile au-dessus de la vidéo : ordre des calques (`z-index`) voile 4, grain 5, bandes 6, vidéo 1 dans son calque.
- En-tête animé en y par GSAP : il se bat avec la transition CSS de `.hdr` (saut au chargement) et ne se cache
  plus (style en ligne) → opacité seule, avec `clearProps`.
- Captures : toujours défiler progressivement (les animations « une fois » doivent se déclencher) ; enregistrer en
  temps virtuel (`record.mjs`) — un enregistrement lancé avant une modification est à refaire.

## 7. Logo avec trous (O, A, P, R…)
`logo_vectorise.py` écrit alors `{"outer": […], "holes": [[…]]}` pour ces formes. `work/logo3d.html` (version du
skill) les gère. Dans le site, `assets/js/glass.js` ne gère que des contours simples : remplacer sa ligne `toShape` et
la boucle d'arêtes par la même logique que `scripts/logo3d.html` (`outerOf`, `holesOf`, `shape.holes.push(new
THREE.Path…)`, arêtes sur le contour et sur chaque trou), et changer le chemin des contours dans le `fetch`.
Deux pièces qui se touchent par un seul coin (par exemple dans une lettre stylisée) sont fusionnées par potrace : l'extrusion reste correcte
(vérifié), mais regarder le rendu 3D au point de contact.
