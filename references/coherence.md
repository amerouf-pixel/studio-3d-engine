# Cohérence des images et des vidéos : les règles strictes

Une vidéo IA « morphe » dès qu'un détail change de forme ou de taille d'une image clé à l'autre : une ouverture plus
grosse, une pièce fine en plus, une arête qui s'arrondit. Le résultat fait « vidéo IA d'il y a deux ans », et chaque erreur
coûte un plan (18,75 à 45 crédits selon la durée et le nombre de prises). Ces règles existent pour que **rien ne soit laissé au hasard du générateur**.

## 1. Une seule source de vérité pour la forme

| Cas | Source de vérité | Comment l'image clé en dérive |
|---|---|---|
| Logo (marque) | le **SVG** du symbole, recouvrement ≥ 0,99 avec le fichier fourni | extrusion three.js rendue soi-même sous l'angle exact, posée sur le décor, puis « re-render, EXACT geometry » par GPT Image |
| Produit inventé | une **maquette 3D paramétrique en millimètres** (three.js), validée à la validation 1 | rendu de la maquette sous l'angle exact (guide) + masques exacts, puis GPT Image « use the first reference as exact geometry and camera » |
| Produit réel | l'**image maîtresse** validée (fidèle aux photos de référence et à la fiche produit) | chaque autre vue = **édition** de la maîtresse (« the same … now seen from … »), la maîtresse toujours en référence |

Jamais une forme générée « de mémoire » à partir d'un texte. Jamais une vue générée sans la source en référence.

## 2. L'ordre de fabrication

1. **Image maîtresse d'abord, seule** (2 essais), contrôlée à 200 %, validée. C'est elle qui fixe la matière, la
   lumière, le décor.
2. Les autres vues **avec la maîtresse en référence de matière** (et, pour un gros plan, un recadrage de la maîtresse
   sur la zone).
3. Le départ « dans le noir » de la révélation **au cadrage exact** de l'image d'arrivée (jamais rapproché : un départ
   zoomé de × 1,10 donne un dézoom refusé), fabriqué en local (assombri à 2 %, seuls les reflets polis gardés :
   `produit_depart_noir.py`, 0 crédit) ou par édition « lights switched off » vérifiée par ECC (décalage 0).
4. Décor cohérent **sans collage** : pour la marque, chaque image clé est la **sortie GPT telle quelle** + un
   **étalonnage unique** pour toutes (`finalise.py`) ; des nuages un peu différents d'une image à l'autre sont
   acceptés. **Aucun collage du logo sur un décor maître, aucune retouche locale, sans l'avoir annoncé à la validation 1
   et fait valider sur un avant/après zoomé** (« je veux pas de collage, j'ai jamais demandé de collage » : le
   recollage laisse un halo gris puis un liseré sombre, très visibles sur les gros plans ×3, que les mesures ne
   voient pas). Pour un produit, le même studio sur chaque vue (vérifier mur, sol, reflet).
5. **Gros plans = recadrage d'une vue large + agrandissement 4K** (`crop.py` + `upscale_image`), zoom ×2,2 à ×3 au
   plus, boîte 16:9 exacte, jamais deux gros plans sur la même zone. Vaut pour le logo **et pour un produit réel**
   (recadrage de l'image maîtresse : fidélité exacte, et Kling fait quand même une vraie avancée de caméra). Un gros
   plan demandé par prompt invente une autre forme.
6. **Vue d'un produit réel générée** (profil, arrière) : GPT tend à allonger la profondeur (+15 % mesuré). Donner en référence la
   photo qui montre cette face, écrire la proportion en toutes lettres (« depth-to-height ratio 1.22 »), mesurer.
7. **Pièce mobile** (inclinaison, ouverture) dont l'axe est perpendiculaire à l'image : fabriquer l'image d'arrivée
   **en local**, par rotation de la pièce dans le plan autour de son axe (forme identique au pixel), plutôt que de la
   générer (grille brouillée, angle faux). Kling rend ensuite le mouvement proprement.

## 3. Mesurer chaque image clé (avant toute vidéo)

| Mesure | Outil | Seuil |
|---|---|---|
| Contour du logo contre le rendu exact | `fidelite.py` | vues larges : ≥ 93 % du contour à ≤ 2 px, échelle à < 1,6 % ; gros plans ×3 : 88-90 % suffisent si la superposition (`overlay.py`) ne montre aucune dérive (le zoom grossit 1 px d'écart en 3 px) |
| Contour d'un produit sombre sur fond noir | `fidelite.py` + témoins | la mesure plafonne à 71-78 % même sur le guide lui-même : comparer **au plafond** (rapport ≥ 0,84) et prouver qu'elle discrimine avec des témoins faux (mauvais masque ≈ 22 %, masque décalé de 6 px ≈ 48 %) ; regarder le contour superposé (`produit_planche_k.py`) |
| Recalage d'un produit réel | ECC (`objet_stabilise.py`, `objet_check_take.sh`) | décalage 0 px pour le départ noir ; < 0,3 px aux raccords |
| Ambiance recolorée | `fidelite.py`, `ciel_roche.py` | logo ≥ 98 % à ≤ 2 px ; ciel ≈ 2 × plus clair que la roche et plus clair que le logo |
| **Comptages** | à l'œil, à 200 % | liste fixée à la validation 1 (ex. un objet à pièces fines : 2 pièces mobiles, 8 pièces fines, 1 grille, 4 LED + 1 bouton, 4 pieds) — un élément en trop ou en moins = image refaite |
| **Rapports** | `mesure.py` | rapports fixés à la validation 1 (ex. pièce mobile / corps 0,56 ; détail / face 0,68) ; écart > 10 % = image refaite |

**Plus de 10 % d'écart sur n'importe quelle mesure : on refait l'image, jamais la vidéo.**
Montrer la **planche des images clés côte à côte à la même échelle** à la validation 2, avec les mesures.

## 4. Les règles du film

- **Kling 4.0 uniquement** (`kling4_0`, 1080p, image de début + image de fin). Durées et nombre de prises : tableau
  « Décisions de production » de `SKILL.md` (2 prises par défaut sur les plans en mouvement, parce qu'il arrive
  qu'une des deux ait un défaut ; 1 seulement en formule essentielle, choisie à la validation 2). Jamais Kling 3.0
  (morphing constaté), Seedance ou `auto`, même moins cher. Jamais depuis un devis (`quote_ref`) : un devis Kling peut être
  résolu en Seedance (96 crédits perdus). Vérifier `model` dans chaque réponse.
- **Les images de raccord sont les mêmes fichiers** d'un plan à l'autre (fin du plan N = début du plan N+1). Ne jamais
  chaîner une prise depuis la dernière image d'une autre prise : Kling redessine la première image (≈ 2 px de décalage)
  et réinvente le hors-champ.
- **Un seul décor, un seul objet, un seul sens de rotation.** Déduire de quel côté on voit l'objet à chaque angle (un
  véhicule tourné vers la droite de l'image montre son flanc droit).
- Choisir un sujet **rigide et lisible** (faces planes, arêtes nettes) : un véhicule tient ; un objet à pièces fines
  (petites ouvertures répétées, arêtes très minces) morphe. Prévenir au plan si l'objet a des pièces fines, transparentes ou du texte.
- Pièces mobiles : des pièces rigides qui pivotent passent ; des **pièces fines repliables** se dressent et
  tournoient. Éviter de les ouvrir à l'image, ou prévoir 2 reprises (prompt d'appoint dans `prompts.md`).
- Chaque prompt se termine par la phrase de rigidité (« rigid … never deforms, bends or changes shape; no parts appear
  or disappear ») et décrit les détails avec des **mots physiques** (barre, arrondi, coin, charnière), jamais « la
  lettre F ».

## 5. Contrôler chaque prise (avant montage)

Télécharger toutes les prises, faire une planche image par image, regarder **à 200 %** :
- la forme ne bouge pas (contour, épaisseur, nombre de pièces) ; rien d'« incrédible » dans un verre ou un reflet ;
- extrémités proches des images clés (ressemblance ≥ 0,96 ; `produit_controle_prise.py`, `takes.py`) ;
- régularité du mouvement : un à-coup isolé suffit à écarter une prise (variation d'écart image à image) ;
- motif fin répété (grille perforée, tissage) : la ressemblance tombe à 0,93-0,95 sans aucun défaut ; juger alors
  aussi par recalage ECC des extrémités (décalage < 1 px, échelle 1,000) ;
- défauts qui écartent une prise : reflet courbe sur une surface vitrée plate, objet noir apparu sur le sol, saut sur une image, arcs
  lumineux au sol, montagne peu crédible dans le verre, pièces fines dressées à la verticale, pièce fine qui prend une
  forme de silhouette, 30 images immobiles puis ouverture brusque.
Noter dans `NOTES.md` la prise retenue de chaque plan et pourquoi.

## 6. Photos de vie et images de section

- **GPT Image 2.6** (la version « Sunburst » du catalogue Higgsfield), high, 2k, **la maîtresse recadrée serrée en
  référence** (+ une autre vue), et les détails à garder
  décrits en mots (bande vitrée à 2 fenêtres rondes, liseré poli, support d'un seul côté, 2 pièces fines par axe…).
- 2 essais par scène, contrôle à 200 % avec la même liste de comptages ; écarter toute image avec un reflet parasite ou
  un détail faux, même petit.
- Des mains au plus, jamais de visage. Les vues « filmées par le produit » ne montrent pas le produit : aucun risque de
  cohérence.
- Grain léger ajouté en post (`produit_photos_vie.py`) pour l'aspect vraie prise de vue ; saturation 0,9, noirs à
  peine relevés.

## 7. Détourages et calques

- Détoureur Higgsfield (ou masque exact de la maquette), puis bords dé-mélangés du fond (F = C / a) et alpha resserré
  d'1 px ; vérifier à 200 % sur fond clair et sur fond gris ; aucune ombre CSS sur un détouré. Le détourage automatique
  du système (voile gris, liserés sombres, pièces rognées) est refusé.
- Calque de fin du film = **la dernière image du film décodée comme le navigateur**, recalée par ECC sur le masque exact
  (`objet_calque_fin.py`, `produit_calque_fin_masque.py`).
- Retrait des pièces tournantes d'un calque : **limité au cercle de chaque axe de rotation** (sinon une bande transparente coupe le corps en
  deux). Regarder chaque calque seul sur un fond gris avant de le poser.
- Image régénérée pendant que la page est ouverte : versionner son URL (`?v=2`) et prévoir un repli, sinon le cache
  garde une image abîmée.

## 8. Couleur et lumière

- Gris neutres ou froids ; mesurer la couleur moyenne du fond : un gris d'IA qui tire vers le chaud se neutralise.
- Studio produit : le sujet est **toujours la chose la plus claire** de l'image, le décor n'est qu'une lueur (« seul
  l'objet se révèle par la lumière, le reste plus sombre ») ; pas de dessin technique au trait posé sur une photo ; aucune source de lumière visible
  dans le cadre (demander « no visible light source in the frame » ; sinon `produit_efface_barres.py`, sans inpainting).
- Couleur d'ambiance dans les ombres du décor uniquement ; reflets et arêtes de l'objet en blanc neutre.
- Aucun texte, logo ni plaque dans les images : la marque n'existe qu'en HTML.

## 9. Avant de dire « c'est bon »

**Un défaut signalé par le client n'est corrigé qu'après l'avoir regardé à taille réelle, sur la zone exacte de sa
capture, et montré en avant/après zoomé.** Jamais « c'est réglé » sur la foi d'une mesure (« le halo n'est pas "gone" du
tout, il est toujours ultra visible pour un humain »).

Planche des images clés à la même échelle · mesures dans `NOTES.md` · comptages vérifiés à 200 % · prises regardées
image par image · raccords mesurés · calques regardés seuls · journal des crédits à jour.
