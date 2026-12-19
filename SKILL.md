---
name: 3d-premium-website
description: "Crée un site vitrine 3D animé premium : un film en 3D piloté par le défilement, à partir de trois formulaires courts à cocher. Parcours MARQUE : le logo refait à l'identique en verre 3D flotte au-dessus d'un décor photoréaliste et le défilement fait avancer un film Kling 4.0 de gros plans du logo, un chapitre par service. Parcours PRODUIT : l'objet, réel ou inventé mais identique sur toutes les images, se révèle dans un studio noir ou clair, la caméra en fait le tour avec des gros plans, puis une transition et des photos en situation. Style par défaut sobre (noir et blanc et un accent), ajustable par une inspiration ; plan validé avant toute génération, images mesurées, devis chiffré, aucune vidéo sans accord, tests bureau et mobile ; marche aussi sans connecteur, en génération manuelle. Utiliser dès que quelqu'un veut un site au scroll avec vidéo, un site produit cinématique, un logo 3D en verre, un film piloté par le défilement, une landing premium avec Higgsfield ou Kling, ou lance /3d-premium-website."
---

# 3D Premium Website — site 3D animé premium

**Version 1.1 — 2026-12-15** (historique : `CHANGELOG.md`)

Ce skill mène n'importe qui, étape par étape, jusqu'à un site vitrine 3D animé premium. La 3D est **un film calculé à
l'avance que le défilement fait avancer**, pas un objet que le visiteur manipule. La raison de chaque règle :
`references/erreurs-a-eviter.md` (à ouvrir en cas de doute sur un choix).

| Parcours | Ce qu'on obtient |
|---|---|
| **Marque** | Le logo refait en 3D (par défaut : verre fumé creux, arêtes argent, au-dessus d'un sommet sombre) tourne seul au chargement ; au défilement, des gros plans du logo, un service par chapitre. Puis marques, 8 services, méthode, projets, FAQ, brief de contact, en sombre ou en clair. |
| **Produit** | L'objet se révèle dans un studio noir (ou clair), la caméra en fait le tour jusqu'à une vue signature qui devient la transition (mot géant, chiffres clés, l'objet part). Puis la page : usage en photos, chiffres, versions, essai, commande… |

Gabarits : `template/marque/` ; produit : `template/produit/` (appareil ou objet) ou `template/produit-vehicule/`
(véhicule, produit qu'on vient essayer), ou un style entre les deux.

## Ce dont le skill a besoin

| Besoin | Avec l'outil | Sinon |
|---|---|---|
| Poser les questions | formulaires à cocher (`AskUserQuestion`) | les mêmes questions numérotées dans la conversation (`references/questionnaire.md`) |
| Générer images et vidéos | connecteur **Higgsfield** dans Claude | **génération manuelle** : la personne génère ce que liste `work/a-generer.md` avec son compte (`references/higgsfield.md` § 6) |
| Calculer en local (rendus 3D, mesures, montage, tests) | Node, Python et Chrome | installés à part à l'étape 0, ou bac à sable Higgsfield (`references/installation.md` § 4) |

## Le déroulé (toujours dans cet ordre)

**Seule lecture obligatoire au départ : `references/questionnaire.md`.** Chaque autre référence se lit à l'étape où
elle sert (« Lire à cette étape »).

0. **Vérifier les outils**, sans bruit si tout est là.
1. **Questionnaire** : 3 formulaires courts à cocher → `brief.md`.
2. **Direction artistique, plan du site et des animations, devis estimé → VALIDATION 1** (0 crédit).
3. **Images clés photoréalistes, mesurées → VALIDATION 2** : planche, mesures, devis du film.
4. **Film Kling 4.0**, contrôlé image par image.
5. **Montage et moteur de défilement** : raccords invisibles, jamais de pause (seule exception : règle 7).
6. **La page** : sections réécrites pour le client, images de section.
7. **Contrôles mesurés** : bureau, mobile, film masqué, carte graphique, vrai défilement enregistré.
8. **Livraison de la maquette locale** : le seul moment où le site s'ouvre (§ Livraison).

Détail des étapes 2 à 8 : `references/parcours-marque.md` ou `references/parcours-produit.md`.

## Étape 0 — Vérifier les outils (avant toute question)

`SK=~/.claude/skills/3d-premium-website` (ou le dossier réel du skill, partout où ce document écrit `$SK`), puis
`bash "$SK/scripts/installer_outils.sh" --verifier` : tout est là, ne rien dire. Il manque Node, Python ou un
navigateur : **une seule question** (installer dans un dossier à part, sans rien toucher d'autre ?), puis
l'installateur tourne en arrière-plan pendant le formulaire 1. Ensuite, chaque commande commence par
`[ -f ~/.3d-premium-website/env.sh ] && . ~/.3d-premium-website/env.sh`. Refus ou échec : bac à sable Higgsfield.
**Lire à cette étape**, seulement s'il manque un outil : `references/installation.md`.

## Étape 1 — Le questionnaire

Suivre `references/questionnaire.md` : le projet, puis les chapitres du film (services ou points forts), les
couleurs, une inspiration éventuelle et **en dernier** le logo ou les images du produit. Ne jamais redemander une
information déjà donnée, ni le budget. Les couleurs sont la seule question de goût : aucune question de style ni de
thème. **Sans inspiration**, le style par défaut s'applique strictement ; **avec une inspiration**, elle décide du
thème et ajuste le style dans les limites de `references/direction-artistique.md` § 3 (sans copier sa page ni toucher
au contrat du film), avec au moins un élément signature visible dès le premier écran.

## Étape 2 — Le plan → VALIDATION 1 (rien n'est généré avant)

Monter le projet (§ Monter le projet), concevoir la **direction artistique** (`direction-artistique.md` § 5 : au
moins cinq choix différents du gabarit), puis montrer en planches de pages locales capturées (0 crédit) ce que liste
le parcours (§ 2c) : marque, symbole vectorisé mesuré, 6 angles en 3D locale, storyboard des 5 plans ; produit, fiche
de design et **plan des animations** ; les deux, plan du site, palette, planche de direction artistique (deux
directions contrastées sans inspiration ; avec une, côte à côte avec le style par défaut), la transition créative de
fin de film quand une bonne idée existe (`animations.md` § 7), et le devis estimé (`tools/devis.py`) avec la marge
annoncée de 10 crédits au plus pour refaire une image dont la mesure échoue ; marque hors signature éprouvée :
« non éprouvé » et image clé d'essai (≈ 3,25 crédits, générée seulement après le « oui »).

Puis une seule question : valider ou changer, jusqu'au « oui ». Un « oui » au plan ne vaut pas accord vidéo.
**Lire à cette étape** : le fichier du parcours (§ Étape 2), `direction-artistique.md`, `couleurs.md`, `animations.md`.

## Étape 3 — Images clés → VALIDATION 2 (le devis du film)

Fabriquer et mesurer les images clés (`coherence.md` § 3). Écrire `work/plan-devis.json` (modèles :
`scripts/exemple-devis-marque.json`, `scripts/exemple-devis-produit.json`), lancer
`python3 tools/devis.py work/plan-devis.json --md`, confirmer le prix exact avec l'estimateur Higgsfield, puis
présenter avec la planche des images clés deux options chiffrées : **formule complète** (recommandée) et **formule
essentielle** (risque annoncé : un plan raté coûte une prise de plus).
**Lire à cette étape** : `coherence.md`, `higgsfield.md`, `prompts.md` ; marque avec un accent : `ambiances.md`.

## Étapes 4 à 8 — Film, montage, page, contrôles

Suivre le fichier du parcours. **Lire à ces étapes** : film et montage, `film-marque.md` (marque) ou
`parcours-produit.md` § 4 à 6, et `pieges-techniques.md` § 1-2 ; la page, `sections-marque.md` ou
`sections-produit.md` et `design.md` ; les contrôles, `pieges-techniques.md` § 3-4 et `coherence.md` § 9.

## Décisions de production (la seule source : les références renvoient ici)

| Sujet | Marque | Produit |
|---|---|---|
| Décor et images clés | GPT Image 2.6 (`gpt_image_2_6`), quality high, 4k, 16:9 | Nano Banana 3 (`nano_banana_3`), 4k, 16:9, `thinking_level: high` ; vue qui dérive malgré les références : GPT Image 2.6 high 4k |
| Essais par image clé | 1 par vue (refaite si sa mesure échoue) | 2 pour la maîtresse et pour chaque vue |
| Gros plans | recadrage d'une vue large + `upscale_image` 4k (zoom ×2,4 à ×3) | produit réel : idem ; produit inventé : vue générée depuis le rendu de la maquette |
| Ambiances (si un accent est choisi) | GPT Image 2.6 high 4k, recoloration de l'image clé A | — |
| Images de section, photos de vie | GPT Image 2.6 high 2k | idem |
| Vidéo | Kling 4.0 (`kling4_0`), image-to-video, 1080p, 16:9, image de début + image de fin ; jamais `auto`, jamais depuis un devis | idem |
| Images envoyées à Kling | 2 560 × 1 440 JPEG 95 (`kling_in.py`), mêmes fichiers d'un plan à l'autre | idem |
| Durée des plans | P1 8 s, P2 à P5 6 s | 5 s par plan |
| Prises par plan | **formule complète, par défaut** : 2 sur les plans en mouvement (P2 à P5), 1 sur P1 (caméra fixe) ; **formule essentielle**, seulement si choisie à la validation 2 : 1 partout | formule complète : 2 par plan (tous en mouvement, révélation comprise) ; formule essentielle : 1 |
| Seuils de mesure | `references/coherence.md` § 3 (ambiances : `references/ambiances.md`) | `references/coherence.md` § 3 |
| Prix | `scripts/prix.json` (vérifié le 2026-12-15), calcul `tools/devis.py`, confirmés par l'estimateur avant la validation 2 | idem |
| Budgets de référence | 269,75 crédits (179,75 en formule essentielle) | produit inventé, 7 plans : 358 ; objet réel, 5 plans : 212,75 ; véhicule, 4 plans : 202 (`references/higgsfield.md` § 4) |
| Plafonds sans redemander | **images** : le montant annoncé à la validation 1 ; seule exception, annoncée dès la validation 1 : jusqu'à 10 crédits de plus pour refaire une image dont la mesure échoue (noté au journal) ; **vidéo** : le montant accepté à la validation 2, sans exception. Au-delà (plan raté à refaire, image de plus, autre univers) : redemander avec le coût | idem |

## Les règles, en trois niveaux

### 1. Qualité — toujours, non négociable
1. **Rien n'est généré avant la validation 1, aucune vidéo avant la validation 2** ; chaque accord nomme un montant
   annoncé, qui n'est jamais dépassé. Seule exception, annoncée dès la validation 1 : jusqu'à 10 crédits pour refaire
   une image dont la mesure échoue. Jamais de dépassement sur la vidéo.
2. **Une source de vérité pour la forme** : le SVG du logo, la maquette 3D du produit inventé ou l'image maîtresse
   validée du produit réel ; aucune forme générée « de mémoire ».
3. **Chaque image clé est mesurée** (`coherence.md` § 3) : plus de 10 % d'écart, on refait l'image, jamais la vidéo.
   Gros plans du logo et du produit réel = recadrages agrandis, jamais un prompt « close-up ».
4. **Aucun collage ni retouche locale sans l'annoncer** et le faire valider sur un avant/après zoomé.
5. **Vidéo : Kling 4.0 uniquement**, paramètres explicites ; vérifier le modèle dans chaque réponse.
6. **Dans le film : un seul décor, un seul objet, un seul sens de rotation**, jamais deux fois le même plan, jamais de
   zoom sur une image fixe pour simuler une caméra. Les ambiances recolorent ce même décor ; les photos hors du film
   ont leurs propres lieux.
7. **Le défilement n'est jamais bloqué et le film ne marque jamais de pause** : vitesse calée sur le mouvement réel,
   raccords en plein mouvement, jamais de retour forcé. **Seule exception : la pause de lecture sur les chiffres clés
   de la transition de fin (gabarit produit), pilotée par le défilement et jamais bloquante.** Seule l'ouverture se
   joue seule au chargement (produit : la révélation ; marque : le cadre qui s'ouvre, le logo qui tourne), ses textes
   restent jusqu'au premier défilement ; ensuite rien ne démarre sans le défilement (un effet court qu'il déclenche,
   comme des chiffres qui se comptent, peut finir seul).
8. **Lisible et accessible, mesuré** : contraste ≥ 4,5:1 (petit texte), ≥ 3:1 (grand), mesuré au pixel sur ce qui est
   affiché (`scripts/contraste.py`, `template/marque/assets/js/mood.js`), jamais un voile noir ; mobile 390 × 844 sans
   débordement ; mouvement réduit (aucune vidéo, images fixes) ; la page tient **film masqué**.
9. **Rien ne sort du site** : polices et bibliothèques en local, aucune requête vers un autre site. Seule exception :
   l'envoi du formulaire vers le service choisi par la personne (`data-envoi`) ; sinon, e-mail prérempli.
10. **Une photo = un seul emploi** sur la page ; les vues de studio restent dans le film.
11. **Textes vrais** : chiffres, prix et clients non fournis marqués « à confirmer » ; aucune fausse confirmation de
    formulaire ; aucun témoignage illustré d'un visage généré.
12. **Tester comme l'utilisateur** : Chrome avec carte graphique et Retina, vrai défilement enregistré.
13. **Parler juste** : dans la langue de l'utilisateur ; jamais « c'est corrigé » sans avoir regardé la zone à taille
    réelle.
14. **Le site seulement à la livraison** : aux validations, des planches et des captures ; le serveur local tourne dès
    le montage pour les fabriquer, mais le site n'est ouvert et son adresse donnée qu'à la dernière étape.
15. **Tout reste en local** : rien en ligne sans demande explicite ; la marque réelle d'un tiers (pas celle de la
    personne) reste une maquette non officielle, jamais publiée.

### 2. Style par défaut — sans inspiration ; ajustable par une inspiration ou le brief
- **Une direction artistique par projet**, jamais un gabarit rendu tel quel.
- **Noir et blanc + au plus un accent**, réservé à ce qui agit (`couleurs.md`).
- **Une famille de police** grotesque variable, en local (marque : Archivo ; produit : Inter), chiffres tabulaires.
- **Thème sombre**. Produit : studio noir (blanc ou gris clair en thème clair), seul l'objet éclairé. Marque : **la
  signature éprouvée**, verre fumé creux aux arêtes argent au-dessus d'un sommet sombre sous un ciel couvert.
- **Densité aérée**, sections courtes ; un seul rayon de cadre ; aucune ombre ni motif.
- **Un geste signature**, les autres animations ✅ de `animations.md`.
- **Textes factuels et chiffrés**, phrases courtes.

Ajustements dans les limites de `direction-artistique.md` § 3, jamais sur le contrat du film. Autre univers de marque
(matière ou décor) sur demande : « non éprouvé », testé d'abord sur une image clé (`direction-artistique.md` § 4).

### 3. Jamais sans demande explicite
Le skill ne le fait pas de lui-même ni parce qu'une inspiration le contient (il demande alors confirmation). Sur
demande explicite : prévenir une fois du risque, en une phrase, puis le faire. Exceptions, refusées même sur demande
(règles de qualité) : témoignage illustré d'un visage généré (règle 11), zoom sur une image fixe (règle 6).

- Fond beige, crème, sable ou gris chaud : lu tout de suite comme « fait par IA ».
- Personnes ou visages (produit : des mains au plus) : un visage généré change d'une image à l'autre.
- Néon, halo, lueur ou liseré saturé sur l'objet : casse le photoréalisme.
- Plusieurs accents, violet ou rose en accent : la couleur ne signale plus ce qui agit.
- Dégradés colorés de fond, motifs décoratifs (grille, points) : remplissage injustifié.
- Objets figuratifs en verre (objets du métier) : « trop figuratif » ; sculptures abstraites par défaut.
- Effets « tech » en série (HUD, code temps, balayage laser, dédoublement rouge/cyan) : « trop chargé, cheap » ; au
  plus un geste discret.
- Ambiance de décor claire ou joyeuse (marque) : le logo se perd, le texte ne ressort plus.
- Police à chasse fixe, titres poétiques à virgule, emojis, mots creux, pastilles à point coloré, boutons pilule
  fléchés partout, icônes de bibliothèque : tics de gabarit et d'écriture d'IA.

Détail : `design.md` § 9 et `erreurs-a-eviter.md`.

## Monter le projet (commun aux deux parcours)

```bash
SK=~/.claude/skills/3d-premium-website
[ -f ~/.3d-premium-website/env.sh ] && . ~/.3d-premium-website/env.sh
P="<dossier de travail>/<slug>"
mkdir -p "$P"/{sources/ref,sources/keyframes/final,sources/video/raw,work,rendu,tools}
cp -R "$SK/template/marque/." "$P/"                     # ou template/produit, template/produit-vehicule
cp -R "$SK"/scripts/* "$P/tools/"
cp "$SK/scripts/logo3d.html" "$SK/scripts/cam.json" "$P/work/"   # parcours marque : rendu 3D du logo
mkdir -p "$P/work/rec" && cp "$SK"/scripts/choreo-*.json "$P/work/rec/"
cd "$P/tools" && npm install && npx playwright-core install ffmpeg && cd ..
python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt   # Windows : python -m venv .venv puis .venv/Scripts/pip
python3 tools/serveur_local.py "$P"     # en arrière-plan, pour les captures : port libre, localhost fiable
```
Python : `.venv/bin/python -I tools/…` depuis la racine du projet (Windows : `.venv/Scripts/python`) ; autre
navigateur et usage des outils : `scripts/README.md`. Ouvrir `NOTES.md` dès le début : décisions, prompts, mesures,
prises retenues et **journal des crédits** (job, quoi, modèle, crédits ; seulement ses propres jobs :
`higgsfield.md` § 1).

## Carte des fichiers

| Fichier | Contenu |
|---|---|
| `references/questionnaire.md` · `references/installation.md` | Formulaires, modèle de `brief.md` ; outils et installation |
| `references/parcours-marque.md` · `references/parcours-produit.md` | Étapes 2 à 8 de chaque parcours |
| `references/direction-artistique.md` · `references/design.md` · `references/couleurs.md` | Style par défaut, inspirations, contrat du film ; système de design, signaux « IA slop » ; couleurs et contrastes |
| `references/coherence.md` · `references/prompts.md` · `references/higgsfield.md` | Mesures, seuils et rejets ; exemples de prompts ; appels, prix, budgets, génération manuelle |
| `references/film-marque.md` · `references/ambiances.md` | Film du logo ; ambiances du décor et lisibilité automatique |
| `references/sections-marque.md` · `references/sections-produit.md` · `references/animations.md` | La page section par section ; animations et leur statut |
| `references/pieges-techniques.md` · `references/erreurs-a-eviter.md` | Pièges techniques et corrections ; ce qui est refusé et pourquoi |
| `template/marque/` · `template/produit/` · `template/produit-vehicule/` | Gabarits (code et textes provisoires, sans images ni vidéos) |
| `scripts/` | Outils, `scripts/prix.json`, `scripts/devis.py` (index : `scripts/README.md`) ; `CHANGELOG.md` : versions |

## Livraison

Le **seul moment** où l'on montre le site, dans une fenêtre de la conversation plutôt qu'en simple lien : ajouter au
`.claude/launch.json` du dossier ouvert dans Claude (parfois le dossier parent du projet) une entrée sur un port libre,
`{"name": "<slug>", "runtimeExecutable": "python3", "runtimeArgs": ["<projet>/tools/serveur_local.py", "<projet>",
"--port", "<port>", "--strict"], "port": <port>}`, l'ouvrir avec `preview_start`, puis afficher le volet (`show_pane`
« preview » quand il existe) ; elle sert aussi à rouvrir le site. Sans volet (Claude Code dans un terminal) : donner
l'adresse `http://localhost:<port>/` affichée par `tools/serveur_local.py`.

Le message dit en clair : **maquette locale**, où elle est et comment la rouvrir, ce qui a été fait, les mesures
(fidélité, raccords), les crédits dépensés et le total, ce qui reste provisoire (chiffres, clients, prix, textes)
et ce qui n'a pas été vérifié (vrai téléphone, autres navigateurs…). Puis la liste **« Avant la mise en ligne »** :
- formulaire branché (`data-envoi` vers un service de formulaires ou une fonction serveur, testé), ou adresse de
  `data-email` vérifiée par un e-mail de test reçu ;
- mentions légales et confidentialité (qui reçoit les demandes, pour quoi, combien de temps) ; bandeau de
  consentement si une mesure d'audience ou un outil tiers dépose des traceurs ;
- vidéos légères et hébergement adapté (service rapide, requêtes partielles acceptées) ;
- titre, description et image de partage de chaque page ; favicon (le symbole du client) ;
- mentions de maquette retirées (« Maquette », « textes provisoires », `noindex`), chiffres « à confirmer » confirmés ;
- test sur un vrai téléphone.

Envoyer les captures et les vidéos de `rendu/`.
