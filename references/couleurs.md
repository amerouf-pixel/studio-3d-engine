# Couleurs : noir et blanc de base, un accent accordé au mood

Principe : **le site est noir et blanc ; la couleur, s'il y en a une, est un signal.** Elle marque ce qui agit ou ce qui
compte (chapitre actif, progression, unité d'un chiffre, un bouton) et reprend une couleur qui existe vraiment dans
l'image : le ciel du décor pour une marque, une lumière ou une matière du produit pour un produit. Exemples qui
marchent : un bleu de lien réservé à l'achat, le rouge du feu arrière d'un véhicule, le jaune « optique » d'une fiche
caméra, posé une seule fois.

Ce fichier décrit le **style par défaut** (`SKILL.md`, niveau 2). Une inspiration peut l'ajuster : gris plus chauds ou
plus froids autour du noir et blanc, un accent tiré de l'inspiration s'il s'accorde au film (`direction-artistique.md`
§ 3). Les contrastes, eux, sont une règle de qualité : ils ne bougent jamais (§ 6).

## 1. Bases noir et blanc (style par défaut)

### Parcours marque (gabarit `template/marque/`, variables de `site.css`)
| Rôle | Variable | Valeur |
|---|---|---|
| Fond (basalte) | `--bg` / `--bg-2` | `#0a0b0c` / `#101113` |
| Surfaces | `--surf` / `--surf-2` | `#16181a` / `#202226` |
| Filets | `--line` / `--line-2` | `rgba(236,239,242,.10)` / `.22` |
| Texte principal, secondaire, discret | `--tx` / `--tx-2` / `--tx-3` | `#eef0f2` / `#9aa0a6` / `#61666c` |
| Ce qui agit (boutons, chapitre actif, progression) | `--act` | `#ffffff` |

### Parcours produit (gabarit `template/produit/`)
| Rôle | Variable | Valeur |
|---|---|---|
| Scène et fonds | `--obsidian` | `#000000` |
| Barres et contrôles | `--graphite` | `#0e0e0e` |
| Bandes et panneaux | `--carbon` | `#1d1d1f` (dégradé autorisé : `#1d1d1f` → `#000` sur 288 px, et c'est le seul) |
| Filets | `--steel` | `#333336` |
| Texte secondaire | `--ash` / `--slate` | `#86868b` / `#6e6e73` |
| Texte principal | `--porcelain` | `#f5f5f7` (jamais `#fff` pour les titres) |

Les deux bases sont **neutres ou froides**. Des gris légèrement chauds sont possibles si l'inspiration les porte ;
beige, crème ou sable (en fond ou en section claire) : **jamais sans demande explicite**, et après avoir prévenu une
fois du risque (« fond beige = 100 % IA slop »). Une image générée qui tire vers le beige sans qu'on l'ait demandé est
neutralisée à l'étalonnage avant d'être posée.

## 2. Où l'accent a le droit d'apparaître (et nulle part ailleurs)

- le numéro du chapitre actif et le trait du menu des chapitres ;
- la barre de progression du film (1 à 2 px) ;
- les unités des chiffres clés (`<sup>`), un petit libellé « Nouveau » ;
- **au plus un** bouton principal par écran (sinon le bouton est blanc), et l'anneau de focus clavier ;
- dans le film lui-même : **uniquement** la lumière ou la matière réelle qu'il reprend (feu arrière, LED d'état, ciel
  teinté du décor).

Jamais sans demande explicite (`SKILL.md`, niveau 3) : fond de section en couleur, dégradé de couleur, halo ou lueur
(`box-shadow` coloré), néon ou liseré saturé sur l'objet, texte courant en couleur, deux accents sur la même page,
icônes en couleur.
**Repère du style par défaut : surface d'accent visible à l'écran de moins de 3 %.** S'il y en a plus, quelque chose a
été trop coloré.

Texte sur un bouton plein couleur : la plupart des accents vifs sont trop clairs pour du texte blanc (contraste < 3:1).
Règle : texte **noir** `#000` sur un accent clair (tous ceux du tableau sauf le bleu profond), texte blanc seulement sur
`#0071e3`. Petits textes en accent sur fond noir : vérifier ≥ 4,5:1 (valeurs mesurées ci-dessous).

## 3. Parcours marque : un accent = une ambiance de décor

Pour une marque, l'accent choisi colore d'abord l'**atmosphère du décor** (ciel et brume, jamais le logo) : l'ambiance
de même famille de `ambiances.md`. Le verre du logo reste neutre et plus noir (`verre_noir.py`).

Par défaut (éprouvé) : la page reste **entièrement neutre**, seule l'image du film porte la
couleur, et l'encre du texte est calculée par `mood.js` (un blanc légèrement teinté). Reprendre aussi l'accent dans la
page (numéro et trait du chapitre actif, barre de progression, unités des chiffres) est une **option nouvelle** : la
montrer sur une capture à la validation 1, à côté de la version neutre, et laisser choisir.

| Option à proposer | Accent | Contraste sur `#0a0b0c` | Ambiance du décor | Va bien à |
|---|---|---|---|---|
| **Noir et blanc (recommandé)** | — (blanc `#fff` pour ce qui agit) | 19,6 | Gris basalte (base) | tout ; le plus intemporel |
| Bleu ardoise | `#8fb3d9` | 9,0 | Ardoise bleue | tech, conseil, finance, cybersécurité, ingénierie |
| Vert sauge | `#9fc2a6` | 10,1 | Sauge | énergie, architecture, bien-être premium, agro |
| Rouge crépuscule | `#ff5a4e` | 6,4 | Crépuscule rouge | production, sport, automobile, agences créatives |
| Or dernière lumière | `#e8b649` | 10,5 | Dernière lumière | luxe, hôtellerie, joaillerie, immobilier haut de gamme |

Choisir les 3 accents les plus cohérents avec l'activité ; si rien ne s'impose, proposer bleu ardoise, rouge
crépuscule et or. Le film entier dans une ambiance couleur se fabrique comme indiqué dans `ambiances.md` (§ film
entier) et se montre, pour validation, sur la planche de la validation 2.

## 4. Parcours produit : un accent = une lumière ou une matière du produit

L'accent doit **exister dans le produit** : on le voit s'allumer ou briller dans le film, et le site le reprend. Pour un
produit inventé, on dessine ce détail dans la maquette (une LED d'état, un anneau, un feu) dès la validation 1.

| Accent | Valeur | Contraste sur `#000` | Écho dans le film | Va bien à |
|---|---|---|---|---|
| **Noir et blanc (recommandé)** | — | 19,3 (`#f5f5f7`) | aucun : le produit porte seul la couleur | tout |
| Rouge signal | `#ff3b3b` | 5,9 | feu arrière, bandeau lumineux | véhicule, moto, sport, énergie |
| Bleu signal | `#2997ff` | 7,0 | LED d'état, voyant de liaison | caméra, audio, logiciel |
| Bleu profond (bouton) | `#0071e3` | 4,5 | — | un seul bouton « Acheter » à texte blanc |
| Jaune optique | `#ffd500` | 14,8 | marquage d'objectif, repère de bague | photo, vidéo, optique, outillage |
| Ambre | `#ff9f0a` | 10,2 | clignotant, rétroéclairage | horlogerie sport, outdoor, industriel |
| Vert signal | `#3ddc84` | 11,8 | témoin de charge | batterie, mobilité, santé |
| Cyan | `#4fd1e8` | 11,6 | rétroéclairage froid | eau, froid, médical |

Jamais sans demande explicite : violet et rose (« palette d'IA »), dégradés arc-en-ciel, deux accents qui se
répondent. Avec une inspiration, son accent est repris s'il peut exister dans le film (une lumière ou une matière du
produit) ; sinon on garde l'accent choisi au questionnaire.
Le jaune optique s'emploie **une seule fois** (une valeur technique), jamais en bouton.

## 5. Thèmes clairs (choisis quand l'inspiration est claire ; nouveaux : à montrer à la validation 1)

**Produit, site clair** (`data-theme="clair"` dans les gabarits produit) : studio blanc ou gris clair pour le film
(cyclorama sans ligne de sol, ombre de contact douce), page claire.
| Rôle | Valeur |
|---|---|
| Fond principal | `#f5f5f7` (ou `#ffffff` pour une section qui doit trancher) |
| Texte principal / secondaire | `#1d1d1f` / `#6e6e73` |
| Filets | `rgba(0,0,0,.10)` |
| Bouton | fond `#1d1d1f`, texte blanc ; ou l'accent, texte noir si l'accent est clair |
| Studio du film | gris clair neutre (`#e8e8ed` à `#f5f5f7`), jamais crème ni sable sans demande : mesurer la couleur moyenne du fond |

**Marque, page claire après le film** (`data-page="claire"` dans le gabarit marque) : le film reste sombre et
identique ; les sections suivantes prennent les mêmes valeurs que ci-dessus, et le dégradé qui recouvre la fin du film
va du transparent vers `#f5f5f7`.

Sur fond clair, les accents vifs se lisent moins bien en petit texte : jaune, vert et cyan uniquement en aplat (barre
de progression, pastille), jamais en texte ; le rouge et le bleu restent possibles pour un chiffre en grand.

## 6. Contrôle (les contrastes sont une règle de qualité)

- Mesurer : surface d'accent < 3 % sur chaque capture, contraste de chaque petit texte ≥ 4,5:1, grand texte ≥ 3:1
  (`tools/contraste.py` pour le film du parcours marque).
- Sur le film : la couleur d'ambiance reste dans les ombres du décor ; reflets et arêtes de l'objet en blanc neutre.
  Un liseré coloré sur l'objet se corrige à l'étalonnage (`grade.py`, désaturation selon la luminance), pas en
  régénérant.
