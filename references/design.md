# Design : le système, et ce qui fait « IA slop »

Objectif : **un site 3D animé premium**, avec une vraie identité et un mood cohérent du premier écran au pied de page.
Le juge le plus sévère regarde la page **film masqué** : hiérarchie, textes, rythme et images doivent suffire. Une
vidéo magnifique ne sauve pas une page générique.

La grammaire des meilleurs sites produits au scroll, qui forme le **style par défaut** (ajustable par une inspiration :
`direction-artistique.md` § 3) : menu = chapitres de l'objet en petites capitales espacées, une seule famille de
police, titres géants, légende « 02 / Profil » avec filet, un seul accent (filets, numéros, unités), aucune pilule ni
carte ni icône ni dégradé, une phrase factuelle et chiffrée par chapitre, une inspection continue d'**un** objet dans
**un** lieu. Les trois niveaux de règles (qualité, style par défaut, jamais sans demande) : `SKILL.md`.

## 1. Avant de dessiner

- **Sans inspiration** : le style par défaut de ce fichier s'applique strictement.
- **Avec une inspiration** : la capturer image par image (une capture tous les 50 px de défilement, ses vidéos découpées
  à 4-8 images/s) et lister chaque micro-détail : typographie, durées, courbes, déclencheurs, comportement de l'en-tête,
  mobile. Elle peut changer le thème, la typographie (jusqu'à 2 familles), les titres, la palette autour du noir et
  blanc, les formes, la densité et la grille, l'en-tête et les boutons, l'ordre des sections et le style de leurs
  animations ; jamais le contrat du film (liste exacte : `direction-artistique.md` § 3). Elle apporte **au moins un
  élément signature visible dès le premier écran**, jamais un gabarit à recopier (des menus recopiés d'une inspiration
  suffisent à faire rejeter un site).
- **Storyboard continu** : le site est un film. Chaque scène dit ce qu'on voit, le mouvement de caméra, comment on
  passe à la suivante et le texte affiché. Jamais deux fois la même image, jamais un objet de décor sans logique.
- Chaque projet a sa direction artistique : ne pas recopier le look d'un autre site fait avec ce skill.

## 2. Typographie

- **Par défaut, une seule famille variable, servie en local** (woff2 dans `assets/fonts/`) :
  - marque : **Archivo** variable (largeur 62-125, graisse 100-900) ;
  - produit : **Inter** variable (opsz + wght).
  - Autre grotesque selon la direction artistique (`direction-artistique.md` § 2) ; avec une inspiration qui associe
    un titrage et un texte : **deux familles au plus**, servies en local, licence libre.
- **Police à chasse fixe : jamais sans demande explicite** (JetBrains Mono et consorts « font IA slop ») : chiffres,
  badges et libellés techniques restent dans la police principale, en **chiffres tabulaires**
  (`font-variant-numeric: tabular-nums`).
- Libellés : capitales espacées (marque : largeur 125 %, 11,5 px, +0,16 em).
- Titres :
  - marque : sur 2 lignes, **26 caractères au plus par ligne** (au-delà, ils passent sur 4 lignes en mobile) ; une
    ligne de titre = un `.ln` pour l'animation ;
  - produit : grand titre en 80-96 px, graisse 600, interlettrage serré (−1,2 px à 80 px, −1,44 px à 96 px), texte
    `#f5f5f7` ; chiffres de tuile en 28 px / 600.
- Texte en contour : jamais `-webkit-text-stroke` sur une police variable (« on voit les tracés des formes de la
  lettre »). Utiliser une instance de la police aux contours fusionnés (`scripts/objet_contour_svg.py`).
- Espaces insécables dans les nombres, les unités et les prix (« 4 990 kg », « 24 h », « 1 290 € »), à chaque
  réécriture.

## 3. Mise en page

- Scènes plein cadre pour le film ; après le film, **page courte et dense** : chaque section a un rôle, aucune n'est
  là pour remplir. Structures validées : `sections-marque.md`, `sections-produit.md`.
- Largeur utile : 1 260-1 330 px, marges `max(24px, (100vw − largeur) / 2)`. Rien ne déborde en mobile
  (`overflow-x: clip` sur les sections).
- Sur-titres de section : numéro + filet + libellé, **sans aucune animation** (ni texte qui se retape, ni filet qui
  se trace).
- Le plan du film est **reculé** pour respirer : sujet ≈ 60 % de la largeur, bords fondus dans le noir (« trop zoomé,
  il faut que ça respire »).

## 4. Composants

| Composant | Règle |
|---|---|
| En-tête (marque) | bloc-marque à gauche, les 5 chapitres du film au centre en capitales espacées (filet sous l'actif), un lien et un bouton à droite ; `mix-blend-mode: difference` ; **aucun mouvement vertical** au chargement, simple fondu ; se cache en descendant après le film, revient en remontant |
| Menu des chapitres (produit) | vertical, à droite, numéro en accent, trait qui suit le chapitre actif ; clic = défilement lissé jusqu'à l'angle ; masqué hors du film |
| Légende du film | une seule à la fois, fixe (le film défile dessous), « 01 / Nom » + titre + une phrase (+ un chiffre clé centré sur sa phrase pour la marque) ; jamais d'écran sans texte pendant le film |
| Bouton | marque : 46 px de haut, fond blanc, rayon 4 px, texte 14,5 px / 500, au survol le fond s'éclaircit seulement (`#dfe2e5`, 0,25 s) ; produit : fond `#f5f5f7`, texte noir 600, rayon 6-8 px. **Jamais** : texte qui se retape, agrandissement, flèche qui s'échange, pilule partout. Flèche = SVG en masque, pas le caractère « → » (il tombe sous l'axe du texte) |
| Tuiles et cadres (produit) | fond noir, rayon 28 px, **aucune ombre** ; la séparation vient du changement de surface et d'un filet de 1 px |
| Formulaire | un vrai formulaire : choix uniques en boutons (type, budget ou version), nom, e-mail, échéance, message ; états du bouton (envoi en cours, succès, erreur avec bouton réactivé). **Jamais de fausse confirmation** : envoi réel si le formulaire porte `data-envoi="<adresse>"`, sinon e-mail prérempli dans la messagerie de l'internaute vers `data-email` (« Votre messagerie s'ouvre avec votre demande… »). La « phrase à trous » a été rejetée (« fait pas du tout formulaire ») |
| FAQ | 6 vraies objections du métier ; accordéon, le « + » pivote en « − » |
| Pied de page | minimal, noir : marque, liens, coordonnées, mentions (et « maquette » si marque réelle ou démonstration) |
| Logos clients | carrousel continu de logos blancs ; vrais clients uniquement en ligne ; sur une maquette, des marques fictives composées en vectoriel (jamais de vraies marques) |

## 5. Rédaction

- Langue de l'utilisateur ; phrases courtes, **factuelles et chiffrées**.
- **Aucun titre poétique à virgule** (« La craie, le temps. ») : tic d'IA repéré immédiatement.
- Une section en scènes raconte **un fil logique** dans l'ordre (ex. après le départ du produit : Sortir → Utiliser →
  Rentrer → Ranger), jamais une liste de mots-clés (« Littoral, Montagne, Rangé, Nuit » = « n'a pas de sens »).
- Chiffres, prix, clients non fournis : plausibles, marqués « à confirmer » dans `NOTES.md` et signalés à la livraison.
- Le métier du client doit **incarner le mood** du site (épique, premium, cinématique). Un métier qui ne fait
  qu'« habiter » le décor sonne faux (des guides de haute montagne sous un logo-monument : « on mettrait pas un logo
  ici »). En cas de doute, proposer 3 ou 4 positionnements au plan.

## 6. Images de la page

- **Une photo = un seul emploi** sur toute la page. Les vues de studio restent dans le film ; une section qui ne fait
  que recadrer le studio (« Matière », « Détails ») est rejetée.
- Marque : méthode illustrée de **sculptures abstraites** dans le verre du logo (les objets du métier en verre sont
  « trop figuratifs ») ; projets en **photos de campagne de luxe en lumière naturelle** (ni clair-obscur spectaculaire,
  « trop IA », ni photo banale, « pas assez premium »), en noir et blanc au repos, couleur au survol.
- Produit : **photos de vie « vraie prise de vue »** (lumières banales, traces d'usage, grain, couleurs vraies ; les
  ciels dramatiques orange et bleu = « filtre IA ») ; pour un produit qui filme ou photographie, ce qu'il a « vu » ;
  des mains au plus, jamais de visage.
- Prompts : `prompts.md`. Contrôles : `coherence.md`.

## 7. Mouvement

- Peu de gestes, chacun parfait. Le statut de chaque animation est dans `animations.md` : proposer d'abord les ✅.
- Courbes douces et longues (`expo.out`, `power4.out`) ; apparitions du flou au net (+14 px, 0,9 s) ; chiffres comptés
  qui ralentissent en fin de course (2,4 s).
- **On ne bloque jamais le défilement** de l'utilisateur, on ne le ramène jamais de force : une transition suit le
  défilement, avec au plus une zone où rien ne bouge pour lire.
- `prefers-reduced-motion` : aucune vidéo téléchargée, chaque chapitre montre son image, aucune animation.

## 8. Style produit premium, sans tomber dans les codes d'une grande marque

À prendre : noir pur, grandes images du produit sur fond noir, une police grotesque à interlettrage serré, cadres et
tuiles à 28 px sans ombre, chiffres en tuiles, un bleu réservé à l'achat, une valeur technique en jaune une seule fois.
À éviter (jugé « beaucoup trop » proche des pages d'un grand constructeur, donc impersonnel) : pied de page en bande grise à petits caractères avec « Retour en haut › »
bleu, capsule grise « À partir de … ou … /mois », pastilles bleues arrondies partout, liens bleus suivis de « › »,
menus en pilule à chevron, pilule floutée de lecture avec points, filtres et menus déroulants dans un comparatif
(montrer les deux modèles côte à côte). Remplacer par : bouton blanc à angles doux, prix en clair, liens soulignés,
menus = libellé + trait, traits fins de progression, pied de page noir.

## 9. Signaux « IA slop » : jamais sans demande explicite

Le skill ne les fait jamais de lui-même, ni parce qu'une inspiration en contient (il pose alors une question de
confirmation). Si la personne en demande un explicitement, il prévient une fois du risque, puis le fait (`SKILL.md`,
niveau 3).

- Fond beige, crème, sable ou gris chaud ; studio généré qui tire vers le chaud ou le rosé.
- Pastille-étiquette avec un point coloré ; bouton pilule avec flèche partout ; en-tête « logo + 3 liens numérotés +
  bouton pilule ».
- Police à chasse fixe ; motif CSS décoratif (grille, points) ; dégradé décoratif ; halo, lueur, néon ; verre dépoli
  partout (un seul panneau de formulaire, au plus).
- Titres poétiques à virgule ; mots creux (« révolutionnaire », « solutions innovantes ») ; emojis.
- Icônes de bibliothèque (les icônes de services sont dessinées pour le client : SVG 32 px, trait 1,4, angles vifs,
  sans remplissage, vérifiées en grand et à 32 px).
- Personnes générées, visages (un visage change d'une image à l'autre).
- HUD, code temps, « REC », décodage de texte, balayage laser, dédoublement rouge/cyan : un seul geste discret au plus
  (« tu as tout gâché, trop chargé, cheap »).
- Décor générique (coucher de soleil, heure dorée, studio gris plat) ; produit minuscule dans un plan large ; détouré
  qui glisse sur un fond (« autocollant »).

Restent des règles de **qualité**, même sur demande : aucun témoignage illustré d'un visage généré ni faux logo client
présenté comme réel (textes vrais), aucun zoom dans une image fixe pour simuler une caméra (règles du film).

## 10. Thèmes clairs
Possibles et nouveaux, choisis par une inspiration claire : site produit entièrement clair (studio blanc ou gris
clair) ou, pour une marque, page claire après le film (le film reste sombre). Mêmes règles que le sombre : gris
neutres ou froids (beige ou crème seulement sur demande explicite), un seul accent, texte `#1d1d1f` sur `#f5f5f7`. Valeurs : `couleurs.md` § 5. Sur un site clair, les fondus de bord et
vignettages du film vont vers le fond clair, jamais vers le noir.

## 11. Technique et accessibilité

- GSAP, ScrollTrigger, Lenis et three.js **copiés en local** (`assets/js/vendor/`), polices en local, aucun CDN,
  aucune requête vers un autre site (règle de qualité).
- Mobile 390 × 844 vérifié : en-tête compact, menu plein écran, film en bande fondue, rien qui déborde.
- Contrastes (règle de qualité) : petit texte ≥ 4,5:1, grand texte ≥ 3:1, mesurés au pixel sur ce qui est réellement
  affiché (`contraste.py`, `mood.js`).
- Performance : vidéos chargées en blob, `will-change` posé **seulement** quand un élément bouge et retiré ensuite
  (voir `pieges-techniques.md`, clignotements en Retina).
