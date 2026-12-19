# Gabarits

Code seulement (aucune photo, aucune vidéo : elles sont fabriquées pour chaque projet).

| Dossier | Pour qui | Page par défaut | Thèmes |
|---|---|---|---|
| `marque/` | une entreprise qui a un logo : le symbole en verre fumé 3D tourne au-dessus d'un décor, film en 5 chapitres | `index.html` (variante : `variante-agence.html`) | sombre ; option `data-page="claire"` (page claire après le film) |
| `produit/` | un objet : révélation en studio, gros plans, départ vers la caméra ou recul, Sur le terrain, chiffres, Filmé avec, finitions, comparer, achat | `index.html` (départ de véhicule à brancher : `variantes/depart-vehicule.md`) | sombre ; option `data-theme="clair"` (tout le site, film compris) |
| `produit-vehicule/` | un véhicule ou un produit qu'on vient essayer : départ vers le haut, Sur la route, Intérieur, Versions, Essai | `index.html` | sombre ; option `data-theme="clair"` (tout le site, film compris) |

**Contenu des pages des trois gabarits : des textes provisoires neutres**, aucune entreprise ni aucun produit,
même fictif. Chaque texte dit quoi écrire et garde une longueur réaliste pour que la mise en page reste juste
(« Titre du service 1 / sur deux lignes courtes. », « Une phrase qui dit ce que le client obtient. », « Service 1 »,
« Question fréquente n° 1 ? », chiffres « 00 » ou « 0,0 » avec une unité générique, « Marque », « Produit »,
`contact@exemple.fr`). Les formulaires ne simulent rien : envoi réel si le `<form>` porte `data-envoi`, sinon
e-mail prérempli dans la messagerie de l'internaute vers `data-email` (détail dans chaque `README.md`). Le logo du gabarit marque est un symbole provisoire (disque coupé en deux) et le logotype
« MARQUE ». Tout est à remplacer pour le client : chaque `README.md` liste les zones de texte, les médias à produire
et l'outil de `scripts/` qui produit chacun, et ce qui peut rester tel quel.

Les sections des gabarits produit sont délimitées par les mêmes repères (`SECTION nom : début` / `SECTION nom : fin`)
dans le HTML, le CSS et le JS, pour être transplantées d'un gabarit produit à l'autre (tableau des dépendances dans
chaque `README.md`).

Pour démarrer un projet : copier le dossier du gabarit à la racine du projet, puis copier les outils de `scripts/`
dans `tools/` (voir `scripts/README.md`).
