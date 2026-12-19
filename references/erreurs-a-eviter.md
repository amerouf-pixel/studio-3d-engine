# Erreurs à éviter : ce qui est refusé, pourquoi, et la règle

Chaque règle du skill a une raison. Ce fichier les regroupe par thème : à relire avant de proposer un plan, car la
plupart de ces erreurs sont des réflexes naturels. Chaque ligne donne ce qui est refusé, la raison (souvent la phrase
telle qu'un client la dit) et la règle à appliquer. Les refus de **goût** (fond beige, ambiance claire, objets
figuratifs, effets « tech »…) se lisent « jamais sans demande explicite » (`SKILL.md`, niveau 3) : le skill ne les
propose pas, mais les fait si la personne les demande, après l'avoir prévenue. Les refus de **qualité** (mesures,
blocage du défilement, collage non annoncé, fausse confirmation…) valent toujours.

## 1. Direction et design

| Refusé | Raison | Règle |
|---|---|---|
| Un site qui reprend un gabarit ou les menus d'une inspiration | « Ultra IA slop, pas du tout tech » ; « tous les menus sont les mêmes que l'inspiration » | Niveau premium, une vraie identité par site (`direction-artistique.md`) ; une inspiration apporte au moins un élément signature et ajuste le style dans des limites précises, jamais sa page recopiée |
| Une page qui ne tient que par la vidéo | « Si on retire la vidéo d'arrière-plan tes sites sont vraiment mauvais » ; « le reste du site après la zone héro est juste mauvais » | La page est jugée **film masqué** : hiérarchie, textes, rythme et images doivent suffire |
| Des « touches cyberpunk » : balayage laser, dédoublement rouge/cyan, HUD, code temps | « Tu as tout gâché, trop chargé, cheap » | L'immersion vient du film ; au plus un geste tech discret |
| Les codes d'un grand constructeur : pied de page gris, capsule de prix à mensualités, pastilles et liens bleus à « › » | « Ce genre de détail fait beaucoup trop [grande marque] » | Liste « à éviter » de `design.md` § 8 : bouton blanc, prix en clair, liens soulignés, pied noir |
| Des icônes de bibliothèque | génériques, signal « IA slop » | Icônes dessinées pour le client (SVG 32 px, trait 1,4), vérifiées en grand et à 32 px |
| Un effet fantaisie au survol des boutons (texte qui se retape, flèche qui s'échange) | « Enlève l'effet sur les boutons, il fait beugué » | Seul le fond s'éclaircit au survol |
| Le caractère « → » dans les boutons | « La flèche n'est pas bien calée » | Flèche SVG en masque |
| Des sur-titres animés | « Enlever l'animation sur les eyebrows » | Sur-titres statiques : numéro + filet + libellé |
| `-webkit-text-stroke` sur une police variable | « Les contours du texte sont mal faits » | Police aux contours fusionnés (`objet_contour_svg.py`) |
| Un nom d'ouverture en contour seul | « Que ça s'écrive en full, pas en contour » | Le trait se dessine, puis la lettre se remplit |
| Des mots qui sortent de leur masque à 105 % | « Les lettres des mots précédents sont perceptibles » | Sortie à 150 % + fondu |
| Un en-tête qui arrive tard ou qui glisse verticalement | « Le header arrive un peu trop tard » | Simple fondu d'opacité dès 1,3 s, quand le cadre est presque plein écran ; aucun mouvement vertical |
| Un menu des chapitres horizontal (produit) | « À la verticale pour le rendre plus immersif et dynamique » | Menu vertical à droite, trait qui suit le chapitre actif |
| Un voile noir posé sur le film pour lire le texte | « Que le texte ressorte sans gâcher la colorimétrie » | Lisibilité calculée et mesurée (`mood.js`), jamais un voile noir |
| Une ambiance de décor claire ou joyeuse | « Pas de clair, enlève toutes les claires » | Ambiances sombres par défaut ; claire seulement sur demande explicite (`ambiances.md`) |

## 2. Film et vidéo

| Refusé | Raison | Règle |
|---|---|---|
| Un zoom dans une image fixe pour simuler un gros plan | « Pas de rotation, ultra cheap » | Orbite réelle de la caméra ; gros plans = recadrages agrandis d'une vue large, filmés par Kling |
| Deux fois le même plan, un site construit sans storyboard | « Le site est juste ultra mal pensé » ; « 2 fois le même plan » | Storyboard complet avant de construire ; jamais deux fois le même plan |
| Une révélation sans mouvement, des aperçus qui saccadent | « L'animation saccade… ajouter une légère rotation pendant l'apparition » | Une révélation a un vrai mouvement de caméra ; aperçus en rendu sous-pixel (jamais `zoompan`) |
| Un plan trop serré sur le sujet | « Beaucoup trop zoomé, il faut le reculer » | Plateau reculé : sujet ≈ 60 % de la largeur (`--recul: .68`), bords fondus, vignettage |
| Un film qui s'arrête sans plan final | « Finir sur un plan du dessus pour faire une transition vers la suite » | Le film finit sur une vue signature, qui devient la transition |
| Un départ dans le noir rapproché (× 1,10) « pour faire reculer la caméra » | « Un effet de dézoom pas smooth entre ces 2 plans » | Départ noir au cadrage exact de l'image d'arrivée ; jamais « pulls back » dans le prompt ; `objet_stabilise.py` si l'échelle bouge |
| Une affiche différente de la première image du film | « La première image dézoome d'un seul coup » | Affiche = 1re image du film final |
| Un fondu de la fin d'un plan vers l'image clé fixe | « Les jonctions… les images sautent et on les voit en double » | Jamais de fondu vers une image clé fixe ; mesurer (`align.py`) avant de régénérer : le double vient du montage, pas de Kling |
| Des sauts entre les plans corrigés au hasard | « Les images sautent entre chaque plan, parfois un fond mal calé » | Mesurer avant de corriger : la géométrie est souvent juste, les sauts viennent du seek non lissé, d'un zoom pendant un palier ou du départ de Kling → coupes en plein mouvement + lissage |
| Des textes du film qui défilent avec la page | « Les textes restent sur place et ne scrollent pas, juste une transition et le texte change » | Légendes fixes, une seule à la fois ; jamais d'écran sans texte pendant le film |
| Une prise qui dessine un détail incroyable dans le verre (montagne peu crédible) | défaut visible à 200 % | Chaque prise regardée image par image ; d'où 2 prises par mouvement de caméra |
| Des prises où un détail change de matière (bande vitrée noire devenue argentée, détail sombre devenu disque argenté) ou qui reviennent en arrière | la forme ou la matière morphe | Prise écartée ; on ne garde que des prises sans aucune déformation |
| Des pièces fines repliables ouvertes par Kling | elles se dressent, tournoient, prennent une forme de silhouette | Éviter d'ouvrir des pièces fines à l'image, ou prévoir une reprise avec le prompt d'appoint (`prompts.md`) |

## 3. Images et cohérence

| Refusé | Raison | Règle |
|---|---|---|
| Un logo redessiné à l'œil | la forme dérive dès la première image | Le logo est refait mathématiquement (droites et congés) et mesuré : recouvrement ≥ 0,99 (valeur de référence 0,998) |
| Des angles générés séparément | on obtient un autre objet à chaque vue | Chaque angle = édition de l'image maîtresse ou rendu de la maquette 3D, toujours en référence |
| Un objet fin et complexe (pièces fines, petites ouvertures répétées) | « Des trucs bizarres en haut et en bas… miteux » : il morphe en vidéo | Sujet rigide aux formes simples ; prévenir au plan s'il a des pièces fines |
| Un fond et un sol trop clairs dans le studio | « Mood sombre, seul l'objet se révèle par la lumière » | Le sujet est toujours la chose la plus claire ; le décor n'est qu'une lueur |
| Des barres de lumière visibles derrière le produit | « Pourquoi 2 lignes verticales de lumière ? aucun sens » | Aucune source de lumière visible, aucun objet de décor sans logique ; « no visible light source in the frame » |
| Un plan technique au trait posé sur une photo | « Moche » | Pas de dessin technique sur une photo |
| Un produit minuscule dans un plan large, un décor générique (coucher de soleil, studio gris plat) | « IA slop » | Sujet à 60-90 % du cadre ou en macro, décor conçu, monochrome + un accent |
| Un produit réel approximatif | « Le modèle exact, qu'on soit bien d'accord » ; « cette fois en plus réaliste » | Vérifier l'identité exacte (marque, modèle, version, couleur) ; maîtresse en vraie photo de studio (moyen format 80 mm f/8) |
| Une vue générée d'une face jamais photographiée (dessus d'un objet réel) | rien ne garantit la forme | La vue finale du film ne montre que des faces documentées (ex. profil incliné de 30° plutôt qu'une vue du dessus inventée) |
| Un profil généré trop long | GPT allonge la profondeur (+15 % mesuré) | Donner en référence la photo de cette face, écrire la proportion en toutes lettres, mesurer |
| Une pièce mobile inclinée générée (grille brouillée, angle faux) | la forme change | Image d'arrivée fabriquée en local par rotation de la pièce dans le plan |
| Un collage du logo sur le décor maître | « Je veux pas de collage, j'ai jamais demandé de collage » ; halo gris puis liseré sombre sur les gros plans | Images clés = sorties GPT telles quelles + étalonnage commun ; aucun collage ni retouche locale sans l'annoncer et le faire valider |
| Un halo déclaré « réglé » sur la foi d'une mesure | « Le halo n'est pas "gone" du tout, il est toujours ultra visible pour un humain » | Les mesures ne remplacent pas l'œil : regarder à taille réelle, avant/après zoomé |
| Des ambiances dans un décor différent du décor de base | « Les arrière-plans manquent de fidélité avec le gris » | Une ambiance = même décor, seule la couleur change ; ciel ≈ 2 × plus clair que la roche |
| Un verre teinté par l'ambiance | « Un verre plus noir… pas l'impression d'un filtre de couleur » ; puis rouge et jaune « un peu trop noirs » | Verre presque neutre, dosé par couleur : × 0,6 bleu et vert, × 0,72 rouge et jaune (`verre_noir.py`) |
| Des images de méthode qui sortent du monde du film | « Images 3D en verre comme le logo pour illustrer les étapes, même mood » | Images de section = même matière, même décor que le film |
| Des images de méthode restées grises sous un film en couleur | « Ça vaut le mettre en jaune aussi, même dans le skill ça doit prendre la couleur » | Film en ambiance couleur → images de méthode générées dans la même ambiance (image clé A en couleur en référence) |
| Des images grises recolorées en local | « Ça c'est laid, merci de recolorer en générant » ; blocs de compression, bruit, effet de filtre | Toujours régénérer dans l'ambiance ; aucun transfert de couleur sur des images presque neutres |
| Un film en ambiance jugé trop sombre, seulement éclairci | « Le fond me paraît trop dark », puis « non, regénère » | Ambiance lumineuse = décor et images clés régénérés en lumière claire, étalonnage doux (`--lumineux`) |
| Des objets du métier faits en verre (caméra, bobine, storyboard) | « La 3D est trop figurative » | Sculptures abstraites et géométriques |
| Des photos de projets en clair-obscur « cinematic », puis des photos naturelles banales | « Trop sombres, trop IA » ; « pas assez premium » | Photos de campagne de luxe en lumière naturelle, noir et blanc au repos, couleur au survol |
| Des photos de vie aux ciels dramatiques, HDR, saturées | « Photos ultra réalistes, pas le filtre IA » | Brief « vraie prise de vue » + étalonnage (`produit_photos_vie.py`) |
| Un intérieur photographié en plein jour | « Ces photos étaient bien mieux avant » | L'intérieur garde le mood sombre ; le réalisme plein jour vaut pour les extérieurs |
| Une photo de vie physiquement illogique (produit tourné à l'opposé de ce qu'il vise, ciel saturé) | incohérence visible | Photo écartée avant de la montrer |
| Un texte gravé du produit reproduit dans les images | texte déformé, marque visible | Aucun texte, logo ni plaque dans les images : la marque n'existe qu'en HTML |
| Un calque coupé en deux par le retrait des pièces tournantes | « [Le produit] se sépare en deux » | Retrait des pièces limité au cercle de chaque axe de rotation ; regarder chaque calque seul sur fond gris |
| Une image régénérée servie depuis le cache | « [Cette partie] bug » : le cache garde une image abîmée | Versionner l'URL de toute image régénérée (`?v=2`) |

## 4. Transitions et défilement

| Refusé | Raison | Règle |
|---|---|---|
| Des paliers : film arrêté pendant la légende | « Dès qu'on finit une vidéo il y a comme une pause » ; « éviter les pauses entre chaque plan » | Vitesse visuelle constante (défilement → temps calé sur le mouvement réel) ; légendes pendant le mouvement |
| Une transition qui avale la molette ou bloque la page | « Ça bloque, le scroll marche plus » ; « 20 min pour passer… tu détruis le site » | Jamais de blocage : progression qui suit le défilement, avec une zone de pause **dans** le défilement |
| Un retour automatique au milieu de la pause | il se bat avec le geste : la page clignote | Aucun retour forcé |
| Deux sujets visibles en même temps pendant la transition | « Il y a 2 [objets] qui se superposent » | Une seule horloge pour toute la transition ; tester le pire cas (saut brutal) |
| Un fondu enchaîné entre deux photos du produit | double exposition = deux produits superposés | Les scènes montent par le bas (bord fondu 18 %), la précédente s'assombrit |
| Un relais vidéo → calque dont les masques diffèrent | « Le dégradé noir en haut et en bas saute » ; « toujours un à-coup » | Relais = calques identiques au pixel et au masque |
| Un calque posé au-dessus de la vidéo | « Le masque du haut et du bas disparaît d'un coup » | Calque détouré **sous** la vidéo, fondu enchaîné ; ne jamais juger sur des captures sans carte graphique |
| Un détouré qui glisse sur un fond (véhicule) | « Pas immersif, beugé, cheap » : un autocollant | Le film porte l'immersion ; pour un véhicule, un départ physique (`animations.md` § 7) |
| Un départ long ou peu physique | « Une transition qui fait comme si [le véhicule] roulait » ; « faire durer beaucoup moins » | Départ court ; après un départ, la suite arrive tout de suite |
| Un départ « décoratif » (objet à pièces tournantes) | « La transition est cool mais elle pourrait être plus immersive » | Le départ est physique : vraies pièces tournantes qui démarrent, souffle, le produit se soulève et monte vers la caméra |
| Une image laissée à moitié fondue | « Smooth encore + la transition » | Fondu déclenché au seuil puis mené à terme seul |
| Une photo qui s'ouvre depuis une fente lumineuse | « Cette transition vraiment moyenne » | Supprimée ; la page monte simplement par-dessus si aucune idée n'est logique |
| Des clignotements au retour en arrière | « Quand on scroll en arrière c'est ultra bugué, tout clignote » ; « j'ai toujours le même problème » | Tester avec carte graphique et écran Retina ; calque propre posé à la demande, jamais de `will-change` permanent |

## 5. Page et sections

| Refusé | Raison | Règle |
|---|---|---|
| Des sections pour remplir (constat, réalisations, journal, impact, témoignages, expertises, outils) | sans rôle | Page courte : chaque section a un rôle |
| Un héros chargé | « Simplifier la zone héros » | Sur-titre, titre sur 2 lignes, une phrase, deux actions ; le logo occupe l'écran |
| Un sur-titre et une télémétrie sur les chapitres du film, un chiffre décalé | « Ça on l'enlève » ; « le texte semble décalé » | Icône dans un cadre, aucune télémétrie, chiffre clé centré sur sa phrase |
| Des logos de vraies marques sur une maquette | interdit sans accord | Sur une maquette : marques fictives composées en vectoriel ; en ligne : les vrais clients uniquement |
| Une grille d'offres et de prix par défaut | « Une grille bento de projets à la place des prix » | Page par défaut : projets en bento ; les offres seulement si le client vend des forfaits (variante agence) |
| Un formulaire « phrase à trous » | « Le formulaire fait pas du tout formulaire » ; « un meilleur formulaire » | Vrai formulaire : choix uniques en boutons, champs, états, confirmation |
| Une fausse confirmation (« Demande reçue » alors que rien n'est parti) | le client perd des demandes sans le savoir, l'internaute croit avoir écrit | Envoi réel (`data-envoi`) ou e-mail prérempli dans la messagerie (`data-email`) ; l'accusé n'apparaît qu'après une vraie réponse du service ; erreur affichée et bouton réactivé |
| Un pied de page avec le logo 3D qui tourne | « Footer plus minimaliste, sans le logo qui tourne » | Pied de page minimal |
| Des images qui se répètent (sections « Matière », « Détails », cartes de version illustrées) | « Trop d'images qui se répètent, sections inutiles » | Une photo = un seul emploi ; les vues de studio restent dans le film |
| Une section qui rejoue des extraits du film | « Enlever cette section » | Pas de section qui rejoue le film |
| Un sélecteur pour comparer deux modèles | « Enlever ce filtre qui n'a aucun sens » | Deux cartes fixes côte à côte |
| Un récapitulatif de formulaire sans image | « Ici on peut garder la photo de base » | Quand rien d'autre n'illustre un choix, la photo de studio qui suit la version choisie (seule exception à « une photo = un emploi ») |
| Pas de photos d'usage après le film | « Des images photoréalistes du produit en application, comme sur les pages des fabricants » | Après le film : photos de vie + ce que le produit capte |
| Des sections du gabarit qui ne s'appliquent pas au produit | sans rôle | Retirer Filmé avec, Finitions ou Comparer quand ils ne s'appliquent pas |
| Un mot en exposant coloré à côté d'un chiffre | illisible | Le chiffre seul ; le mot dans la légende |

## 6. Rédaction

| Refusé | Raison | Règle |
|---|---|---|
| Des scènes en mots-clés (« Littoral, montagne, rangé, nuit ») | « Ça n'a pas de sens comme cheminement » | Des étapes dans l'ordre (ex. Sortir → Utiliser → Rentrer → Ranger) |
| Un métier qui ne fait qu'habiter le décor (guides de haute montagne sous un logo-monument) | « On mettrait pas un logo ici » | Le métier doit incarner le mood ; en cas de doute, proposer 3 ou 4 positionnements |
| Des titres poétiques à virgule | tic d'IA | Textes factuels et chiffrés |
| Des messages dans une autre langue que celle de l'utilisateur | « Pourquoi tu parles en anglais ? » | Tous les messages dans la langue de l'utilisateur |

## 7. Méthode de travail

| Refusé | Raison | Règle |
|---|---|---|
| Générer avant d'avoir montré le plan | « Propose un design, le plan du site et les plans 3D avant de commencer à tout générer » | Validation 1 : planches locales à 0 crédit, rien n'est généré avant le « oui » |
| Choisir à la place de l'utilisateur quand le formulaire est interrompu (fichier déposé au milieu) | « Redonne le formulaire » | Reposer le formulaire sans les questions déjà répondues ; le logo ou les images en toute dernière question |
| Dépasser le montant vidéo accepté | une réponse comme « formule essentielle (120) » ou « formule complète (210) » fixe un montant | Le coût vidéo est présenté en options chiffrées (`tools/devis.py`) ; la réponse vaut accord pour ce montant, jamais plus (seule exception, annoncée à la validation 1 : jusqu'à 10 crédits pour refaire une image dont la mesure échoue ; jamais de dépassement sur la vidéo) |
| Rappeler un plafond de crédits à chaque message | « Pourquoi tu précises "sur 500 crédits" à chaque fois ? » | Donner les crédits dépensés et le total, sans plafond |
| Corriger plus que l'élément signalé | « Tu as enlevé l'animation du début que je voulais garder ; je parlais uniquement du header » | Ne corriger que l'élément nommé ; demander si c'est ambigu |
| Annoncer « c'est réglé » sans avoir regardé | « Pourquoi il y a une genre de partie grise autour des logos ? » | Vérifier à taille réelle, sur la zone exacte de la capture, avant de dire « corrigé » |
| Demander le chemin d'images collées dans le chat | perte de temps | Chercher d'abord les captures récentes du Bureau et des Téléchargements (mêmes dimensions) |
