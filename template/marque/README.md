# Gabarit « marque » (3D Premium Website : logo en verre fumé 3D au scroll)

Le code seulement : pages HTML, CSS, JavaScript, polices, logo provisoire et logos de clients provisoires. Aucune photo,
aucune vidéo : elles sont fabriquées pour chaque client.

**Textes provisoires** : les pages ne présentent aucune entreprise, même fictive. Chaque texte dit quoi écrire
(« La promesse principale / en deux lignes courtes. », « Titre du service 1 », « Une phrase qui dit ce que comprend le
service… », « Question fréquente n° 1 ? », chiffres « 00 » ou « 0,0 » avec une unité générique, marque « Marque »,
e-mail `contact@exemple.fr`, téléphone `+33 0 00 00 00 00`, adresse « Ville »). Tout est à réécrire pour le client :
liste des zones plus bas.

## Les deux pages

| Page | Rôle |
|---|---|
| `index.html` | **Page par défaut** (structure « studio ») : film en 5 chapitres, carrousel de logos clients, 8 services, méthode en 3 étapes, grille de projets, FAQ, formulaire de demande, pied de page minimal. Charge en plus `assets/css/studio.css` et `assets/js/studio.js`. |
| `variante-agence.html` | Variante « agence » : clients en mots-symboles, outils ou partenaires en rubans, offres avec prix, contact court, pied de page avec le symbole en vraie 3D (`assets/js/glass.js`). |

Les deux pages partagent le même film, le même moteur et le même `site.css`. Garder l'une, supprimer l'autre.

## Réglages par attribut sur `<html>`

| Attribut | Effet | Par défaut |
|---|---|---|
| `data-page="claire"` | **Page claire après le film** : le film (héros + 4 chapitres) reste strictement identique et sombre ; tout ce qui suit (logos, services, méthode, projets, offres, FAQ, contact, pied de page), ainsi que l'en-tête et le menu mobile une fois le film passé, passe en clair. Fonds `#f5f5f7` / `#ffffff`, texte `#1d1d1f`, secondaire `#6e6e73`, filets `rgba(0,0,0,.10)`, gris neutres froids (jamais de beige ni de crème). Fondu de fin du film vers le clair, logos clients et icônes en foncé, formulaire en verre dépoli clair, boutons `#1d1d1f` à texte blanc (survol `#3a3a3e`), projets toujours en noir et blanc avec la couleur au survol. Règles : fin de `site.css` et de `studio.css`. | page entièrement sombre |
| `data-ambiance-film` | **Film entier en ambiance couleur** : `mood.js` (lisibilité automatique du texte et de l'en-tête, calculée sur l'image de chaque chapitre) s'applique aux 5 chapitres, et plus seulement à l'aperçu `?fond=N` du héros. À mettre quand tout le film est tourné dans un décor clair ou teinté. Réglage lu en tête de `film.js` (`AMBIANCE_FILM`). | film de base, textes non retouchés |

Contrastes mesurés en page claire (petit texte ≥ 4,5:1, grand ≥ 3:1) : secondaire `#6e6e73` = 4,7:1 sur `#f5f5f7` et
5,1:1 sur `#fff` ; textes courants `#424245` = 9,2:1 ; titres `#1d1d1f` = 15,5:1 ; boutons 16,8:1. Le contact garde le
décor `montagne.jpg` derrière un voile clair : re-mesurer le contraste avec la vraie image (`scripts/contraste.py`).

## À remplacer pour chaque client

### Logo (4 fichiers dans `assets/img/`)
Les fichiers livrés dessinent un **symbole provisoire** (un disque coupé en deux par une fente horizontale, sans
lettre, sans trou, épaisseurs franches pour la 3D) et le logotype « MARQUE » (Archivo largeur 100, graisse 500,
interlettrage 40). Ils ont été produits avec les outils du skill, comme ceux du client le seront.

| Fichier | Rôle | Comment le produire |
|---|---|---|
| `marque-symbole.svg` | favicon | `scripts/logo_vectorise.py` (sortie `<préfixe>-symbole.svg`) |
| `marque-symbole_contours.json` | contours du symbole pour la 3D du pied de page (lu par `assets/js/glass.js`, `fetch`) | `scripts/logo_vectorise.py` (préfixe `assets/img/marque` : écrit directement ce fichier) |
| `marque-logotype.svg` | nom géant en bas de page | `scripts/wordmark.py` (sortie `<préfixe>-logotype.svg`), ou le logotype du client vectorisé. Un nom avec un jambage sous la ligne (Q, J, g, p) : agrandir le `viewBox` vers le bas (ici, `-698 … 828` pour la queue du Q) |
| `marque-bloc.svg` | bloc-marque de l'en-tête et du pied de page | `scripts/wordmark.py` (sortie `<préfixe>-bloc.svg`) |

Le plus simple : garder ces quatre noms de fichiers et écraser les fichiers provisoires. Si vous changez les noms,
mettre à jour les chemins dans les deux pages (en-tête, favicon, pied de page, logotype géant) et dans `glass.js`.
Logo à trous (O, A, B…) : adapter `glass.js` (voir la référence « film » du skill).
Logos du pied de page : SVG noirs en `<img>`, éclaircis par `filter` (classes `.ft__logo` et `.ft__name` de `site.css`).

### Textes (les deux pages)

| Zone | Texte provisoire actuel |
|---|---|
| `<title>`, `<meta name="description">` | « Marque — Accroche principale de la page… », description de 150 caractères |
| En-tête | bloc-marque (`alt` « Marque »), chapitres « Marque », « Service 1 » … « Service 4 », lien « Services », bouton « Action principale » |
| Héros | sur-titre « Métier · Ville », titre « La promesse principale / en deux lignes courtes. », phrase, boutons « Action principale » / « Voir les services » |
| 4 chapitres du film | icône (`aria-label` « Service N »), titre « Titre du service N / sur deux lignes courtes. », deux phrases, chiffre clé (« 0,0 unité », « 00 % », « 00 h », « 00 jours ») + son contexte |
| Logos clients | `index.html` : carrousel « Client 1 » … « Client 12 » ; variante : grille « Client 1 » … « Client 10 » + « 00 projets · 00 secteurs » |
| Services | « Ce que vous proposez, / dit en une phrase. », 8 services « Service N » + phrase ; icônes = formes géométriques provisoires (cercle, carré, triangle…) à remplacer par des icônes du métier |
| Méthode | « Votre méthode / en trois étapes. », « Étape N », « Phase N » / « 00 jours » |
| Projets (`index.html`) | « Vos derniers projets, / en images. », « Nom du projet N », « Client · Secteur », `alt` « Projet N : client, secteur » |
| Outils et offres (variante) | rubans « Outil 1 » … « Outil 24 » ; « Offre 1/2/3 », prix « 0 000 € » HT, « Ce qui est inclus n° N », note sous le prix |
| FAQ | « Question fréquente n° 1 ? » … n° 6 + réponse type, e-mail `contact@exemple.fr` |
| Contact | « Titre du contact / sur deux lignes. », phrase, « Engagement ou garantie n° N » ; formulaire : « Option 1-4 », « Tranche 1-4 », « Prénom Nom », « Nom de l'entreprise », `vous@exemple.fr`, exemple de demande ; adresse de réception `data-email="contact@exemple.fr"` du `<form>` ; accusé « Demande reçue » + « Message de confirmation… » (affiché seulement après un envoi réel réussi) |
| Pied de page | phrase de résumé, `contact@exemple.fr`, `+33 0 00 00 00 00`, « Ville », « © 2026 Marque », « Maquette · textes provisoires » (à retirer à la mise en ligne) |

Titres : au plus 26 caractères par ligne (une `<span class="ln">` par ligne), espaces insécables dans les nombres.

### Dans le JavaScript
- `assets/js/film.js` : `YAW` (angle du logo au début et à la fin de chaque chapitre, mêmes valeurs que les images
  clés 3D) et `AMBIANCES` (numéros des fichiers `fonds/fond-N.jpg` et noms affichés dans le sélecteur `?ambiances`,
  provisoires : « Ambiance bleue / verte / rouge / jaune »).
- `assets/js/site.js` : la note sous le prix de la variante agence change avec la bascule d'après les attributs
  `data-note-projet` et `data-note-abo` du `<p data-note>` (aucun texte écrit dans le script) ; `site.js` et
  `studio.js` : le texte « Envoi… » du bouton et les messages d'état du formulaire (messagerie, erreur).

## Images et vidéos à produire (jamais copiées d'un autre projet)

| Fichier | Rôle | D'où il vient |
|---|---|---|
| `assets/img/film/A.jpg`, `C2.jpg`, `G2.jpg`, `D2.jpg`, `E.jpg` (+ `B.jpg`) | images clés finales (fin de chaque chapitre, `data-end`) | `scripts/kling_in.py` (1920×1080) |
| `assets/img/film/f1.jpg` … `f5.jpg` | affiche de chaque chapitre (1re image du plan) | provisoires : `kling_in.py` ; définitives : `scripts/build_film.py` |
| `assets/video/f1.mp4` … `f5.mp4` et `f1-m.mp4` … `f5-m.mp4` | film bureau et mobile, un clip par chapitre | `scripts/build_film.py` |
| `assets/js/film-data.js` | `window.FILM_MARQUE` : clips, table défilement → temps, mouvement de chaque plan | `scripts/build_film.py` (le fichier livré est vide : sans film monté, chaque chapitre montre son image clé) |
| `assets/img/montagne.jpg` | fond de la section contact | décor maître étalonné, 2400 px, JPEG qualité 82 |
| `assets/img/fonds/fond-N.jpg`, `fond-N-noir.jpg`, `fonds/mini/fond-N.jpg` | ambiances au choix (`?ambiances&fond=N`), en option | voir la référence « ambiances » du skill (`niveau_base.py`, `verre_noir.py`) |
| `assets/img/marques/<nom>.svg` + `marques.json` | carrousel de logos (`index.html`) ; livrés : `client-1.svg` … `client-12.svg`, provisoires | `scripts/marques_svg.py` avec la liste des vrais clients (`[["slug", "NOM", "police", interlettrage, étirement], …]`), puis recopier les `<img>` de la ligne `<div class="marq__row">` (`alt` = nom, `--h` = valeur `h` de `marques.json`) |
| `assets/img/studio-step-1.jpg` … `3.jpg` | 3 sculptures de verre abstraites de la méthode (`index.html`) | GPT Image + même calage que `scripts/steps_match.py` |
| `assets/img/projets/parfum.jpg`, `auto.jpg`, `montre.jpg`, `sac.jpg`, `plateau.jpg`, `joaillerie.jpg` | grille de projets (`index.html`), 1600 px de côté long (noms attendus par le gabarit, à garder ou renommer avec les `src`) | vraies photos des projets du client |
| `assets/img/step-1.jpg` … `step-3.jpg` | méthode de la variante agence | GPT Image 2K + `scripts/steps_match.py` |

Pour réécrire la page : remplacer chaque texte provisoire, puis chercher qu'il n'en reste aucun (« Titre du »,
« Service 1 », « 0,0 unité », `exemple.fr`…).

## Le formulaire de contact (aucune fausse confirmation)
Les deux pages envoient vraiment la demande, de l'une de ces deux façons, réglées par attributs sur le `<form>` :

| Attribut | Effet |
|---|---|
| `data-email="contact@exemple.fr"` | **Sans `data-envoi`** : la messagerie de l'internaute s'ouvre avec un e-mail prérempli vers cette adresse (objet + tous les champs, choix des pastilles compris), et le message « Votre messagerie s'ouvre avec votre demande… Rien ne s'ouvre ? Écrivez à … » s'affiche sous le bouton. Aucun accusé n'est affiché. À remplacer par l'adresse du client. |
| `data-envoi="https://…"` | **Envoi réel** : `fetch` POST vers cette adresse (service de formulaires ou fonction serveur), en `FormData` (champs `type`, `budget`, `nom`, `entreprise`, `email`, `delai`, `demande`, `objet` ; variante : `email`, `objet`). Bouton désactivé et « Envoi… » pendant l'envoi ; accusé (`.brief__ok`, ou `.cta.is-sent` pour la variante) seulement après une réponse positive ; sinon message d'erreur clair et bouton réactivé. |
| `data-format="json"` | avec `data-envoi` : envoie un objet JSON au lieu de `FormData` |
| `data-objet="…"` | objet de l'e-mail (complété par le nom de l'internaute) |

Le nom des groupes de pastilles vient de `data-nom` sur chaque `.chips`. La validation est inchangée (champs requis,
un seul choix par groupe). Test : `scripts/test_brief.mjs`.


## Ce qui peut rester tel quel
- Le moteur du film : `assets/js/scrub.js` (défilement → vidéo lissé, mode « affiches seules » en mouvement réduit),
  `film.js` (légendes, en-tête), `mood.js` (lisibilité automatique dans chaque ambiance).
- `assets/js/vendor/` (GSAP, ScrollTrigger, three.js), `assets/fonts/` + `assets/css/fonts.css` (Archivo variable).
- `site.css` et `studio.css` : seules les couleurs (`:root`) et les tailles changent éventuellement. `site.css` contient
  aussi le style de sections non utilisées (constat, réalisations, impact, témoignages, dont `../img/film/roche.jpg`) :
  inoffensif, à nettoyer en option.

## Vérifier
`python3 <skill>/scripts/serveur_local.py <ce dossier>`, puis ouvrir l'adresse affichée (`http://localhost:<port>/`) (et la même page
avec `data-page="claire"`). Sans médias, la console ne doit montrer que des 404 d'images et de vidéos absentes, aucune
erreur JavaScript.
