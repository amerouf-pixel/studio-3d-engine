# Ambiances (moods) et lisibilité automatique

## Principe
Le site est un modèle : chaque client peut choisir l'ambiance de son film, plus ou moins sombre, plus ou moins
colorée, plus ou moins joyeuse. **Quelle que soit l'image, le texte doit rester lisible sans gâcher la colorimétrie.**
Raison de la règle : sur une ambiance claire, le texte ne ressort pas, et un voile noir posé dessus « gâche la
colorimétrie ».

- **Ambiance de base = montagne basalte sombre, ciel couvert gris** (`prompts.md` §1). C'est le réglage par défaut,
  et elle garde ses réglages d'origine (voile CSS `.film__veil`, texte blanc) : le moteur ne la
  touche pas.
- Toute autre ambiance passe par le moteur de lisibilité `assets/js/mood.js` : aucun réglage à la main par image.
- Une **ambiance** recolore le décor de la signature éprouvée (même sommet, même verre) : la gamme à proposer reste
  sombre (§ 4). Les ambiances claires ou joyeuses ne se proposent pas ; elles se font seulement sur demande explicite,
  après avoir prévenu du risque (§ 5 bis). Un **autre univers** (autre matière ou autre décor, demandé par
  l'inspiration ou le brief) n'est pas une ambiance : il se décide au plan, « non éprouvé », et se teste sur une seule
  image clé (`direction-artistique.md` § 4).

## Fabriquer une ambiance (sans vidéo)
1. Une image par ambiance, même logo exact : GPT Image 2.6 high 4k, référence = image clé A finale, prompt
   « Keep the floating glass object EXACTLY… Replace the entire environment » (`prompts.md` §5). 3,25 crédits.
2. Mesurer le logo (`fidelite.py` avec le masque de A) : ≥ 98 % du contour à ≤ 2 px, échelle à < 2,5 % (valeurs de
   référence : 98-100 %, échelle 0,976-0,984), et le rapport ciel / roche (`ciel_roche.py` : 1,9 à 2,8, base 2,3 ; ciel autour du
   logo plus clair que le logo).
3. Montrer les ambiances en planche, puis **dans la page, sans vidéo** : l'image remplace le plan 1 du héros.
   Dans le gabarit : `index.html?ambiances&fond=N` (0 = base, 20 Ardoise bleue, 22 Sauge, 25 Crépuscule rouge, 27 Dernière lumière ; liste `AMBIANCES` dans `film.js`) avec un sélecteur de vignettes
   (`assets/img/fonds/fond-N.jpg` en 1920×1080 ; vignettes `assets/img/fonds/mini/fond-N.jpg` en 112×64, recadrées 16:9,
   `fond-0` = première image du film de base `assets/img/film/f1.jpg`). Captures bureau 1440×900 et mobile
   390×844 de chaque ambiance (`moods.mjs`).
4. **Gamme validée : 2 par couleur — bleu, vert, rouge, jaune — fidèles au fond de base** (`prompts.md` §5) : même
   sommet de roche sous le logo, ciel un ton moyen ≈ 2 fois plus clair que la roche (mesure `tools/ciel_roche.py`),
   seule la couleur change. **Gamme de référence : base grise, Ardoise bleue (ciel couvert bleu ardoise),
   Sauge (ciel couvert vert sauge), Crépuscule rouge (lueur cramoisie basse derrière le sommet), Dernière lumière (lueur or basse derrière le sommet)** :
   c'est la gamme à proposer par défaut à un nouveau client. Option « verre noir » (pour que l'ambiance
   ne ressemble pas à un filtre de couleur posé sur l'image grise) : `tools/verre_noir.py masque entree sortie 0.3 0.6`
   assombrit et neutralise le verre du logo seulement (masque à l'échelle mesurée, resserré pour rester dans les
   arêtes), 0 crédit. **Validé et appliqué par défaut** : panneaux × 0,6 pour le bleu et le vert, × 0,72
   pour le rouge et le jaune (à 0,6 ils sont « un tout petit peu trop noirs ») ; `?verre=actuel` montre l'ancien verre. Rejeté : toutes les ambiances claires, et des décors sombres différents de la
   base (fjord, aurore, volcan…) où le ciel est plus sombre que le logo, qui s'y perd. À ne pas proposer non plus :
   des décors différents aux tons variés (glacier à l'heure bleue, désert noir high-key, basalte et brume émeraude,
   crépuscule rouge sombre), des ambiances joyeuses ou claires (aube douce, été alpin, coucher de soleil sur nuages,
   lagon, mer de nuages lavande, aube dorée rasante, rose alpin). Prompts : `prompts.md` §5.
5. **Chemin validé pour tout le film en couleur** (exemple : « Dernière lumière ») : décor gris → recoloration du décor
   (même prompt « Keep the ENTIRE image composition », sans logo) → `tools/ambiance_locale.py` pour dompter le ciel
   (GPT le sort entier orange vif ; validé : `0.2 0.95 3` = saturation 0,2 en haut, 0,95 dans la lueur, teinte +3°) →
   rendus 3D composés directement sur ce décor couleur → GPT « re-render » → `finalise.py … --ambiance` (étalonnage qui
   garde la lueur : chroma 1,0 / 0,85, exposition 0,86, gamma 1,08 ; le réglage gris l'éteignait) → images de méthode
   **générées dans l'ambiance** (référence = image clé A en couleur, jamais des images grises recolorées en local) puis
   `steps_match.py --ambiance` (sinon la couleur est neutralisée) → dans la page, activer `mood.js` sur les 5
   chapitres (réglage du gabarit) : lisibilité automatique, aucun réglage à la main. Coût de référence du site :
   ≈ 272 crédits en formule complète (≈ 182 en formule essentielle).
5 bis. **Ambiance claire et lumineuse** (ciel doré, aube…) : si le client trouve le fond « trop dark », réétalonner ne suffit
   pas, on **régénère** (« non, regénère »). Décor = recoloration GPT brute (sans `ambiance_locale.py`, qui tire le haut du
   ciel vers le gris beige) ; prompt des images clés avec « luminous golden-hour light, the whole sky glows a warm
   golden-yellow, bright and airy… Bright and luminous overall, not dark, not gloomy, not beige, not brown, not an orange
   sunset » ; verre fumé foncé et neutre gardé (il ressort sur le ciel clair) ; `finalise.py … --lumineux` (étalonnage doux).
   Sur ciel clair, la face latérale du verre devient très transparente : un gros plan peut descendre vers 88 % de forme,
   acceptable après contrôle à la superposition si le sujet du plan est exact (`coherence.md`).
6. Autre chemin, plus long, si une ambiance est retenue **pour tout le film** après coup : refaire le décor maître dans cette couleur avec le décor gris en
   référence (même prompt « Keep the ENTIRE image composition », sans logo), refaire les vues B, C, G, D, E dans ce décor
   (5 × 3,25 + 3 agrandissements × 2 ≈ 22 crédits), `verre_noir.py` sur chaque image clé avec son propre masque
   (`work/render/kfX_mask.png`), puis les 5 plans Kling (210 crédits en formule complète, 120 en formule essentielle),
   **après un accord explicite qui nomme le montant**. Non éprouvé de bout en bout : le dire au client et
   vérifier les raccords de couleur sur la planche de la validation 2. Le reste de la page garde le fond basalte.

## Le moteur de lisibilité (`assets/js/mood.js`) — contrat
Le fichier est la référence ; ce qui suit résume son fonctionnement.

1. **Reconstituer ce que l'écran affiche vraiment**, à ½ de la résolution (à ¼, les petits reflets sont lissés et
   le pire cas sous-estimé) : l'image en `object-fit: cover` dans son calque ; sur mobile, la bande centrée fondue en
   haut et en bas (masque 14 % / 86 %) sur la couleur moyenne des bords haut et bas de l'image (et non sur du noir).
2. **Lire les pixels sous chaque élément de texte, ligne par ligne** (`getClientRects`), pour le chapitre affiché et,
   séparément, pour l'en-tête. Les boutons pleins sont exclus (leur fond est opaque) ; les boutons fantômes comptent.
3. **Cibles par élément** (calculées sur l'encre secondaire, encre à 84 %, la plus pâle utilisée pour du texte) :
   petit texte (< 24 px) 4,5:1 sur ses 8 % de pixels les plus défavorables et 7:1 en moyenne ; grand texte 3,5:1 et
   4,5:1 (le minimum WCAG grand texte est 3:1). Le calcul vise 4,8 et 3,7 pour garder une marge.
4. **Deux encres possibles** : claire (teinte générale de l'image, très claire, peu saturée) ou foncée (même teinte,
   très profonde). Le texte et l'en-tête partagent la même famille de teinte.
5. **Le voile n'est jamais noir ni blanc** : c'est la couleur locale de l'image sous le texte, très profonde (pour
   l'encre claire) ou très pâle (pour l'encre foncée), posée **en halo flou** : chaque ligne de texte est agrandie de
   P = 7,5 % de la largeur d'écran (44 à 120 px), le masque garde le maximum là où les halos se chevauchent, puis
   flou de 0,66 × P. Le reste de l'image garde ses couleurs.
6. **Boucle fermée** : chaque élément part de son voile minimal ; on dessine le halo comme à l'écran, on relit le
   voile réellement obtenu sous l'élément (coins et centre) et on ne renforce que là où il manque (jusqu'à 8 tours).
   Sans cette boucle, le flou dilue le voile d'un petit libellé exigeant entouré de voisins qui en demandent moins
   (exemple mesuré : 3,4:1 au lieu de 4,5:1). Un voile commun à tout un bloc, lui, assombrit toute l'image pour un
   seul petit texte mal placé (exemple : voile de 0,86 sur un désert blanc).
7. **Choix de l'encre = celle qui altère le moins l'image** : coût = part de l'écran voilée (moyenne d'opacité du halo
   réellement dessiné). À coût quasi égal : l'encre claire, celle du site. L'en-tête garde l'encre du texte (un seul
   ton par écran) tant que son coût dépasse de moins de 0,01 celui de l'autre encre ; une encre qui n'atteint pas la
   cible même voilée à 0,92 est écartée.
8. Application au chapitre affiché, à l'entrée de son texte (l'en-tête suit le chapitre actif) : variables CSS
   `--m-ink`, `--m-ink-2`, `--m-line`, `--m-on`, `--m-tint` (texte) et `--h-…` (en-tête), classes `mood`, `ink-dark`,
   `head-dark` sur le `body`, canvas `.film__halo` dans la scène (le voile de base `.film__veil` s'efface) ; sur mobile
   le fond de la scène prend la couleur des bords de l'image. Recalcul au redimensionnement. `?debug` affiche dans la
   console l'encre, le voile maximal et le coût par zone.
   API : `window.FMood = { analyse({img, layer, textEls, headEls}), paint(canvas, theme), vars(zone, prefix), ratio, lumOf }`.
9. Calcul une fois les polices et l'image prêtes ; le texte d'un chapitre en ambiance attend son thème avant d'entrer.

## Contrôle avant livraison (mesuré, pas à l'œil)
- `node tools/moods.mjs dossier 1440 900` puis `390 844` : capture du héros dans chaque ambiance, capture du même
  écran sans texte (voile compris), rectangles et couleurs calculées de chaque texte.
- `python tools/contraste.py dossier` : contraste réel élément par élément contre les cibles ; aucune ligne
  « sous la cible » n'est acceptée pour une ambiance (le film de base, réglé à la main, est seulement signalé).
- Planche de la gamme (base + 4) : `python tools/planche_moods.py dossier sortie.jpg 3 640` (bureau) ou `6 300` (mobile).
- Regarder à 200 % que le halo ne dessine aucun rectangle visible et que les couleurs de l'image sont intactes hors
  du texte.
- Film de base : le sur-titre du héros passe en blanc plein sur une étiquette foncée (rgba(8,9,10,.42)) et les
  chapitres inactifs de l'en-tête en gris secondaire (#9aa0a6). Son voile d'origine est conservé (ambiance de
  référence) : le grand titre descend à 3,06:1 (bureau) et 2,92:1 (mobile) sur ses 8 % de pixels les plus défavorables
  (reflets du verre), moyenne 8:1. Appliquer le halo automatique au film de base est une décision à soumettre au client.
