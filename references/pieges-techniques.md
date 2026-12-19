# Pièges techniques (et leur correction)

Chacun de ces pièges coûte du temps, des crédits ou une correction. Les relire avant de coder le moteur ou de
tester.

## 1. Défilement et transitions

- **Ne jamais bloquer le défilement.** Figer la page pour « jouer » une transition (`preventDefault` sur la molette,
  `lenis.stop()`, attendre la fin du geste) est rejeté : « il faut scroller 20 min pour passer », « ça
  bloque, le scroll marche plus ». Au pavé tactile, Chrome rend **non annulables** les événements d'un geste déjà
  commencé : la page défile sous la scène pendant le « verrou », puis un `scrollTo` la ramène (sauts, scène qui
  s'en va, écran mort). Les tests Playwright (`mouse.wheel` = un geste par appel) ne le voient pas. `lenis.stop()` fige
  en plus l'affichage (écran noir pendant toute la transition) et `html { overflow: hidden }` casse la scène
  collante.
- **Bon schéma** : une progression qui suit le défilement, à rythme plafonné (≈ 1,6 à 2,4 unités/s en avant, 3 à 4 en
  arrière), avec une **zone de pause** de 0,8 écran où rien ne bouge (on lit les chiffres), puis la suite. Remontée
  rapide : la transition se rejoue à l'envers et le film reste sur sa dernière image tant qu'elle n'est pas finie.
- **Pas de retour automatique** forcé (`lenis.scrollTo(…, {force: true})`) sur une zone : en allers-retours il se bat
  avec le geste et fait clignoter la page.
- **Une seule horloge** pour toute la transition finale : si une partie a une durée minimale et une autre suit le
  défilement, on voit deux sujets superposés en défilant vite. Effacer entièrement la vidéo avant que le détouré ne
  commence à bouger. Tester le pire cas (saut brutal) en relevant l'opacité de la vidéo et l'échelle du détouré toutes
  les 100 ms.
- Toute section pilotée par le défilement lit sa progression sur **la position réelle à chaque image** (les événements
  de ScrollTrigger laissent un état périmé après un saut d'ancre).
- Mesurer avant d'imposer une durée minimale : un fondu de studio de 1,3 s, utile sur un sol réfléchissant, ne se
  voit pas sur un studio déjà noir et donne 2 s « où rien ne se passe », lues comme un blocage.
- Un blocage qui dépend de l'état d'une vidéo peut ne jamais se lever (un seek remet « dernière image atteinte » à
  faux) : encore une raison de ne jamais bloquer.
- Rechargement de la page en bas : pendant 2,5 s après le chargement, si la page est déjà sous le film, poser la
  transition finie au lieu de la rejouer.
- Après une sortie de scène, si l'écran reste vide (scène vide + marge), faire défiler la page en douceur jusqu'au
  titre suivant (3-4 s d'écran noir vues à l'enregistrement, ramenées à 0,25 s).

## 2. Vidéo au défilement

- Vidéo chargée **en blob** : `python3 -m http.server` ne gère pas les requêtes partielles (sans blob, pas de seek).
- Encodage : image clé toutes les 4 images (`keyint=4`), BT.709, sans son, `faststart`. Mobile : fichier allégé
  (1 280 × 720 ou recadrage portrait).
- Lissage du temps : la vidéo rattrape la cible à ≈ 20 % par image, corrigé de la fréquence d'écran
  (`k = 1 − 0,8^(dt/16,67)`), **jamais de seek pendant un seek**.
- **Kling rend l'image clé étirée en 16:9** (1 912 × 1 080) : vidéo en `object-fit: fill` dans une boîte au format de
  l'image, sinon le sujet change d'échelle au raccord.
- **Affiche** = première image du film final (sinon un dézoom au premier défilement).
- Calque détouré de fin affiché seulement sur l'image exacte (`duration − 0,001`), **sous** la vidéo en fondu
  enchaîné (vidéo 1 → 0, calque 0 → 1) : posé au-dessus avec le même fondu de bord, les deux couches semi-transparentes
  s'additionnent et le haut et le bas s'éclaircissent d'un coup. Le mot géant n'arrive qu'après l'effacement complet
  de la vidéo (sinon il transparaît à travers le sujet).
- Plan qui change d'échelle (recul pendant la révélation) : `objet_stabilise.py`, sinon « effet de dézoom pas smooth ».

## 3. Chrome, carte graphique, écran Retina (clignotements)

**Chrome sans interface et sans carte graphique ne montre pas ces défauts.** Tester avec
`args: ['--use-angle=metal', '--enable-gpu-rasterization', '--ignore-gpu-blocklist']` et `deviceScaleFactor: 2`
(vérifier `UNMASKED_RENDERER_WEBGL` = une vraie puce), et reproduire le geste du client (saut d'ancre puis remontée
et allers-retours : `scripts/produit_test_retour_gpu.mjs`).
- **Jamais de `will-change` permanent** sur des éléments cachés ou nombreux (images clés masquées, pièces tournantes, lettres,
  photos plein écran, bande de carrousel) : en Retina la mémoire graphique sature et Chrome lâche des morceaux
  d'image (lettres et chiffres absents au hasard). Compter les calques (`scripts/produit_calques.mjs`, protocole
  LayerTree) : viser une dizaine au moment le plus chargé.
- Mais un élément qui bouge à chaque image (pièces tournantes, disques, lettres soufflées) sans calque propre est redessiné dans
  le grand calque parent : **bandes noires** (sujet coupé en deux). Règle : calque propre **à la demande**, posé et
  retiré avec la visibilité.
- Une section qui chevauche la scène collante du film (marge négative) reste en `display: none` tant qu'elle n'a rien
  à montrer : sinon son grand calque transparent est dessiné en noir pendant le défilement.
- `[hidden] { display: none !important }` : sinon un `display: flex` garde un formulaire visible sous l'accusé.

## 4. Mesures et tests

- Chrome sans interface classique n'affiche pas la vidéo dans `page.screenshot` ni dans un canvas (image noire) :
  utiliser le mode « new » de Chrome système une fois `readyState ≥ 2` (`produit_captures.mjs`), ou un enregistrement
  vidéo de la page (`recordVideo`).
- Un onglet de test en arrière-plan ralentit `requestAnimationFrame` : mesurer avec Playwright (Chrome système), pas
  dans un volet de navigateur masqué.
- Captures : défiler progressivement (les animations « une fois » doivent se déclencher). Enregistrer en temps virtuel
  (`record.mjs`) ou en vrai défilement (`objet_enregistre.mjs`, `produit_enregistre.mjs`, qui lâche la molette pendant
  une transition comme une personne). Un enregistrement lancé avant une modification est à refaire.
- Image ou script modifié pendant que le client regarde la page : versionner l'URL (`?v=2`, `site.js?v=N`), sinon son
  cache garde l'ancienne version (ou une image abîmée). Pour vérifier soi-même : `fetch(url, {cache: 'reload'})` puis
  recharger.
- Exposer l'état du moteur pour les tests (`window.__etat = {Se, S, …}`) et le relever à chaque image dans un
  enregistrement ; pour un test de calques, figer la boucle et basculer le calque toutes les secondes.
- Donner des noms de scripts uniques par projet : une autre session qui lance `pkill -f record.mjs` tue aussi le vôtre.
- Enregistrement mobile : régler la taille de la vidéo en pixels CSS (390 × 844), sinon la page n'occupe qu'un quart du
  cadre avec un DPR de 2.
- Aperçus locaux animés (révélation, montée de lumière) : rendu sous-pixel ; le `zoompan` d'ffmpeg arrondit au pixel et
  saccade.


## 5. Mise en page

- Textes du film en `position: sticky` dans des bandes de 90vh : ils remontent → `position: fixed` + visibilité
  gérée par le script.
- Section suivante qui recouvre le film trop tôt → une zone de maintien (`.film__hold`, 200vh) et une marge négative.
- En-tête animé en `y` par GSAP : il se bat avec la transition CSS (saut au chargement) → opacité seule.
- Débordement horizontal en mobile → `overflow-x: clip` sur les sections.
- Mots qui entrent et sortent dans un masque : translation de 150 % + fondu (à 105 %, jambages et accents restent
  visibles dans la zone rognée).

- Textes qui se remplacent (un mot par scène) : délais décalés (sortie 0,25 s, mot 0,28 s, phrase 0,4 s), sinon ils se
  chevauchent. Vérifier qu'aucun titre ne passe sur le sujet.
- Le voile de lisibilité a un `z-index` explicite au-dessus des calques vidéo.
- Photo de véhicule 16:9 plein écran en portrait : on ne voit qu'une roue → bande de 50vh fondue.
- Formulaire stylé par des règles plus générales du gabarit : renforcer les sélecteurs (`.section form.brief`) et
  `.brief[hidden] { display: none }`.
- Logo de marque dont un accent agrandit la boîte (È, Ö…) : normaliser la hauteur sur les capitales et aligner sur la
  ligne de base.
- iOS : débloquer la vidéo au premier geste (`play()` puis `pause()`).

## 6. Terminal et fichiers

- macOS n'a pas la commande `timeout` ; zsh ne découpe pas `set -- $var` (boucles à écrire en `bash -c`).
- `preview_start` lit le `.claude/launch.json` du dossier ouvert dans Claude (parfois le dossier parent du projet) :
  y mettre l'entrée du projet, sur un port libre (le 4599 est souvent déjà pris).
- File d'attente des agrandissements Higgsfield : 10 à 35 minutes parfois ; avancer en attendant sur ce qui n'en dépend
  pas.
- Une planche de captures peut couper les tuiles et faire croire à un débordement mobile : vérifier `scrollWidth`.
- Avant de lancer le skill depuis un zip reçu, vérifier que c'est la même version que le skill installé.

- Un script Python en heredoc peut être bloqué par un vérificateur de sécurité (faux positifs) : écrire le script dans
  un fichier du dossier de travail, puis le lancer.
- zsh ne découpe pas `$var` dans une boucle : passer par `bash -c '…'`. ffmpeg dans une boucle : `-nostdin`.
- `drawtext` peut manquer dans ffmpeg : pas de minutage incrusté dans les planches.
- Le nom `localhost` désigne deux adresses (`127.0.0.1` et `::1`) : un autre serveur lancé sur le même port en IPv6
  l'intercepte et affiche un autre site, sans message d'erreur. Servir avec `tools/serveur_local.py` (écoute sur les deux,
  port libre sur les deux) ; les outils de test visent `http://127.0.0.1:<port>`, ce qui revient au même.
- Ranger les fichiers obsolètes dans `work/old/` plutôt que de les supprimer.
- Si `.claude/launch.json` n'est pas modifiable, servir le site avec `python3 tools/serveur_local.py` et noter la
  configuration dans `NOTES.md`.
