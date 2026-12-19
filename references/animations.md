# Catalogue des animations et transitions

Statut : **✅ validé** · **🟡 à doser** (proposé, pas encore validé : le signaler au plan comme « nouveau ») ·
**❌ rejeté** (avec la raison, pour ne pas le refaire). Un ❌ de goût (fond beige, ambiance claire, effet « tech »…)
ne se propose jamais mais se fait sur demande explicite, après avoir prévenu (`SKILL.md`, niveau 3) ; un ❌ qui touche
au contrat du film (défilement bloqué, paliers, zoom sur image fixe, double exposition…) ne se fait jamais.

Une inspiration peut changer le **style des animations de section** (type d'apparition, vitesse, courbes), jamais la
mécanique du film ni le défilement jamais bloqué (`direction-artistique.md` § 3).

Règle d'or : **l'immersion vient du film ; une animation d'interface sert le film ou elle disparaît.** Peu de gestes,
chacun parfaitement exécuté (« y'en a trop qui sont un peu beugés et qui font cheap »). Au plan (validation 1), proposer
les ✅ ; un 🟡 se propose comme option, jamais en système.

## 1. Le film au défilement

| Geste | Statut | Comment / pourquoi |
|---|---|---|
| Vidéo pilotée par le défilement, lissée (rattrapage 20 %/image, jamais de seek pendant un seek) | ✅ | `scrub.js` (marque), boucle du `site.js` produit |
| Vitesse calée sur le mouvement réel, **aucune pause** (seule exception : la pause de lecture sur les chiffres clés de la transition de fin du gabarit produit, pilotée par le défilement et jamais bloquante) | ✅ | `build_film.py` (marque), `objet_carte_temps.py` (produit) |
| Paliers (film arrêté pendant la légende), plan « qui se pose » en fin de plan | ❌ | « dès qu'on finit une vidéo il y a comme une pause qui gâche tout le côté smooth » |
| Zoom ou poussée artificielle pendant un palier | ❌ | perçu comme un saut |
| Zoom dans une image fixe pour simuler un gros plan | ❌ | « pas cinématique, pas de rotation, ultra cheap » |
| Orbite réelle autour de l'objet, plans Kling enchaînés sur les mêmes images clés | ✅ | un seul sens de rotation |
| Raccords : coupe franche + fondu de 6 images en plein mouvement (produit) ; 5 premières images du plan suivant parties de la dernière image réelle (marque) | ✅ | `objet_montage_fondu.py`, `build_film.py` |
| Fondu de la fin d'un plan vers l'image clé fixe, fondu long sur une pause | ❌ | « les images sautent, on les voit en double » |
| Révélation : départ dans le noir au pixel près, le détail poli s'allume, puis la lumière monte | ✅ | départ fabriqué en local ; **jouée seule au chargement**, le défilement prend la suite au plan 2 |
| Révélation pilotée par le défilement | ❌ | l'ouverture se joue seule ; tout le reste suit le défilement |
| Textes d'ouverture qui s'effacent à la fin de la révélation | ❌ | ils restent jusqu'au premier défilement |
| Recul de caméra pendant la révélation | ❌ | « effet de dézoom pas smooth » → `objet_stabilise.py` |
| Plateau reculé (sujet ≈ 60 % de la largeur), bords fondus + vignettage | ✅ | « trop zoomé, il faut que ça respire » |
| Pièce mobile filmée (mécanisme qui se déploie) | ✅ | pièces fines repliables délicates (`coherence.md` § 4) |
| Logo en verre qui tourne lentement seul au chargement (62 % du plan 1 en 14 s) | ✅ | marque |
| Cadre qui s'ouvre à l'entrée (`inset(7%)` → plein écran, 1,6 s, `expo.inOut`) + image de 1,16 à 1 | ✅ | marque ; à garder même si on retouche l'en-tête |
| Plan final « signature » (vue du dessus) qui devient la transition | ✅ | « finir sur un plan du dessus pour faire une transition vers la suite » |
| Mobile : film en bande fondue, la vue du dessus grossit pendant la montée (×1,75 à ×2,5) | ✅ | la vue du dessus remplit la hauteur du téléphone |

## 2. Ouverture et textes

| Geste | Statut | Comment / pourquoi |
|---|---|---|
| Une seule légende à la fois, fixe, « 01 / Nom » + titre + phrase, du flou au net (0,9 s) | ✅ | « les textes restent sur place et ne scrollent pas, juste une transition et le texte change » |
| Sortie de légende floutée vers le haut (0,38 s), entrée des lignes dans leur masque | ✅ | marque |
| Nom d'ouverture : trait qui se dessine lettre par lettre puis lettre pleine | ✅ | « en full, pas en contour » ; police aux contours fusionnés |
| Nom d'ouverture en contour seul | ❌ | idem |
| Contour CSS (`-webkit-text-stroke`) sur une police variable | ❌ | « on voit les tracés des différentes formes de la lettre » |
| Mot géant derrière le sujet, lettre par lettre du flou au net depuis le centre, dégradé acier | ✅ | « améliorer l'apparition » du nom |
| Chiffres comptés qui ralentissent en fin de course (2,4 s, `power4.out`) | ✅ | |
| Compteur de chapitre façon odomètre (chiffre qui sort par le haut avec flou) | ✅ | |
| Mot par scène qui entre et sort à 150 % + fondu | ✅ | à 105 %, « les lettres des mots précédents sont perceptibles » |
| Décodage « code » d'un petit libellé | 🟡 | une seule occurrence discrète ; partout = cheap |
| Balayage laser, dédoublement rouge/cyan sur chaque titre, HUD (azimut, code temps, REC) | ❌ | « tu as tout gâché, trop chargé, cheap » |
| Texte de bouton qui se retape au survol, sur-titre animé | ❌ | « il fait beugué » |
| Titre poétique à virgule | ❌ | tic d'IA |

## 3. Transition du film vers la page (produit)

| Geste | Statut | Comment / pourquoi |
|---|---|---|
| Dernière image → calque détouré exact (sous la vidéo, fondu enchaîné), studio qui s'efface | ✅ | durée du fondu selon la mesure du studio |
| Le sujet recule, 4 chiffres comptés autour | ✅ | |
| **Pause dans le défilement** sur les chiffres (0,8 écran où rien ne bouge) | ✅ | « l'animation doit s'arrêter sur les chiffres clés et il faut redéfiler » |
| Transition **jouée** (molette avalée, `lenis.stop()`, attente du calme) | ❌ | rejetée deux fois : « 20 min pour passer », « ça bloque, le scroll marche plus », écran noir |
| Retour automatique au milieu de la pause après un grand coup de molette (`scrollTo` forcé) | ❌ | se bat avec le geste en allers-retours : clignotements |
| Fondu de studio lent imposé (1,3 s minimum) sur un studio déjà noir | ❌ | « rien ne se passe » = lu comme un blocage |
| **Départ** (objet à pièces tournantes) : vraies pièces tournantes qui démarrent, disques flous, souffle qui chasse le mot et les chiffres, le produit se soulève, flotte et monte vers la caméra | ✅ | « la transition est cool mais elle pourrait être plus immersive » → version physique validée |
| Le produit, réduit à une surface floue, se dissout dans la 1re photo (fondu mené à terme seul, 1,1 s) | ✅ | « smooth encore + la transition » ; jamais une image à moitié fondue |
| Double exposition d'un produit net sur la photo suivante | ❌ | deux produits superposés |
| **Départ du véhicule** vu du dessus : accélération vers le haut, flou de vitesse, traînée du feu arrière, sol qui file | ✅ | « une transition qui fait comme si la voiture roulait » ; court (« faire durer beaucoup moins ») |
| Section suivante qui monte par-dessus la fin de la scène | ✅ | marge négative + dégradé transparent → noir |
| « L'image finale remonte » : la scène épinglée se libère et glisse vers le haut | ✅ | fin naturelle d'un `position: sticky` |
| Rideau qui se lève sur une scène déjà en place | 🟡 | voile sur ~555 px de défilement |
| Fond qui passe du noir au clair pendant que le sujet rétrécit | 🟡 | seulement vers un gris neutre, jamais un sable |
| Détourés qui glissent sur un fond clair | ❌ (véhicule) | « pas immersif, cheap » : une voiture qui glisse sans que ses roues tournent = autocollant ; possible pour un objet sans roues |
| Vue de face qui grossit de ×0,3 à ×1, carte qui s'ouvre en plein cadre, photo dévoilée par balayage laser, galerie à survol | ❌ | « trop chargé », écrans noirs, hors du film |

## 4. Sections après le film

| Geste | Statut | Comment / pourquoi |
|---|---|---|
| Sortie du noir : fondu + flou → net, l'image se pose (1,14 → 1) | ✅ | 1re photo après le film |
| Scènes plein écran qui montent par le bas (bord fondu 18 %), la précédente s'assombrit | ✅ | remplace le fondu enchaîné |
| Fondu enchaîné entre deux photos du produit | ❌ | « deux voitures superposées » |
| Scènes racontées dans l'ordre (étapes d'un usage) | ✅ | des mots-clés sans lien « n'ont pas de sens » |
| Habitacle qui recule depuis le pare-brise, puis cartes qui montent | ✅ | véhicule |
| Comparatif typographique : bascule de versions, chiffres qui glissent vers les nouvelles valeurs | ✅ | véhicule ; aucune photo répétée |
| Deux modèles côte à côte sans menu | ✅ | « enlever ce filtre qui n'a aucun sens » |
| Tuiles de chiffres qui montent une fois (36 px), jauge de batterie qui se remplit | ✅ | gabarit produit |
| Carrousel des images « prises par le produit », voisines à 40 %, traits + flèches | ✅ | |
| Finitions : fondu entre photos de la même vue au clic de pastilles | ✅ | |
| Cadre « highlights » plein écran qui se range à 28 px avec extraits du film en boucle | ❌ | section retirée : elle rejouait le film |
| Photo qui s'ouvre depuis une fente lumineuse ; piste horizontale de gros plans studio | ❌ | « transition vraiment moyenne », « répète toujours les mêmes images » |
| Formulaire « phrase à trous » | ❌ | « fait pas du tout formulaire » |
| Marque : cellules de services en diagonale, icônes qui se dessinent puis se redessinent au survol | ✅ | |
| Marque : escalier des étapes de méthode ramené à 0 au défilement | ✅ | |
| Marque : photos de projets noir et blanc au repos, couleur au survol (0,7 s) | ✅ | |
| Marque : carrousel continu de logos blancs | ✅ | |
| Marque : FAQ en accordéon, voisins qui glissent | ✅ | |

## 5. Navigation et interface

| Geste | Statut | Comment / pourquoi |
|---|---|---|
| Menu des chapitres vertical à droite, numéro en accent, trait qui suit l'actif (produit) | ✅ | « à la verticale pour le rendre plus immersif et dynamique » |
| Chapitres du film au centre de l'en-tête, filet sous l'actif (marque) | ✅ | |
| Clic sur un chapitre = défilement lissé jusqu'à l'angle | ✅ | avance rapide gratuite du film |
| Barre de progression 1-2 px | ✅ | |
| En-tête : fondu seul à l'entrée, aucun mouvement vertical ; se cache en descendant après le film | ✅ | il « était décalé vers le haut puis d'un coup se baissait » |
| Bouton : le fond s'éclaircit seulement au survol | ✅ | |
| Pilules, capsules de prix à mensualités, liens bleus à « › », pilule floutée de lecture | ❌ | « beaucoup trop » proche des codes d'un grand constructeur |

## 6. Ambiance et matière

| Geste | Statut | Comment / pourquoi |
|---|---|---|
| Studio sombre, seul l'objet éclairé, sol noir laqué avec reflet discret | ✅ | « seul l'objet se révèle par la lumière » |
| Ambiances du décor au choix (marque) + lisibilité calculée | ✅ | `ambiances.md` |
| Ambiances claires, décors sombres différents de la base | ❌ | « pas de clair » ; « manquaient de fidélité avec le gris » ; autre univers sur demande : `direction-artistique.md` § 4 |
| Fond beige, crème, sable ; néon ou couleur saturée sur l'objet | ❌ | « 100 % IA slop » |
| Une seule couleur d'accent, réservée à ce qui agit et reprise d'une vraie lumière du produit | ✅ | `couleurs.md` |

## 7. La transition créative de fin de film (à proposer chaque fois qu'une bonne idée existe)

Le film finit sur une vue signature ; la transition vers la page doit **prolonger l'action du produit** (ou du logo),
physiquement et logiquement, pilotée par le défilement, sans jamais le bloquer. Fabriquée de préférence sans crédit :
calque détouré de la dernière image + animation dans la page ; un plan Kling de plus seulement si le geste demande une
vraie physique (coût annoncé à la validation 2).

| Produit ou logo | Idée de transition | Statut |
|---|---|---|
| Objet à pièces tournantes | Départ : vraies pièces tournantes qui démarrent, souffle qui chasse le mot et les chiffres, montée vers la caméra, dissolution dans la 1re photo | ✅ |
| Véhicule | Départ vers le haut : flou de vitesse, traînée du feu arrière, reflets du sol qui filent | ✅ |
| Appareil photo, caméra | L'obturateur (lamelles du diaphragme) se ferme au noir et s'ouvre sur la 1re photo de vie, « prise » par le produit | 🟡 |
| Lampe, objet lumineux | Il s'allume et sa lumière envahit l'écran jusqu'au blanc, d'où sort la page (idéal vers une page claire) | 🟡 |
| Montre | Les aiguilles s'emballent puis se calent sur l'heure ; le cadran devient le « 0 » d'un grand chiffre | 🟡 |
| Enceinte, casque | Une onde sonore part de la membrane et pousse le mot géant et les chiffres | 🟡 |
| Téléphone, écran | L'écran s'allume, grandit jusqu'à remplir le cadre et devient la 1re section | 🟡 |
| Chaussure, objet porté | Il avance d'un pas hors du cadre, la scène suivante entre par l'empreinte | 🟡 |
| Flacon, cosmétique | Le bouchon se soulève, une brume fine voile l'écran et dévoile la page | 🟡 |
| Objet posé (meuble, appareil, objet design) | Il recule et s'assombrit pendant que la 1re photo arrive (valeurs dans `parcours-produit.md` étape 6) | ✅ |
| Logo en verre (marque) | Le logo pivote de face, rétrécit et vient se poser à la place du logo de l'en-tête | 🟡 |
| Logo en verre (marque) | La caméra traverse le verre du logo (réfraction) et ressort dans la première section | 🟡 |
| Logo en verre (marque) | Le logo se sépare en ses pièces, qui deviennent les icônes de la section services | 🟡 |
Une seule transition créative par site ; si aucune idée n'est logique pour le produit, la page monte simplement
par-dessus la fin du film (validé). Toujours tester tous les gestes (lent, rapide, retour) avec la carte graphique.

## 8. Idées prêtes, jamais tournées (à proposer en plans du film, pas en effets)

Pour un objet posé : rotation lente sur plateau, éclaté (pièces qui se séparent puis se remontent), coupe qui révèle
l'intérieur, extinction finale avec une seule lumière allumée. Pour un véhicule : suspension qui se lève, volet
qui se rétracte pendant que la caméra monte, portière qui s'ouvre, phares qui balaient le mur. Toujours : images
clés d'arrivée faites en édition de la maîtresse (ou depuis la maquette), 2 prises, contrôle image par image.
