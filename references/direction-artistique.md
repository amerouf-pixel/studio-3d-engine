# Direction artistique : rigide par défaut, flexible avec une inspiration

Les gabarits ne sont **pas** des sites à remplir : ce sont un moteur (film au défilement, transitions, sections qui
marchent) et des règles prouvées. Le design, lui, se conçoit pour chaque projet. Deux sites faits avec ce skill doivent
pouvoir être posés côte à côte sans qu'on se dise « c'est le même modèle ». Le principe : **un style par défaut strict
quand on n'a rien d'autre, une inspiration qui peut l'ajuster, et un contrat du film qui ne bouge jamais**, pour que le
site reste propre et fonctionnel avec la vidéo.

## 1. Les trois niveaux de règles

Résumé dans `SKILL.md` (« Les règles, en trois niveaux ») ; le détail de chaque niveau :

| Niveau | Ce qu'il contient | Qui peut le changer |
|---|---|---|
| **Qualité** (toujours) | le contrat du film (§ 3), les mesures des images (`coherence.md`), les validations et les accords chiffrés, la lisibilité mesurée, le mobile, le mouvement réduit, les polices et bibliothèques locales, aucune requête externe, aucun collage sans le dire, rien en ligne sans demande | personne |
| **Style par défaut** | noir et blanc + un accent réservé à ce qui agit ; une seule famille de police grotesque ; thème sombre ; produit : studio noir (ou blanc), seul l'objet éclairé ; marque : verre fumé au-dessus d'un sommet sombre (signature éprouvée, § 4) ; densité aérée ; un seul rayon de cadre, aucune ombre ; un geste signature | une inspiration (§ 3) ou le brief, dans les limites du § 3 |
| **Jamais sans demande explicite** | fond beige ou crème, personnes ou visages, police à chasse fixe, néon sur l'objet, plusieurs accents, dégradés colorés de fond, objets figuratifs en verre, effets « tech » en série, ambiances claires du décor… (liste et raisons : `SKILL.md`) | seulement la personne, en le demandant explicitement : le skill prévient une fois du risque, puis le fait. Une inspiration qui en contient ne suffit pas : poser une question de confirmation |

## 2. Les axes de variation (choisir sur chaque axe, justifier chaque choix par le brief)

1. **Police** (une famille par défaut ; deux au plus si une inspiration associe un titrage et un texte ; servies en
   local, licence libre vérifiée) :
   - grotesques sobres : Inter, Archivo, Mona Sans, Manrope, Instrument Sans, Geist, Hanken Grotesk, Schibsted Grotesk,
     Onest, Figtree (licence OFL) ;
   - plus de caractère : Bricolage Grotesque, Familjen Grotesk, Unbounded (titres larges) ;
   - fonderie gratuite (licence à relire avant usage) : Satoshi, General Sans, Switzer, Cabinet Grotesk.
   À éviter : les polices vues partout sur les sites générés (Poppins, Montserrat, Space Grotesk). Ne pas reprendre la
   police du projet précédent sans raison.
2. **Titres** : graisse fine (300) ou affirmée (600-700), largeur serrée ou étendue (axe `wdth`), interlettrage serré
   en grand, casse (phrase ou capitales espacées pour les libellés), taille du grand titre (64 à 120 px).
3. **Grille et alignements** : éditoriale alignée à gauche (colonne de texte étroite, grands blancs à droite), centrée
   et monumentale, ou asymétrique (5/7, texte d'un côté, image de l'autre). Une logique pour tout le site.
4. **Densité** : aérée (sections de 120-160vh, une idée par écran, par défaut) ou dense (informations groupées,
   sections courtes).
5. **Cadres et surfaces** : plein cadre sans bord, cadres arrondis à un seul rayon (0, 4, 12, 16 ou 28 px), filets fins
   de séparation ou aucun.
6. **En-tête et navigation** : chapitres du film au centre de l'en-tête, menu vertical à droite, ou minimal (marque +
   un bouton) avec compteur de chapitre.
7. **Légendes du film** : bas gauche (validé), bas centre, colonne droite ; avec ou sans compteur odomètre ; avec ou
   sans chiffre clé.
8. **Geste signature** (un seul, il doit être mémorable et servir le produit) : mot géant derrière le sujet qui se met
   au point lettre par lettre, nom d'ouverture qui se dessine puis se remplit, départ physique du produit (pièces
   tournantes et montée vers la caméra, départ d'un véhicule), cadre qui s'ouvre au chargement, chiffre qui compte sur une jauge… Les autres animations
   restent discrètes.
9. **Traitement des images** : pleine couleur, noir et blanc au repos puis couleur au survol, grain plus ou moins
   présent, cadrage serré ou large, plein cadre ou dans un cadre.
10. **Thème** : sombre par défaut ; une inspiration claire le fait passer en clair (produit : site clair, studio blanc
    ou gris clair ; marque : page claire après le film, le film restant sombre).
11. **Sections** (produit) : on compose à partir des deux catalogues, voir § 6.

## 3. Les inspirations : ce qu'elles changent, ce qu'elles ne changent jamais

**Sans inspiration** : le style par défaut s'applique strictement (§ 1), avec les choix des axes du § 2 justifiés par
le brief.

**Avec une inspiration** (lien ou image) : on la capture (une capture tous les 50 px de défilement, ses vidéos à
4-8 images/s) et on relève son registre (`design.md` § 1). Elle peut changer, en reprenant ce registre **sans copier sa
page** :
- le **thème** clair ou sombre ;
- la **typographie** : jusqu'à **2 familles** si l'inspiration associe un titrage et un texte, servies en local,
  licence libre (une famille proche sous licence libre si la sienne ne l'est pas) ;
- le **traitement des titres** : taille, graisse, casse, interlettrage ;
- la **palette autour du noir et blanc** : gris chauds ou froids (jamais jusqu'au beige ou au crème sans demande),
  un accent tiré de l'inspiration s'il s'accorde au film (sinon l'accent reste celui du brief) ;
- les **formes** : rayons, bordures, ombres ;
- la **densité et la grille** des sections ;
- le **style de l'en-tête et des boutons** ;
- l'**ordre des sections** à l'intérieur de la structure du parcours (`sections-marque.md`, `sections-produit.md`) ;
- le **style des animations de section** : type d'apparition, vitesse, courbes, dans la limite du défilement jamais
  bloqué.

Chaque inspiration apporte **au moins un élément signature visible dès le premier écran**, au-dessus du film : l'en-tête,
les titres posés sur le film, un bouton, la façon de cadrer… Une inspiration qui repose sur un élément « jamais sans
demande » (§ 1) : poser la question au lieu de le reprendre d'office.

**Ce qu'elle ne change jamais — le contrat du film** :
- la mécanique du film au défilement : révélation jouée seule à l'ouverture, puis le défilement fait avancer le film ;
  vitesse calée sur le mouvement réel, aucune pause (seule exception : la pause de lecture sur les chiffres clés de la transition de fin du gabarit produit, pilotée par le défilement et jamais bloquante), aucun blocage ;
- la lisibilité mesurée des textes posés sur le film (`mood.js`, voile calculé, jamais un voile noir) ;
- les transitions sans écran noir ;
- les performances et le poids (vidéos chargées en blob, `will-change` seulement pendant un mouvement) ;
- le mobile 390 × 844, le mouvement réduit, les contrastes (≥ 4,5:1 petit texte, ≥ 3:1 grand) ;
- les polices locales, aucune requête externe ;
- la structure des sections attendue par le parcours (le film, puis les sections du gabarit, dans l'ordre que la page
  peut suivre).
- **Pas de copie** : ni ses menus, ni ses logos, ni ses textes, ni sa mise en page entière (des menus recopiés suffisent
  à faire rejeter un site).

**Montré à la validation 1** : la direction tirée de l'inspiration **côte à côte avec le style par défaut** (héros et
une section, capturés en local), et la liste « **repris de l'inspiration** / **gardé par défaut** », chaque ligne avec
sa raison (ex. « Repris : titres en capitales larges, boutons à angles vifs. Gardé : palette noir et blanc, une seule
famille pour le texte courant, légendes du film en bas à gauche »).

## 4. Marque : la signature éprouvée et les autres univers

- **Signature éprouvée, par défaut** : le logo en verre fumé creux aux arêtes d'aluminium poli, au-dessus d'un sommet de
  roche sombre sous un ciel couvert (`parcours-marque.md`, `prompts.md` § 1-2). Ses ambiances couleur sont décrites
  dans `ambiances.md`.
- **Autres univers**, seulement quand l'inspiration ou le brief le demande : une autre **matière** (métal brossé,
  céramique, verre clair…) ou un autre **décor** (désert, mer de nuages, studio…). Ils sont **non éprouvés** : le dire
  à la validation 1, avec ce qui peut mal tourner (un verre clair laisse voir le décor à travers et se mesure moins bien ;
  un décor clair demande la lisibilité calculée sur tout le film).
- **Test avant de s'engager** : après le « oui » de la validation 1, une seule image clé d'essai (la vue A, GPT Image
  2.6 high 4k, ≈ 3,25 crédits, annoncés) dans cet univers, passée par la même chaîne de mesure (`fidelite.py`,
  `overlay.py`, seuils de `coherence.md` § 3) et montrée avant de fabriquer les autres. Si elle ne tient pas les
  seuils ou ne plaît pas, revenir à la signature éprouvée ou ajuster l'univers, sans avoir dépensé plus.
- Tout le reste ne change pas : même logo exact, mêmes angles, mêmes gros plans recadrés, même film et même moteur.

## 5. La méthode

1. **Lire le brief** et l'inspiration éventuelle (§ 3).
2. **Écrire trois mots d'ambiance** tirés du métier ou du produit (ex. « précis, silencieux, technique » pour un
   instrument ; « brut, massif, aventure » pour un véhicule tout-terrain ; « léger, net, nomade » pour un appareil
   pliable). Chaque choix des axes ci-dessus doit servir ces trois mots.
3. **Choisir sur chaque axe**, en partant des valeurs prouvées du gabarit le plus proche, puis en en modifiant
   **au moins cinq** pour que le site ait sa propre identité. Noter les choix et leur raison dans `NOTES.md`
   (« Police : Manrope 300/600, parce que… » ; avec une inspiration : « repris de l'inspiration » ou « gardé par
   défaut »).
4. **Vérifier l'unicité** : comparer avec les valeurs par défaut des gabarits et avec le projet précédent s'il existe
   (même police + même grille + même geste signature = trop proche, changer au moins deux de ces trois).
5. **Montrer à la validation 1** une planche « direction artistique » : le héros et une section clé en maquette rapide
   (capture de page locale, sans image générée : rendus 3D locaux ou aplats), la police et son échelle, la palette,
   le rayon, le geste signature décrit en une phrase, les trois mots d'ambiance ; avec une inspiration, la comparaison
   et la liste du § 3. Si l'utilisateur hésite ou n'a pas donné d'inspiration, proposer **deux directions contrastées**
   (A plus proche du gabarit produit, B plus proche du gabarit véhicule, par exemple) et le laisser choisir.
6. **Appliquer** dans le gabarit : variables CSS (police, rayon, couleurs, échelle), remplacement de la police
   (`@font-face` vers un woff2 local), sections déplacées ou transplantées (§ 6), puis contrôle visuel bureau et mobile.

## 6. Produit : composer entre les deux gabarits

Deux gabarits produit partagent le même principe (film en studio piloté par le défilement, vue du dessus qui devient
la transition, puis la page) mais pas le même caractère :

| | `template/produit/` (objet : départ vers la caméra ou recul) | `template/produit-vehicule/` (véhicule ou produit qu'on vient essayer) |
|---|---|---|
| Caractère | épuré, fiche produit premium, beaucoup d'air, cadres arrondis | cinématique, plus dense, accent fort, menu vertical |
| Départ | pièces tournantes qui démarrent, souffle, montée vers la caméra, ou recul dans le noir pour un objet posé | départ vers le haut (flou de vitesse, traînée du feu arrière) |
| Après le film | Sur le terrain (usage raconté), chiffres en tuiles, « Filmé avec », finitions, comparaison, demande de commande | Sur la route, Intérieur, Versions (bascule), Essai (vrai formulaire) |

Règles pour choisir et mélanger :
- Partir du gabarit dont le **départ** correspond au produit (il vole / il roule ; un objet posé peut partir de l'un ou
  de l'autre avec un départ « recul dans le noir »).
- Ajouter, si le produit le justifie, des sections de l'autre gabarit : un produit à essayer ou réserver prend
  **Essai** ; un produit à plusieurs versions prend **Versions** (bascule) ou **Comparer** (deux cartes) ; un produit
  qui capte des images prend **Filmé avec** ; un produit qu'on habite (véhicule, espace) prend **Intérieur** ; tout
  produit prend une section d'usage raconté (**Sur le terrain** ou **Sur la route**).
- Rester court : 4 à 6 sections après le film. Une section sans rôle pour ce produit ne vient pas.
- Transplanter une section : copier ses blocs HTML, CSS et JS délimités par les repères `SECTION …` des deux gabarits
  (tableau des dépendances dans chaque `README.md`), puis la restyler avec les choix de la direction artistique.
- Le style peut être proche de l'un, de l'autre, ou entre les deux : c'est la direction artistique qui tranche, pas le
  gabarit de départ.

## 7. Ce qui a été validé ou refusé en direction artistique (repères)
- Validé : base sombre et une seule couleur d'accent ; grande typo à interlettrage serré ; légendes fixes ; cadres à
  28 px sans ombre (produit épuré) ; sur-titres numérotés statiques (marque) ; photos noir et blanc au survol (marque).
- Refusé : copier les codes d'une grande marque (« beaucoup trop » proche de ses pages), menus recopiés d'une
  inspiration, même typo d'un site à l'autre, effets d'interface en série, sections génériques.
- Les thèmes clairs (produit clair, page claire de marque) sont **nouveaux** : les montrer sur une capture à la validation 1,
  à côté de la version sombre.
