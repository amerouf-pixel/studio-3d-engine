# Le questionnaire (étape 1)

Trois formulaires `AskUserQuestion` courts (le dernier n'a que deux questions), et rien d'autre dans le chat pendant cette étape : pas de paragraphe
d'explication, pas de question en texte libre. L'outil ajoute de lui-même une réponse « Autre » à chaque question :
c'est là que l'utilisateur écrit les réponses ouvertes (nom, description, coordonnées). Chaque question a donc des
options neutres du type « Je l'écris dans Autre ».

Règles :
- **Tous les messages dans la langue de l'utilisateur**, même les courts messages de suivi.
- **Formulaire interrompu** (un fichier déposé dans le chat ferme la carte) : reposer le même formulaire, sans les
  questions déjà répondues. Ne jamais choisir à la place de l'utilisateur.
- Ne jamais redemander ce que l'utilisateur a déjà donné (nom, fichier joint, lien) : retirer la question, ou la
  remplacer par une confirmation (« J'ai noté "Aubrac Studio" » / « Corriger dans Autre »).
- Ne jamais demander le budget, la durée du film, des choix techniques ou des chiffres à ce stade : le coût est
  présenté, chiffré, aux validations 1 et 2.
- Si une réponse ouverte est vide ou floue, proposer soi-même un contenu provisoire au plan (validation 1), où
  l'utilisateur le corrige. On ne bloque jamais le questionnaire pour une précision.
- **Le logo (parcours marque) ou les images du produit (parcours produit) sont toujours la toute dernière question du
  dernier formulaire** : la personne répond d'abord à tout ce qui se coche, puis dépose son fichier.
- En-têtes (`header`) de 12 caractères au plus. Première option = celle qu'on recommande, suffixe « (recommandé) ».

**Sans l'outil de formulaire** (`AskUserQuestion` absent) : poser les mêmes questions dans la conversation, un
formulaire à la fois, **numérotées** (1, 2, 3…), chaque option numérotée (1a, 1b…) avec sa description courte, la
recommandée en premier, plus « autre : écris ta réponse ». La personne répond par les numéros (« 1a, 2 : Aubrac Studio,
3b… ») ou en texte libre. Mêmes règles : rien d'autre dans le message, rien redemandé, le logo ou les images en dernier.

## Formulaire 1 — le projet (4 questions)

| # | header | Question | Options (label — description) |
|---|---|---|---|
| 1 | `Type de site` | « Tu veux créer un site pour… ? » | **Ma marque** — « Site vitrine : ton logo refait en verre 3D flotte au-dessus d'un décor, tourne lentement, et le scroll enchaîne des gros plans du logo, un chapitre par service. » · **Un produit** — « Site produit : l'objet se révèle dans un studio noir, la caméra en fait le tour au scroll avec des gros plans, puis des photos en situation. » |
| 2 | `Marque` | « Le nom de ta marque ou de ton entreprise ? » | **Je l'écris dans Autre** — « Tel qu'il doit apparaître sur le site. » · **Je n'en ai pas encore** — « Je t'en proposerai 3, vérifiés (domaine libre, aucune marque existante). » |
| 3 | `Activité` | « Que fait ton entreprise, pour qui et où ? » | **Je l'écris dans Autre** — « 2 ou 3 phrases suffisent : métier, clients, ville ou zone. » · **J'ai déjà un site** — « Donne son adresse dans Autre : je le lis et j'en tire l'essentiel. » |
| 4 | `Contact` | « Les coordonnées à afficher sur le site ? » | **Je les écris dans Autre** — « E-mail, téléphone, ville ou adresse. » · **Mets des coordonnées provisoires** — « Marquées "à compléter" ; à remplacer avant toute mise en ligne. » |

Si l'utilisateur donne l'adresse de son site actuel : le lire (texte, services, ton, couleurs, logo) et s'en servir
pour pré-remplir le formulaire 2 et le plan. Ne pas copier sa mise en page.

## Formulaire 2 — parcours « Ma marque » (2 questions)

Avant de l'envoyer, choisir les 3 accents de la question 2 dans `couleurs.md` (§ Marque) selon l'activité.

| # | header | Question | Options |
|---|---|---|---|
| 1 | `Services` | « Tes 4 services principaux, dans l'ordre ? » (ce seront les 4 chapitres du film) | **Je les écris dans Autre** — « Un nom court par service (2 ou 3 mots). » · **Déduis-les de mon activité** — « Je les propose au plan, tu les corriges. » |
| 2 | `Couleurs` | « Les couleurs du site ? » | **Noir et blanc (recommandé)** — « Décor gris basalte, verre fumé neutre, blanc réservé aux boutons. Le plus intemporel. » · puis **3 accents accordés à l'activité**, chacun lié à son ambiance de décor (ex. « Bleu ardoise — ciel couvert bleu acier, accent #8fb3d9 sur les numéros et la barre de progression »). |

## Formulaire 3 — parcours « Ma marque » (2 questions, le logo en dernier)

| # | header | Question | Options |
|---|---|---|---|
| 1 | `Inspiration` | « Un site ou une image dont tu aimes le style ? » (sans inspiration, le style par défaut ; avec, elle décide du thème, sombre ou clair, et ajuste le design dans les limites de `direction-artistique.md` § 3) | **Non, fais-moi confiance (recommandé)** — « Je compose un style épuré et premium, sombre par défaut. » · **Oui : un lien ou le chemin d'une image dans Autre** — « J'en reprends le registre (thème, typo, formes, rythme) et un élément signature, sans copier sa page ; le film, lui, ne change pas. » · **Oui, une image que je dépose** — « Dépose-la dans le chat après ce formulaire, avec ton fichier. » |
| 2 | `Logo` | « Ton logo ? » | **Je dépose le fichier dans le chat** — « SVG idéal ; PNG, JPG ou PDF conviennent : je le redessine au trait. » · **Je donne son chemin dans Autre** — « Chemin du fichier sur ton ordinateur. » · **Je n'en ai pas** — « Je dessine un symbole géométrique simple à partir de ton initiale, que tu valides au plan. » |

Logo ou photos **collés dans le chat sans fichier** (fréquent) : chercher les captures récentes du Bureau et du dossier
Téléchargements (mêmes dimensions en pixels que les images reçues), les copier dans `sources/ref/` ; sinon demander le
chemin en une ligne. Logo détaillé ou très fin (texte
dans le symbole, dégradés, traits de moins de 2 % de sa largeur) : le dire au plan et proposer de travailler sur le
symbole seul ou sur l'initiale.

## Formulaire 2 — parcours « Un produit » (3 questions)

Avant de l'envoyer, choisir les 3 accents de la question 3 dans `couleurs.md` (§ Produit) selon le produit.

| # | header | Question | Options |
|---|---|---|---|
| 1 | `Produit` | « Quel produit présenter, et son nom s'il diffère de la marque ? » | **Je l'écris dans Autre** — « Ex. « Modèle X, enceinte portable 360° ». Modèle, version et couleur exacts si c'est un produit réel. » · **Invente-le pour moi** — « Donne juste la catégorie dans Autre (montre, enceinte, vélo…) : je dessine un produit original. » |
| 2 | `Points forts` | « Ses 3 à 5 points forts, dans l'ordre ? » (ce seront les chapitres du film) | **Je les écris dans Autre** — « Ex. "son 360°, anse repliable, 24 h d'autonomie". Avec les chiffres si tu les as. » · **Déduis-les du produit** — « Je les propose au plan, chiffres marqués "à confirmer". » |
| 3 | `Couleurs` | « Les couleurs du site ? » | **Noir et blanc (recommandé)** — « Studio noir, texte blanc, aucune couleur : le produit seul porte la couleur. » · puis **3 accents tirés du produit** (une vraie lumière ou une vraie matière : « Rouge feu arrière — #ff3b3b, repris par le feu arrière allumé dans le film »). |

## Formulaire 3 — parcours « Un produit » (2 questions, les images en dernier)

| # | header | Question | Options |
|---|---|---|---|
| 1 | `Inspiration` | « Un site ou une image dont tu aimes le style ? » (sans inspiration, le style par défaut ; avec, elle décide du thème, sombre ou clair, et ajuste le design dans les limites de `direction-artistique.md` § 3) | **Non, fais-moi confiance (recommandé)** — « Je compose un style épuré et premium, sombre par défaut. » · **Oui : un lien ou le chemin d'une image dans Autre** — « J'en reprends le registre (thème, typo, formes, rythme) et un élément signature, sans copier sa page ; le film, lui, ne change pas. » · **Oui, une image que je dépose** — « Dépose-la dans le chat après ce formulaire, avec ton fichier. » |
| 2 | `Images` | « As-tu des images de référence du produit ? » | **Je dépose des photos dans le chat** — « 3 à 6 angles nets, fond simple si possible : face, profil, arrière, dessus, détails. » · **Je donne un dossier ou des liens dans Autre** — « Fiche produit, dossier de photos, rendus 3D. » · **Non, invente son design** — « Je fixe sa forme dans une maquette 3D que tu valides : il sera identique sur toutes les images. » |

Produit réel : vérifier son identité exacte (marque, modèle, version, couleur) avant toute image. La marque réelle
d'un tiers (pas celle de la personne) reste en local, **maquette non officielle** : aucun logo ni texte de marque
dans les images, mention « maquette non officielle » sur la page, rien en ligne.

Produit inventé, ou marque à nommer : proposer au plan 3 noms vérifiés (recherche web : aucune marque ou produit du
même nom dans la catégorie, domaine `.com` libre ou sans activité, aucun nom de gamme d'un fabricant existant). Noter dans `NOTES.md` les noms écartés et pourquoi.

## Un formulaire de plus ? Seulement si nécessaire

Seulement si une réponse change le plan en profondeur et ne peut pas être devinée : par exemple, produit à pièces
mobiles (« Montrer le mécanisme qui se déploie dans le film ? »), plusieurs versions du produit (« Comparer 2 versions ? »),
vente directe ou demande d'essai (« Bouton Acheter ou Réserver un essai ? »). 1 à 3 questions, mêmes règles, posées
**avant** le formulaire qui contient le logo ou les images (qui reste toujours le dernier).

## Après les formulaires : écrire `brief.md`

À la racine du projet, puis passer directement à l'étape 2 (le plan). Modèle :

```markdown
# Brief — <nom>
Parcours : marque | produit (réel | inventé)
Marque : <nom> · Produit : <nom, catégorie> (si produit)
Activité : <2-3 phrases réécrites, factuelles>
Pour qui : <clientèle> · Où : <ville / zone>
Chapitres du film (dans l'ordre) : 1. … 2. … 3. … 4. …
Couleurs : noir et blanc | accent <nom> <hex> (ambiance <nom> | écho : <lumière/matière du produit>)
Thème (déduit de l'inspiration, sombre par défaut) : produit sombre | clair ; marque : page sombre | claire après le film
Logo / images : <chemins dans sources/ref/> | à inventer
Inspiration : <lien> → élément signature retenu : <…> · repris : <…> · gardé par défaut : <…> (aucune : style par défaut)
Contact : <e-mail · téléphone · ville> (provisoire : oui/non)
À confirmer : <chiffres, prix, noms, coordonnées inventés>
```
