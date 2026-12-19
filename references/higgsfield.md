# Higgsfield : appels exacts, prix, budgets et pièges

Modèles, durées, prises et plafonds : tableau « Décisions de production » de `SKILL.md` (la seule source ; ce fichier
dit comment appeler, combien ça coûte et ce qui fait perdre des crédits).

## 1. Règles qui coûtent des crédits si on les oublie
- **Vidéo : Kling 4.0 uniquement** (`kling4_0`). Jamais Kling 3.0 (il fait morpher les détails, par exemple une petite ouverture qui devient une autre pièce),
  jamais Seedance, jamais `auto`, même moins cher.
- **Ne jamais générer depuis un devis** (`params: {ref: "quote:…"}`, `quote_ref`) : un devis `kling4_0` 2 × 6 s
  (45 crédits) peut être résolu en `auto` → Seedance 2.5, 1 prise, 96 crédits. Toujours passer `model`, `duration`,
  `count`, `medias` explicitement, et **vérifier `model` dans la réponse** de chaque job. L'estimateur sert seulement à
  confirmer un prix.
- **Aucune vidéo sans l'accord explicite de l'utilisateur**, coût annoncé avant, en deux options chiffrées (ex.
  « formule complète, 2 prises sur les mouvements : 210 crédits ; formule essentielle, 1 prise : 120 »). Une réponse
  comme « formule complète (210) » vaut accord pour ce montant, jamais plus (seule exception, annoncée à la validation 1 : jusqu'à 10 crédits pour refaire une image dont la mesure échoue ; jamais de dépassement sur la vidéo).
- **Le journal `transactions` est partagé** par toutes les sessions du compte : ne compter que ses propres job ids et
  tenir son propre journal dans `NOTES.md` (job, quoi, modèle, crédits). Lire le solde avant et après.
- Prises enchaînées (image de début = dernière image d'une autre prise) : Kling réinvente ce qui est hors cadre et
  redessine la première image (≈ 2 px de décalage) → on ne chaîne pas ; chaque plan part d'images clés exactes.

## 2. Appels
Envoi d'une image locale : `media_upload` (`files: [{filename, content_type: "image/jpeg"}]`) → `curl -X PUT -H
"Content-Type: image/jpeg" --data-binary @fichier "<upload_url>"` → `media_confirm` (`type: "image"`, `media_id`).

| Étape | Outil | Paramètres |
|---|---|---|
| Images du studio d'un **produit** (maîtresse, vues, départ, finitions) | `generate_image` | `model: nano_banana_3, resolution: 4k, aspect_ratio: 16:9, thinking_level: high, count: 1, medias: [{role: image_references, value: <guide 3D>}, {role: image_references, value: <maîtresse>}, …]` (jusqu'à 14 références ; rôle `mask` pour une retouche localisée, blanc = modifié, à annoncer) |
| Photos de mise en situation (produit) | `generate_image` | `model: gpt_image_2_6, quality: high, resolution: 2k, aspect_ratio: 16:9`, références = maîtresse recadrée + une vue |
| Décor, images clés, ambiances (**marque**) | `generate_image` | `model: gpt_image_2_6, quality: high, resolution: 4k, aspect_ratio: 16:9, count: 1, medias: [{role: image_references, value: <media_id>}]` (sans `medias` pour le décor ; deux références pour une déclinaison) |
| Images des étapes, photos de projets (marque) | `generate_image` | idem en `resolution: 2k`, référence = image clé A pour les étapes |
| Agrandir un recadrage | `upscale_image` | `image_id: <media_id du recadrage>, width, height (taille du recadrage), resolution: 4k` (bytedance) |
| Plan vidéo | `generate_video` | `model: kling4_0, mode: image-to-video, resolution: 1080p, aspect_ratio: 16:9, duration: 5|6|8, count: 1|2, medias: [{role: start_image, value}, {role: end_image, value}]` |
| Confirmer un prix | `estimate_image_cost`, `estimate_video_cost` | mêmes paramètres que l'appel réel ; la réponse ne sert jamais à générer |
| Suivi | `jobs_wait` | `jobs: [{index, job_id}], timeout_seconds: 15` → `result_url` à télécharger avec `curl -s -o` |

Images envoyées à Kling : 2560×1440 JPEG 95 (`kling_in.py`), mêmes fichiers d'un plan à l'autre.

## 3. Grille de prix
**`scripts/prix.json` fait foi** (vérifiée avec l'estimateur Higgsfield le 2026-12-15) ; ce tableau la reprend. Le prix
exact est confirmé par l'estimateur avant la validation 2 ; s'il a changé, corriger `prix.json`, puis refaire le devis.

| Modèle | Réglage | Crédits (1 image ou 1 prise) |
|---|---|---|
| `nano_banana_3` | 4k | 2 |
| `nano_banana_3` | 2k | 0,75 |
| `gpt_image_2_6`, quality high | 4k | 3,25 |
| `gpt_image_2_6`, quality high | 2k | 2 |
| `upscale_image` (agrandissement) | 4k | 2 |
| `kling4_0`, 1080p, 16:9 | 5 s | 18,75 |
| `kling4_0`, 1080p, 16:9 | 6 s | 22,5 |
| `kling4_0`, 1080p, 16:9 | 8 s | 30 |

Le devis d'un projet se calcule, il ne s'écrit pas à la main : `work/plan-devis.json` (une ligne par lot d'images, une
ligne par plan du film) puis `python3 tools/devis.py work/plan-devis.json --md` (tableau par poste, total, et total
de la formule essentielle). Exemples : `scripts/exemple-devis-marque.json`, `scripts/exemple-devis-produit.json`.

## 4. Budgets de référence (calculés avec la grille du § 3)

### Site de marque — `exemple-devis-marque.json`
| Poste | Détail | Crédits |
|---|---|---|
| Images du film | décor 4k (3,25) + 6 images clés 4k (19,50) + 3 agrandissements (6) | 28,75 |
| Ambiances | 4 recolorations de l'image clé A, 4k (si un accent est choisi) | 13 |
| Images de section | 3 sculptures abstraites + 6 photos de campagne, 2k | 18 |
| Film | P1 8 s × 1 prise (30) + P2 à P5 6 s × 2 prises (4 × 45) | 210 |
| **Total, formule complète** | | **269,75** |
| Total, formule essentielle | film en 1 prise par plan : 30 + 4 × 22,5 = 120 | 179,75 |
Les 2ᵉ prises servent environ une fois sur quatre (elles évitent par exemple une montagne peu crédible dessinée dans le
verre). Sans accent (pas d'ambiances) : 256,75 (166,75 en formule essentielle). Avec des allers-retours de direction
(ambiances et images de section refaites plusieurs fois), compter jusqu'à ≈ 380 crédits, à redemander au-delà des
plafonds. Film entier en ambiance couleur : images ≈ 44 (essais compris), images de section 18, film 210 : ≈ 272
(≈ 182 en formule essentielle). Autre univers que la signature éprouvée : + 3,25 pour l'image clé d'essai.

### Produit inventé, film en 7 plans — `exemple-devis-produit.json`
| Poste | Détail | Crédits |
|---|---|---|
| Images clés studio | maîtresse + 6 vues, 2 essais chacune : 14 images Nano Banana 3 4k (2 l'image) | 28 |
| Finitions | 1 vue + 2 recolorations, Nano Banana 3 4k | 6 |
| Photos de vie + images « prises par le produit » | 8 + 4 images GPT Image 2.6 2k (2 l'image) | 24 |
| Film | 7 plans × 2 prises Kling 4.0 1080p 5 s (18,75 la prise) | 262,50 |
| Reprise | un plan à pièces fines (qui se déploient), 2 prises | 37,50 |
| **Total, formule complète** | | **358** |
| Total, formule essentielle | 8 plans × 1 prise (150) | 208 |
0 crédit : maquette 3D, guides et masques, départ dans le noir, effacement des sources de lumière, calques de fin, pièces
tournantes découpées, montage, carte de vitesse, animations, tests. Une vue qui dérive refaite en GPT Image 2.6 high 4k :
3,25 l'image.

### Produit réel
- **Objet posé, film en 5 plans** (4 en mouvement × 2 prises, 1 plan à caméra fixe × 1 prise) : images clés 20
  (8 images Nano Banana 3 4k, essais compris, + 2 agrandissements de gros plans), film 168,75, photos de vie 24 :
  **212,75 crédits** (formule essentielle : 137,75).
- **Véhicule, film en 4 plans** (gabarit `produit-vehicule`) : 18 images studio Nano Banana 3 4k (36), film
  4 × 2 prises × 18,75 (150), 8 photos de vie GPT Image 2.6 2k (16) : **202 crédits** (formule essentielle : 127).

Dans les messages à l'utilisateur : donner les crédits dépensés et le total, sans parler de plafond s'il n'en a pas fixé.

## 5. Le devis à la validation 2
1. Écrire `work/plan-devis.json` avec ce qui reste à générer (le film, et les images pas encore faites).
2. `python3 tools/devis.py work/plan-devis.json --md`.
3. Confirmer chaque prix avec l'estimateur (`estimate_video_cost`, `estimate_image_cost`, mêmes paramètres que l'appel
   réel). Écart avec `prix.json` : corriger `prix.json`, relancer le devis, le dire.
4. Présenter les deux options chiffrées (formule complète recommandée, formule essentielle avec son risque) avec la
   planche des images clés. Attendre la réponse qui nomme le montant.

## 6. Mode « génération manuelle » (sans connecteur Higgsfield)
Quand le connecteur n'est pas disponible dans Claude, tout le reste du skill ne change pas : mêmes validations, mêmes
références et prompts, mêmes mesures, même montage. Seul l'appel au générateur passe par la personne.

1. **Le skill écrit `work/a-generer.md`**, une entrée par image ou par vidéo, dans l'ordre de fabrication, et la montre
   à la personne. Modèle d'une entrée :
   ```markdown
   ## K3 — vue de profil (image clé du plan 3)
   - Modèle : Nano Banana 3 · résolution 4k · format 16:9 · réflexion : élevée · 2 essais
   - Références à joindre, dans cet ordre : work/previz/K3_guide.png, sources/keyframes/final/K1.png
   - Prompt (à copier tel quel) :
     > The same … now seen from …
   - Fichiers attendus : sources/keyframes/K3-a.png, sources/keyframes/K3-b.png
   - Coût indicatif (prix.json) : 2 × 2 = 4 crédits
   ```
   Vidéo : modèle Kling 4.0, image-to-video, 1080p, 16:9, durée, nombre de prises, image de début et image de fin
   (chemins de `work/kling-in/`), prompt, fichiers attendus `sources/video/raw/P3-1.mp4`, `P3-2.mp4`… Agrandissement :
   fichier source, résolution 4k, fichier attendu `sources/keyframes/final/X2-up.png`.
2. **La personne génère** avec son propre compte (mêmes modèles, mêmes réglages), télécharge les résultats et les
   dépose aux chemins indiqués. Elle dit quel modèle a réellement servi s'il diffère : une image ou une vidéo d'un
   autre modèle est signalée, mesurée, et n'est gardée qu'avec son accord.
3. **Le skill vérifie** la présence, le format et la taille de chaque fichier (`ls`, dimensions), coche l'entrée dans
   `work/a-generer.md`, puis enchaîne mesures et montage comme d'habitude. Une image dont la mesure échoue repart dans
   `work/a-generer.md` avec la correction à apporter.
4. Validations inchangées : rien à générer avant la validation 1 ; aucune vidéo listée avant l'accord de la
   validation 2 (le devis est en crédits du compte de la personne, indicatif). Le journal des crédits de `NOTES.md`
   note ce que la personne déclare avoir dépensé.
