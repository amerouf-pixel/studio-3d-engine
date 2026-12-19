# Parcours marque : la page, section par section

Page par défaut : `template/marque/index.html` (+ `assets/css/studio.css`, `assets/js/studio.js`). Ordre validé :
**film (héros + 4 services) → marques → 8 services → méthode → projets → FAQ → brief de contact → pied de page
minimal.** Une variante plus « agence » existe (`variante-agence.html` : logos clients typographiques, intégrations,
offres avec bascule, contact e-mail, pied de page avec le logo en verre 3D temps réel) : ne la prendre que si le client
vend des forfaits et le demande.

Sections à ne pas mettre (sans rôle sur cette page) : « Le constat » (chiffres flottants), « Réalisations » (cartes
empilées), « Journal », « Impact » (comparatif), « Témoignages », « Expertises », « Outils / intégrations » (sur la
page par défaut).

Pour chaque section : son rôle, ce qu'il faut réécrire, et les accroches HTML/JS dont dépendent les animations (ne pas
les renommer). Les pages du gabarit ne contiennent que des textes provisoires neutres : on les remplace tous, puis on
vérifie qu'il n'en reste aucun.

## Valeurs de référence (déjà dans le gabarit, à ne pas casser)

| Élément | Réglage |
|---|---|
| Police | Archivo variable locale ; corps 17 px / 1,55 (16 px en mobile), `letter-spacing −.005em` |
| Libellés `.lab` | largeur 125 %, 500, 11,5 px, +0,16 em, capitales, `--tx-2` |
| Titres | `.d1` largeur 104 %, graisse 340, `clamp(44px, 6.1vw, 92px)`, interligne 0,96, −0,045 em ; `.d2` `clamp(36px, 4.4vw, 64px)` ; `.d3` `clamp(24px, 2.4vw, 34px)` ; `.d4` 21 px / 420 |
| Chiffre clé des chapitres | graisse 300, 44 px (34 px mobile), −0,05 em, unité en `<sup>` à 0,42 em |
| Marges, largeur, courbe | `--pad: clamp(20px, 3.9vw, 56px)`, `--max: 1328px`, `--ease: cubic-bezier(.22,.8,.24,1)` |
| En-tête | 72 px (60 px sous 860 px), grille `1fr auto 1fr`, fond `rgba(8,9,10,.9)` à l'approche de la fin du film |
| Bouton `.btn` | 46 px (40 px dans l'en-tête), fond blanc, rayon 4 px, survol `#dfe2e5` ; flèche SVG en masque 15 × 11 px |
| Titres `[data-lines]` | lignes `yPercent 108 → 0`, 1,15 s, décalage 0,09 s, `expo.out`, une seule fois |
| Paragraphes `[data-fade]` | `opacity 0, y 14, blur 6px → net`, 1,1 s, délai 0,3 s |
| Textes du film | sortie 0,38 s floutée vers le haut ; entrée 0,3 s après, lignes en 1,1 s (`expo.out`) |
Page entièrement neutre : aucune couleur de marque, le blanc pur est réservé à ce qui agit.

## Accroches communes (`assets/js/site.js`)

| Accroche | Effet |
|---|---|
| `h2[data-lines] .ln > span` | chaque ligne du titre monte dans son masque (une `.ln` par ligne voulue) |
| `[data-fade]` | apparition du flou au net, +14 px |
| `.num` | chiffres tabulaires, police principale |
| `[data-count="18"]` | compteur sur 2,4 s qui ralentit en fin de course ; unité en `<sup>` |
| `.tag.lab > span[data-decode]` | (variante agence) étiquette : fond qui s'étire puis texte décodé |

## 0. En-tête et menu
- `header.hdr#hdr` : bloc-marque à gauche (`assets/img/marque-bloc.svg`, passé en blanc par `filter: invert(.94)`), au
  centre `ul.chap[data-scrub-nav]` = **les 5 chapitres du film** (nom de la marque puis les 4 services) en capitales
  espacées, filet blanc sous l'actif, masqué après le film ; à droite un lien et le bouton (« Réserver un appel » ou
  équivalent) ; bouton « Menu » en mobile.
- `.prog` : barre de progression de 1 px liée au film (blanche, ou couleur d'accent).
- Comportement : entrée par **simple fondu d'opacité** dès que le cadre est ouvert (départ 1,3 s, visible à 2,1 s),
  **jamais de mouvement vertical** ; après le film, se cache au premier cran vers le bas, revient au premier cran vers
  le haut, fond à 90 %.
- `nav.mnav#mnav` : menu plein écran en mobile.
- À réécrire : les 5 libellés de chapitres, le bloc-marque, le texte du bouton.

## 1. Film — `section.film#film`
Structure (`assets/js/film.js`, `assets/js/scrub.js`, détail dans `film-marque.md`) :
```
.film__stage (sticky, aria-hidden)
  .film__layer[data-scrub-layer] > img[src=f1.jpg][data-end=A.jpg]   ×5 (une par chapitre ; la vidéo s'y ajoute)
  .film__veil (voile radial derrière les légendes)   .film__grain (grain animé)
.film__bands
  .band[data-scrub-band] > .band__pin > [data-copy]   ×5 (hauteur recalculée selon le mouvement du plan)
  .film__hold (garde le dernier plan pendant que la page le recouvre)
```
- **Chapitre 0, le héros** : sur-titre « activité · ville » (filet + libellé), titre `h1` sur 2 lignes, une phrase, deux
  actions. Rien d'autre : le logo occupe le reste de l'écran.
- **Chapitres 1 à 4** : une **icône dans un cadre** à la place du sur-titre, titre sur 2 lignes (≤ 26 caractères par
  ligne), une phrase, un **chiffre clé centré verticalement sur sa phrase** (nombre + unité en `<sup>` + phrase qui le
  justifie). Pas de télémétrie « Rotation / Plan ».
- Textes **fixes** (`.band__pin { position: fixed }`), un seul visible à la fois, changement dans `showChapter()`.
- À réécrire : les 5 textes, les chiffres (réels ou « à confirmer »), les `alt`.

## 2. Marques — carrousel
- Titre centré, logos **blancs** en défilement continu (rangée doublée, `translateX(-50 %)` en boucle, bords fondus,
  alignés sur la ligne de base, arrêt si mouvement réduit). Aucun chiffre.
- Vrais clients du client de préférence. Sinon, pour la maquette seulement, des **marques fictives** composées en
  vectoriel par `scripts/marques_svg.py` avec les polices du système (jamais de vraies marques, jamais de logos
  téléchargés) : **à remplacer par les vrais clients avant toute mise en ligne**.

## 3. Services — `section.sec.svcs#services`
- En-tête : sur-titre, titre sur 2 lignes, phrase à droite.
- `ul.svc-grid` de 8 `li.svc-i[data-svci]` : icône SVG 32 px (`viewBox 0 0 32 32`, `stroke-width 1.4`,
  `stroke-linecap square`, `stroke-linejoin miter`, `fill none`), numéro, titre, une phrase. Les cellules apparaissent
  en diagonale, les icônes se dessinent puis se redessinent au survol, filet blanc en haut de la cellule au survol.
  Grille 4 → 2 → 1 colonnes.
- À réécrire : 8 services, dont les 4 premiers = les 4 chapitres du film, et **8 icônes dessinées pour eux** (même
  grammaire, aucune icône de bibliothèque), vérifiées en grand et à 32 px avant d'être posées.

## 4. Méthode — `section.sec.method`
- En-tête centré, 3 étapes avec image, numéro, titre, phrase, durée ; escalier 50 / 100 / 150 px ramené à 0 au
  défilement.
- Images : 3 **sculptures abstraites** dans le même verre fumé et au-dessus du même sommet que le film, une par étape
  (`prompts.md` § Méthode, 3 × 2 crédits, puis `tools/steps_match.py` : exposition calée sur l'image clé A, dominante
  neutralisée). « Purely abstract and geometric, it must not look like any recognizable object » : les objets du métier
  en verre (caméra, bobine) sont « trop figuratifs ».
- **Film tourné dans une ambiance couleur** : les 3 images de méthode prennent la couleur du film. Elles sont **générées**
  dans la même ambiance (référence = l'image clé A en couleur, début de prompt de `prompts.md` § 4 adapté à la lumière de
  l'ambiance), puis `tools/steps_match.py --ambiance`. Jamais de recoloration locale d'images grises : sur des images
  presque neutres, le transfert de couleur amplifie les blocs de compression et le bruit et donne un effet de filtre
  (refusé : « ça c'est laid, merci de recolorer en générant »).

## 5. Projets — grille bento (à la place des offres)
- 6 **photos de campagne de luxe en lumière naturelle** (`prompts.md` § Projets, 6 × 2 crédits), 1 600 px de côté
  long, **noir et blanc au repos, couleur au survol** (`filter: grayscale`, 0,7 s, léger zoom). Légende = client ·
  catégorie + titre ; rien en haut à droite des cartes. Contrôle : `scripts/bento_survol.mjs`.
- Ce qu'il faut éviter, et pourquoi, est dans `prompts.md`.

## 6. FAQ — `section.sec.faqs`
- Colonne gauche : sur-titre, titre, phrase avec l'e-mail ; colonne droite : 6 questions (la première ouverte),
  accordéon dont les voisins glissent, « + » qui pivote en « − ».
- À réécrire : 6 vraies objections du métier.

## 7. Brief de contact — `section.cta.cta--brief#contact`
- Fond = le décor maître sans logo, étalonné (`assets/img/montagne.jpg`, 2 400 px) en parallaxe.
- Panneau de verre dépoli : type de projet et budget en **choix uniques** (boutons), nom, marque, e-mail, échéance,
  projet en deux lignes, états du bouton (envoi en cours, succès, erreur). Contrôle : `scripts/test_brief.mjs` (envoi
  vide refusé, champs signalés, un seul choix par groupe, e-mail prérempli ou résultat de l'envoi, zéro erreur).
- **Aucune fausse confirmation** : sans `data-envoi`, la messagerie de l'internaute s'ouvre avec un e-mail prérempli
  vers `data-email` (objet + tous les champs) et le message « Votre messagerie s'ouvre avec votre demande… » ; avec
  `data-envoi="<adresse>"` (service de formulaires ou fonction serveur ; `data-format="json"` si besoin), envoi réel,
  accusé seulement après une réponse positive, sinon message d'erreur et bouton réactivé. Renseigner `data-email` avec
  l'adresse du client dès l'étape 6.

## 8. Pied de page minimal — `footer.ft.ft--min`
- Bloc-marque, liens, coordonnées, mentions. Pas de logo 3D qui tourne sur la page par défaut.

## Logo à trous (O, A, P, R…) et pied de page 3D (variante agence)
Le pied de page de la variante agence affiche le symbole en vraie 3D temps réel (`assets/js/glass.js`, lit
`assets/img/marque-symbole_contours.json`). Pour un logo à trous, remplacer `toShape` et la boucle d'arêtes par la
logique de `scripts/logo3d.html` (voir `film-marque.md` § Logo à trous).

## Code mort
`site.css` et `site.js` contiennent encore les styles et scripts des sections retirées : inoffensifs, à nettoyer en
option en fin de projet.
