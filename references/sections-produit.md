# Parcours produit : la page après le film

Ordre validé (gabarit `template/produit/`) : **en-tête → film (studio) → transition finale → Sur le terrain
(photos de vie racontées) → chiffres en tuiles → « Filmé avec » (si le produit capte des images) → finitions →
comparaison → achat → pied de page.** Accroches HTML et constantes JS : `template/produit/README.md`.

Règles de toute la page :
- **Une photo = un seul emploi.** Les vues de studio restent dans le film ; après le film, uniquement des photos de vie
  et des images dédiées (finitions, achat). À ne pas mettre : une section qui rejoue des extraits du film dans un
  cadre (« Les points forts »), une section qui recadre le studio (« Matière », « Détails »), une piste de gros plans
  studio.
- Chaque section passe **par-dessus** la précédente (marge négative + dégradé transparent → noir), jamais un saut sec.
- Textes en Inter, titres `clamp(40px, 5.6vw, 80px)` 600, interlettrage −0,015 em ; texte courant 17-21 px.
- Boutons blancs à angles doux (rayon 6-8 px, texte noir 600), liens soulignés sans « › », aucun bleu par défaut
  (`design.md` § 8).

## 0. En-tête et ouverture
- En-tête fixe de 44 px, fond `rgba(0,0,0,.72)` + `backdrop-filter: saturate(180%) blur(20px)`, nom de la marque
  19 px / 600, 5 liens 12 px, bouton blanc « Acheter ». Apparition par simple fondu à 1,3 s.
- **Nom d'ouverture en lettres pleines** (pas en contour) : SVG des tracés de la police aux contours fusionnés
  (`objet_contour_svg.py <police> "<Nom>" … "wght=600,opsz=32" -0.015`), largeur `min(66vw, 960px)`. Le trait se
  dessine (1,6 s, 0,06 s de décalage par lettre), le remplissage monte à 0,75 s, le trait s'efface à 1,45 s ; une phrase
  factuelle à 1,5 s (ex. « Le produit, rangé, en 895 g. ») ; « Faire défiler » à 2 s.

## 1. Film et transition finale
Voir `parcours-produit.md` étapes 5 et 6 : menu vertical à droite (trait qui s'allonge de 10 à 28 px sur le chapitre
actif), légendes en bas à gauche pendant le mouvement, vignettage pour les lire, puis la transition pilotée par le
défilement.

## 2. Sur le terrain — photos de vie racontées
- 4 scènes plein écran, **une sortie racontée dans l'ordre et à la suite du film** (ex. le produit qui vient de partir :
  Sortir → Utiliser → Rentrer → Ranger ; la lumière avance avec elle : lever du soleil, matin, heure bleue, aube). Titre
  à droite (« Sur le terrain / Une sortie, du départ au retour. »), compteur « 01 / 04 », 4 traits de progression.
- La section commence 1,3 écran avant la fin du film (`margin-top: -130vh`), scène collante en `display: none` tant
  qu'elle n'a rien à montrer ; progression lue sur la position réelle à chaque image.
- La 1re photo sort du flou (28 px) avec une poussée × 1,16 → 1, sur l'horloge de la transition finale. Les suivantes
  montent par le bas avec un bord fondu de 18 %, la précédente s'assombrit (luminosité 1 → 0,4), échelle 1,14 → 1.
  **Jamais de fondu enchaîné entre deux photos du produit** (double exposition = « deux produits superposés »).
- Un grand mot par scène (`clamp(48px, 7vw, 120px)`, 600) qui entre et sort à **150 % + fondu** ; les textes
  s'effacent avant que la section suivante passe par-dessus.
- Cadrage portrait réglé photo par photo en mobile (`--posm`).
- Photos : `prompts.md` § Photos de vie ; contrôles `coherence.md` § 6.

## 3. Chiffres en tuiles
- Passe par-dessus la dernière photo. Panneau `#1d1d1f` rayon 28 px, grille 6 colonnes, tuiles noires rayon 28 px,
  chiffre `clamp(56px, 6vw, 88px)` ; chaque tuile illustrée par un gros plan recadré différent (objectif, LED, bande vitrée)
  ou une jauge qui se remplit (batterie, 1,8 s). Montée de 36 px + fondu, une fois (décalage 0,06 s).
- Une seule valeur technique en jaune optique (« 4/3 » du capteur), si la palette le prévoit.

## 4. « Filmé avec » (produit qui capte des images : caméra, appareil photo, téléphone)
- Carrousel horizontal : diapositives `min(1080px, 84vw)` (86vw en mobile), écart 20 px, voisines à 40 % d'opacité,
  légende (lieu + réglages) sous l'image active, traits de progression à gauche, flèches carrées 44 px à droite, clic
  sur une voisine, glisser au doigt (50 px).
- 4 images « prises par le produit », **sans le produit**, chacune au lieu où on l'a vu dans « Sur le terrain ».

## 5. Finitions
- Titre et phrase **centrés** ; fondu entre 2 ou 3 photos de la même vue (une seule teinte change) au clic de pastilles
  rondes de 30 px (anneau clair sur la sélection), nom de la finition dessous.

## 6. Comparer
- Panneau `#1d1d1f`, **deux cartes fixes côte à côte** (aucun menu, aucun filtre), cartes noires rayon 16 px alignées à
  gauche, lignes caractéristique 14 px / valeur 17 px séparées par un filet, prix en clair, bouton.

## 7. Achat (ou essai)
- Une image unique tirée du film (une image intermédiaire jamais montrée fixe ailleurs) dans un masque radial ; nom ;
  3 chiffres en une phrase ; « À partir de 1 990 € » en clair (sans mensualités) + grand bouton blanc ; lien souligné
  « Comparer les modèles ». Le site n'encaisse rien : sous le prix, une **demande de commande** (modèle en choix
  unique, nom, e-mail, message) dont le bouton est le seul grand bouton de la page ; envoi réel si le formulaire porte
  `data-envoi`, sinon e-mail prérempli dans la messagerie vers `data-email` ; jamais de fausse confirmation. Les boutons
  « Acheter » du comparatif présélectionnent leur modèle. Client qui vend en ligne : remplacer le formulaire par un lien
  vers sa boutique.
- Véhicule ou produit à essayer : un vrai formulaire (version, ville, créneau, coordonnées) plutôt qu'un bouton.

## 7 bis. Questions (selon le produit)
- Accordéon de 6 vraies objections, une seule réponse ouverte à la fois. Utile quand une section du gabarit ne
  s'applique pas : retirer **Filmé avec** si le produit ne capte pas d'images, **Finitions** s'il n'existe qu'une teinte,
  **Comparer** s'il n'existe qu'un modèle.
- Chiffres : un mot en exposant coloré à côté d'un chiffre est illisible ; garder le chiffre seul et mettre le mot dans
  la légende.

## 8. Pied de page
- Fond noir, filet en haut, marque, liens 13 px gris, mention « Maquette · marque et produit fictifs » (ou « maquette
  non officielle » pour une marque réelle). Une colonne en mobile.

## Variante véhicule (ou produit qu'on essaie)
Ordre : **film (1 360vh = D + 1 écrans) → Sur la route → Intérieur → Versions → Essai → pied de page.**
- **Sur la route** (520vh, `margin-top: -100vh` : elle prend le relais dès que le film se décroche, sans écran noir entre les deux) : 4 photos de vie plein écran
  (désert au crépuscule plat, ville de nuit sous la pluie, piste de montagne par temps couvert avec boue, bord de lac au
  petit matin avec un vrai matériel de camping). La 1re sort du noir (opacité + flou 10 px → net, échelle
  1,14 → 1 puis poussée très légère) ; les suivantes montent avec le bord fondu de 18 % (`b = a × 118 − 18`) et
  `translateY` de 6 %, la précédente s'assombrit (× 0,4). Un grand mot par scène (46-112 px) qui sort d'un masque ;
  délais décalés pour ne jamais chevaucher : sortie 0,25 s, mot 0,28 s, phrase 0,4 s. Vérifier qu'aucun titre ne passe
  sur le véhicule.
- **Intérieur** (300vh) : l'habitacle plein écran recule depuis le pare-brise (échelle 1,3 → 1), s'assombrit, puis
  2 cartes 4:3 (volant, banquette) montent. **Photos d'intérieur en version sombre et crépusculaire** (jamais en
  « plein jour réaliste » : l'intérieur garde le mood du site).
- **Versions** : comparatif typographique sans photo (fond d'arête d'acier à 16 % d'opacité, en niveaux de gris) ;
  bascule entre deux versions, les chiffres glissent vers les nouvelles valeurs (0,9 s) ; un bouton « Essayer la … »
  présélectionne la version dans le formulaire.
- **Essai** : vrai formulaire en 3 blocs numérotés (version en cartes sans photo avec coche en accent ; lieu, date
  — minimum demain — et créneau ; coordonnées et consentement), champs de 56 px, focus marqué d'un trait d'accent à
  gauche, erreur sous chaque champ effacée dès la correction, défilement vers le premier champ en erreur ; colonne gauche
  collante avec le **récapitulatif en direct** et la photo de studio qui suit la version choisie (seule exception
  assumée à « une photo = un seul emploi ») ; envoi : « Transmission… » 1,3 s puis accusé personnalisé avec une
  référence (créée à l'envoi et transmise avec la demande) ; envoi réel (`data-envoi`) ou e-mail prérempli
  (`data-email`), « Transmission… » pendant l'envoi, message d'erreur et bouton réactivé si le service ne répond pas ;
  jamais de fausse confirmation. `[hidden] { display: none !important }`.
- Rechargement de la page en bas : pendant 2,5 s après le chargement, si la page est déjà sous le film, la transition
  est posée finie (rien ne se rejoue).
- Mobile : les photos de route dans une **bande de 50vh fondue** (en plein écran portrait, on ne voyait qu'une roue) ;
  intérieur empilé sans scène collante ; versions et essai sur une colonne.

## Mobile et mouvement réduit
- Mobile 390 × 844 : film allégé, zoom de la vue du dessus, chiffres en haut et en bas, mot géant ≈ 27vw, photos
  recadrées une par une, carrousel 86vw, tuiles en une colonne, aucun débordement horizontal.
- Mouvement réduit : aucune vidéo, images fixes, transition par paliers, photos qui se remplacent d'un coup.
