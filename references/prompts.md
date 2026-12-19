# Exemples de prompts (à adapter)

Les passages entre `[crochets]` sont à remplacer pour le nouveau client ; tout le reste s'emploie tel quel.
Les prompts sont en anglais (meilleur suivi par GPT Image et Kling). Paramètres d'appel : `higgsfield.md`.

# Partie A — Marque (logo en verre)

## 1. Décor maître (GPT Image 2.6, high, 4k, 16:9, aucune référence) — 3,25 crédits
```
Ultra-realistic cinematic landscape photograph, 16:9, for the opening shot of a film. A dark mountain summit at dusk under a heavy overcast sky, seen from slightly below the summit level. The lower 32% of the frame is a jagged black basalt ridge: dark wet volcanic stone with fine crisp texture, angular fractured slabs, a few thin patches of old frost in the cracks, low mist drifting between the rocks. In the bottom center the ridge rises into a modest rocky peak; left and right the ridge falls away into a misty valley. The upper 68% of the frame is a vast, calm, layered overcast sky: dense neutral to cool grey clouds, darker at the top of the frame, a soft paler grey band near the horizon behind the peak, no sun disk, no dramatic rays. The center of the sky above the peak is clean and empty (an object will be composited there later). Color palette strictly neutral and cold: charcoal, graphite, cool greys; the deepest shadows carry only a faint cold slate tint. No warm tones, no beige, no orange, no purple. Shot on ARRI Alexa 35, 35mm lens, f/8, deep focus, natural low-contrast exposure that keeps detail in the rocks, fine film grain, physically plausible light. No people, no animals, no buildings, no text, no logo, no watermark.
```
C'est l'ambiance de base. Pour une autre ambiance dès le départ : garder la structure
(tiers bas = relief, deux tiers haut = ciel, centre du ciel vide, aucune personne) et changer le décor et la palette.

## 2. Images clés A, B, C, G, D, E (GPT Image 2.6, high, 4k, 16:9, référence = `work/render/compX.jpg`) — 3,25 chacune
```
Photorealistic re-render of the reference image, as a frame from a high-end cinematic brand film. Keep the camera, framing, mountain, mist and sky exactly as in the reference. The floating object must keep its EXACT geometry from the reference: identical silhouette, identical proportions, identical position, size and orientation in the frame, identical extrusion depth, identical straight and rounded edges. Do not redesign, simplify or stylize its shape in any way. Turn the flat CG object into a real, physical object: a hollow sculpture made of dark smoked glass panels (deep neutral grey-black tint, semi-transparent, thick 8 mm glass) joined along every edge by thin polished silver aluminium trims; the inner walls and inner edges are visible through the front glass, slightly darker; the upward-facing glass reflects the overcast sky as soft neutral white gradients; crisp, thin specular highlights run along the edges, pure neutral white, never colored; subtle refraction of the clouds through the glass. It hovers perfectly still above the rocky summit, casting no shadow. Lighting is the same soft overcast daylight as the landscape. Strictly neutral and cool grey palette, no warm tones, no blue or purple glow on the object. Shot on ARRI Alexa 35, 35mm lens, f/8, deep focus, natural contrast, fine film grain. No text, no extra objects, no people.
```

## 3. Film Kling 4.0 (kling4_0, image-to-video, 1080p, 16:9, start_image + end_image)
Base ajoutée à la fin de **chaque** prompt :
```
The object is a rigid hollow sculpture of dark smoked glass panels with thin polished silver edge trims, shaped exactly like in the start and end frames. It never deforms, bends, melts or changes thickness; no parts appear or disappear. Realistic glass reflections, neutral cool grey palette, soft overcast daylight, fine film grain, cinematic, photorealistic. No text, no people.
```
1. **P1 A → B, 8 s, count 1 (30 cr.)**
   `Locked-off camera, no camera movement. The glass sculpture floats motionless in mid-air above the dark rocky mountain summit and slowly rotates on itself around its own tilted vertical axis, about 15 degrees in total, at a perfectly constant slow speed. Low mist drifts slowly between the rocks, clouds move very slowly.`
2. **P2 B → C2, 6 s, count 2 (45 cr.)**
   `The camera performs a slow, smooth dolly-in towards [the upper right end of the top bar] of the glass sculpture, while the sculpture keeps rotating slowly in the same direction. Continuous motion, no cut. Background clouds slightly softer as the camera gets closer.`
3. **P3 C2 → G2, 6 s, count 2 (45 cr.)**
   `Close-up. The camera glides slowly from right to left along [the top bar] of the glass sculpture, following its silver edges, until it frames [the large rounded outer corner], while the sculpture keeps rotating slowly in the same direction. Continuous motion, no cut.`
4. **P4 G2 → D2, 6 s, count 2 (45 cr.)**
   `Close-up. The camera glides slowly downwards along [the slanted glass stem] of the sculpture to [the point where the two glass pieces touch at a single corner], while the sculpture keeps rotating slowly in the same direction. Continuous motion, no cut.`
5. **P5 D2 → E, 6 s, count 2 (45 cr.)**
   `The camera slowly pulls back from the close-up to reveal the whole glass sculpture floating above the dark rocky mountain summit, while it keeps rotating slowly in the same direction. Continuous motion, no cut. Low mist drifts between the rocks.`
Les détails entre crochets sont des exemples (logo fait de barres et d'arrondis). Décrire les détails du logo avec des
mots physiques (barre, arrondi, fût, coin, extrémité), jamais « the letter F ».

## 4. Images des 3 étapes de la méthode (GPT Image 2.6, high, **2k**, 16:9, référence = image clé A) — 2 chacune
Début commun :
```
New cinematic photograph in the exact same world as the reference image: same dark basalt mountain summit with low mist, same heavy overcast neutral grey sky, same soft overcast light, same dark desaturated cool-neutral grading and fine film grain. Do NOT reproduce the letter-shaped object. Instead, [a single new / a new] abstract sculpture floats above the rocky summit, made of the exact same material as the reference object: hollow [box/boxes] of dark smoked glass panels joined by thin polished silver aluminium edge trims, inner walls visible through the glass, soft neutral white reflections of the sky.
```
Film en ambiance couleur : référence = l'image clé A **de l'ambiance**, et le début décrit sa lumière au lieu du ciel gris,
par exemple : `New cinematic photograph in the exact same world as the reference image: same dark rocky mountain summit with soft golden mist, same luminous golden-hour sky, …`
(les images de méthode prennent la couleur du film ; jamais recolorer des images grises en local).

Puis la sculpture de l'étape (exemples pour trois étapes) :
- Comprendre : `The sculpture is a large open square frame of smoked glass, about as deep as it is thick, tilted towards the camera at about 25 degrees, through which a part of the mountain is seen, like a viewfinder used to observe and measure.`
- Construire : `The sculpture is three hollow rectangular glass blocks of the same size, stacked and slightly offset like modules being assembled, the top block hovering a few centimetres above the others as if being placed.`
- Faire grandir : `The sculpture is four hollow glass bars shaped as slanted parallelograms (leaning forward like the strokes of the reference logo), standing side by side in a row and increasing in height from left to right like a rising chart.`
Fin commune :
```
Object centered, filling about 55% of the frame height, sharp, physically plausible. Strictly neutral and cool greys, no colored glow, no warm tones, no text, no people, no logo.
```
Puis `tools/steps_match.py` (exposition calée sur A, dominante neutralisée, recadrage).

## 5. Ambiances (GPT Image 2.6, high, 4k, 16:9, référence = image clé A finale) — 3,25 chacune
Début commun (garde le logo exact, change tout le décor) :
```
Keep the floating glass object EXACTLY as in the reference: identical geometry, silhouette, proportions, extrusion depth, edges, position, size and orientation in the frame, same [dark] smoked glass panels and thin polished silver edge trims. Replace the entire environment around it: [DÉCOR]. Mood: [MOOD]. [COULEUR / REFLETS]. Photorealistic cinematic frame, ARRI Alexa 35, 35mm, f/8, deep focus, fine film grain. No text, no people, no extra objects.
```
**Gamme de référence : 2 ambiances par couleur (bleu, vert, rouge, jaune), FIDÈLES AU FOND DE BASE.** Le décor
ne change pas : même sommet de roche sombre sous le logo, même brume, même cadrage ; seule la couleur de l'atmosphère
change, et le ciel reste un ton moyen nettement plus clair que la roche pour que le verre fumé ressorte (un décor
différent, au ciel plus sombre que le logo, « manque de fidélité avec le gris »). Référence = image clé A finale (le héros de base). Prompt commun :
```
Keep the ENTIRE image composition EXACTLY as in the reference: the same floating glass object (identical geometry, silhouette, proportions, extrusion depth, edges, position, size and orientation, dark smoked glass panels with thin polished silver edge trims), the same dark rocky mountain summit directly below it in the lower third, the same mist, framing, horizon line, camera angle and layout. Keep the same tonal structure: the rock summit stays the darkest element, the overcast sky is a mid-tone clearly lighter than the rock so the dark glass object stands out against it, exactly like the reference. Change only the color atmosphere: [COULEUR]. Photorealistic cinematic frame, ARRI Alexa 35, 35mm, f/8, deep focus, fine film grain. No text, no people, no extra objects.
```
**Les 4 ambiances de référence** (+ la base grise), texte de [COULEUR] — à proposer en premier :
- Ardoise bleue (20) : `the overcast cloud cover becomes a muted steel-blue and slate-blue at blue hour, the mist around the summit is cool blue-grey, the rock stays near-black with a faint cold blue cast; the glass subtly reflects the blue sky, its edges stay silver-white.`
- Sauge (22) : `the overcast cloud cover becomes a muted dark sage and green-grey, the mist around the summit is green-grey, the rock stays near-black with a faint green cast; the glass subtly reflects the green sky, its edges stay silver-white.`
- Crépuscule rouge (25) : `a dramatic dusk, a deep crimson and oxblood light glowing low on the horizon behind the summit and lighting the underside of the clouds red, the upper sky a lighter red-grey, red haze in the valleys, the rock near-black; no orange, no brown; the glass shows a faint red reflection on its lower faces, edges silver-white.`
- Dernière lumière (27) : `last light, a deep golden-yellow glow low on the horizon behind the summit, amber light on the underside of the clouds, the upper sky a lighter golden-grey, golden mist in the valleys, the rock near-black; deep saturated gold, not beige, not brown, not sepia; the glass shows a faint golden reflection, edges silver-white.`
Variante « ciel couvert teinté » pour le bleu et le vert, « lumière basse colorée derrière le sommet » pour le rouge et
le jaune. La phrase finale sur le verre garde des arêtes blanches ; le verre est ensuite assombri localement
(`verre_noir.py`).
Variantes de réserve (même structure) : Heure bleue (ciel indigo et cobalt plus pâle à l'horizon), Brume
émeraude (brouillard émeraude montant des vallées), Pourpre voilé (ciel couvert cramoisi poudré ; no orange, no
brown), Ciel ambré (couvert ocre doré ; not beige, not brown, not sepia).
Contrôles : `tools/fidelite.py` (logo ≥ 98 % à ≤ 2 px), `tools/ciel_roche.py` (ciel / roche 1,9 à 2,8, ciel autour du
logo plus clair que le logo). Image trop claire (ciel > 85, ou qui tire vers le sable) : `tools/niveau_base.py masque
entree sortie 75` (teintes conservées), sans régénérer.

À ne pas faire : toute ambiance claire (aube, été alpin, coucher de soleil, lagon, lavande, rose alpin :
« pas de clair, enlève toutes les claires ») et tout décor sombre différent du sommet de base (fjord, aurore, volcan,
canyon, glacier : ciel plus sombre que le logo, « manquent de fidélité avec le gris »).

## 6. Images de section de la page studio (GPT Image 2.6, high, 2k) — 2 chacune

### Méthode : sculptures abstraites (16:9, référence = image clé A), puis `tools/steps_match.py`
Début commun : celui du §4 (« New cinematic photograph in the exact same world as the reference image… made of the exact
same material as the reference object: hollow volumes of dark smoked glass panels joined by thin polished silver
aluminium edge trims… »). Sculptures validées :
- Écrire : `The sculpture is five thin rectangular glass slabs standing upright in a staggered diagonal row, evenly spaced, each one slightly taller and rotated a few degrees more than the previous one, like a sequence receding in depth.`
- Tourner : `The sculpture is three thick concentric glass rings of decreasing size, nested inside each other, each tilted at a slightly different angle so they open in depth towards the camera, with a square glass frame floating at their center.`
- Finir : `The sculpture is a large circular loop made of eight curved glass segments with square cross-sections, seven of them joined into an almost closed ring and the eighth floating just outside the gap, about to slide into place and complete the circle; the ring is tilted about 30 degrees towards the camera.`
Toujours ajouter : `Purely abstract and geometric, it must not look like any recognizable object.` + la fin commune du §4.
À éviter (« trop figuratif ») : des objets du métier (storyboard, caméra de cinéma, bobine de film) faits du même verre.

### Projets : photos de campagne de luxe en lumière naturelle (sans référence ; 1:1 pour la grande case, 16:9 pour
les larges, 4:3 sinon)
Les 6 prompts validés (adapter le sujet au métier du client, garder la mise en scène) :
- Parfum (1:1) : `Art-directed luxury perfume campaign photograph: a heavy clear glass perfume bottle with a sculpted black cap placed on top of a precise stack of two polished grey marble blocks and one brushed steel slab, inside a minimalist modernist concrete interior, soft directional daylight from a tall window on the left casting a long clean shadow, generous negative space, impeccable styling. Photographed by a top fashion still-life photographer on a Hasselblad H6D, 100mm lens, f/8, natural exposure, true-to-life muted cool colours, refined and calm, subtle grain, photographic, not CGI, no dramatic effects. No text, no label, no logo, no people.`
- Automobile (16:9) : `Art-directed luxury automotive campaign photograph: a sleek dark graphite grand tourer coupe parked in front of a minimalist modernist concrete villa with large floor-to-ceiling glass walls, on a light grey stone forecourt, soft overcast daylight, clean reflections of the architecture on the bodywork, symmetrical architectural composition with generous negative space, impeccable and calm. Photographed by a top automotive photographer on a Phase One camera, 50mm lens, f/8, natural exposure, true-to-life muted cool colours, subtle grain, photographic, not CGI, no light trails, no dramatic effects. No badge, no logo, no license plate text, no people.`
- Horlogerie (4:3) : `Art-directed fine watchmaking campaign still life: a steel chronograph wristwatch with a black dial standing upright on a small polished dark grey granite plinth, against a smooth mid-grey seamless background, one large soft light from the side drawing a single clean highlight along the polished case, crisp detail on the dial and bracelet, precise centered composition with negative space. Photographed by a top luxury still-life photographer on a Hasselblad H6D, 120mm macro lens, f/11, natural exposure, true-to-life muted cool colours, subtle grain, photographic, not CGI, no dramatic effects, no black background. No brand name, no logo, no text on the dial, no people.`
- Maroquinerie (4:3) : `Art-directed luxury leather goods campaign photograph: a structured black leather handbag with a polished steel clasp displayed alone on a sculpted grey stone plinth in the middle of a vast minimalist gallery with smooth concrete walls, soft diffuse daylight from a large skylight, gentle shadows, perfectly ordered space with generous negative space, quiet and monumental. Photographed by a top fashion photographer on a Hasselblad H6D, 50mm lens, f/8, natural exposure, true-to-life muted cool colours, subtle grain, photographic, not CGI, no light beams, no dramatic effects. No brand name, no logo, no monogram, no people.`
- Plateau (4:3) : `Behind-the-scenes photograph of a high-end commercial production set: a cinema camera on a dolly with a matte box, facing a single sculptural product display on a white curved cyclorama, a huge square overhead softbox and two large white bounce panels, everything clean, orderly and symmetrical, cables neatly taped, soft even studio light, a premium professional atmosphere. Photographed on a Leica SL2, 35mm lens, f/5.6, natural exposure, true-to-life muted cool colours, subtle grain, photographic, not CGI, no haze, no dramatic effects. No brand names, no logos, no text, no people.`
- Joaillerie (16:9) : `Art-directed high jewelry campaign still life: a fine platinum and diamond necklace draped elegantly over a sculpted form of polished white and grey veined marble, standing on a dark grey stone base, soft directional daylight from the side, crisp precise sparkle on every stone, clean shadows, refined composition with generous negative space on a light grey background. Photographed by a top luxury still-life photographer on a Hasselblad H6D, 120mm macro lens, f/11, natural exposure, true-to-life muted cool colours, subtle grain, photographic, not CGI, no dramatic effects. No brand, no logo, no text, no people.`
Ce qui fonctionne : socle sculpté, marbre, béton moderniste, espace négatif, photographe de luxe nommé, f/8-11, « not
CGI, no dramatic effects ». Grande case : recadrer le sujet pour qu'il l'occupe.
À éviter : le clair-obscur très noir (éclaboussure figée, phares sous la pluie, faisceaux, fonds noirs, « cinematic
low-key lighting ») = « trop sombre, trop IA, pas assez photoréaliste » ; une mise en scène naturelle mais banale
(rebord de fenêtre, col alpin, drap de laine) = « bien en couleurs mais pas assez premium ».

# Partie B — Produit

Images du studio (maîtresse, vues, finitions : tout ce qui précède la vidéo) : **`model: nano_banana_3`**,
`resolution: 4k`, `aspect_ratio: 16:9`, `thinking_level: high` (2 crédits), références en `role: image_references` dans
l'ordre indiqué (la 1re est toujours le rendu guide quand il y en a un). Photos de mise en situation et images « prises
par le produit » : **`model: gpt_image_2_6`**, `quality: high`, `resolution: 2k` (2 crédits). Les prompts ci-dessous ont
été écrits et validés avec GPT Image 2.6 ; ils s'emploient tels quels avec Nano Banana 3 (même principe : géométrie du
guide, matière de la maîtresse) — si une vue dérive, la refaire en GPT Image 2.6 high 4k. Vidéo : `kling4_0`, image-to-video, `1080p`, `duration: 5`, `16:9`,
`start_image` + `end_image`, prises selon le tableau « Décisions de production » de `SKILL.md` (2 par plan en
formule complète), jamais depuis un devis.

Les prompts ci-dessous sont des **modèles à trous** tirés d'un produit inventé validé (un objet rigide avec des pièces
mobiles et des pièces fines). Chaque `[CHAMP]` se remplace par la description du produit, **mot à mot sur chaque
prompt** (mêmes noms de pièces partout) ; tout le reste s'emploie tel quel. Champs communs :
- `[PRODUCT]` : le nom générique du produit en anglais (« portable speaker », « wristwatch », « camera »…) ;
- `[MATERIAL]` : matière et teinte principales (ex. « anodized aluminium, deep graphite grey, fine bead-blasted satin
  finish ») ;
- `[SIGNATURE EDGE]` : l'arête qui porte le détail signature poli (ex. « the top edge of the body ») ;
- `[MOVING PARTS]` / `[THIN PARTS]` : pièces mobiles et pièces fines, avec leur nombre et leur position ;
- `[DETAIL 1]`, `[DETAIL 2]`, `[DETAIL 3]` : les trois gros plans (un point fort chacun) ;
- `[REAR FACE]` : la face arrière et ses détails (ex. « a small round power button and a row of four small white
  lights »).

Leçon : une première maîtresse demandait « two thin vertical strip lights behind the product » ; ces barres
apparaissent dans le fond et doivent ensuite être effacées (`produit_efface_barres.py`). Le modèle ci-dessous écrit
donc « no visible light source in the frame » dès la maîtresse.

## 7. Image maîtresse d'un produit inventé (déployé, trois-quarts avant gauche) — 1 référence : le rendu guide de la maquette

```text
Photorealistic re-render of the reference image as a high-end studio product photograph of a premium [PRODUCT], for the launch film of the product (premium hardware photography). Keep the camera position, framing, perspective and composition EXACTLY as in the reference. The [PRODUCT] must keep its EXACT geometry from the reference: identical silhouette, proportions, position, size and orientation in the frame; [PART LIST: the same N … at the same angles, the same N … in the same positions (N in total), the same body shape, the same small parts]. Do not add, remove, move or redesign any part. Materials: [MAIN PARTS] in [MATERIAL]; a thin diamond-cut polished chamfer runs all around [SIGNATURE EDGE] and catches the light as one crisp bright silver line; the same thin polished ring appears on [REPEATED DETAILS]. [SIGNATURE DETAIL, e.g. a band of glossy black glass framed by two thin polished lines]. [SECONDARY MATERIALS, e.g. thin parts in matte black composite]. Studio: pure black infinite studio, one large soft overhead light box, no visible light source in the frame, precise rim highlights on the edges; glossy black floor with a soft, dim mirror reflection of the [PRODUCT] that fades into black; everything else falls off into pure black. Strictly neutral colour, no warm tones, no beige, no coloured glow. Medium-format camera, 100 mm lens, f/11, deep focus, razor sharp, fine metal micro-texture, real photograph, no CGI look. No text, no logo, no lettering, no people, no extra objects.
```
À remplacer : `[PART LIST]` = la liste des comptages fixée à la validation 1, pièce par pièce ; `[REPEATED DETAILS]` =
les endroits où le détail signature se répète (charnières, bagues, commandes).

## 8. Vue type avec trois références (gros plan)
Références : 1re = rendu 3D guide de la maquette (géométrie et caméra exactes) ; 2e = image maîtresse retenue (matière, studio) ;
3e = recadrage de la maîtresse sur le détail du gros plan. Les vues K4 et K5 suivent le même schéma ; K1, K6, K7 et la vue
des finitions n'ont que les deux premières références.

```text
Real studio macro product photograph. Use the FIRST reference image (a 3D render) as the exact geometry and camera: keep its camera position, framing, perspective and composition EXACTLY, and every part's exact silhouette, proportions, position, size and orientation in the frame. Do not add, remove, move or redesign any part. It is a close-up of [DETAIL 1] of the [PRODUCT], seen from [ANGLE, e.g. the front-left and slightly low]: [WHAT IS IN THE CENTRE OF THE FRAME], [WHAT IS ON EACH SIDE], [WHAT IS AROUND]. The [PRODUCT] is exactly the product of the SECOND reference photograph, and the THIRD reference is a detail crop of that same product: same [DETAIL DESCRIPTION, with the same words as in the master prompt], same polished chamfer on the body. Same studio and light: pure black background with no visible light source, soft overhead light, thin rim highlights, glossy black floor with a dim mirror reflection. Strictly neutral colour, no warm tones, no beige, no coloured glow. 100 mm macro lens, f/11, razor sharp, fine metal micro-texture, real photograph, no CGI look. No text, no logo, no lettering, no people, no extra objects.
```

## 9. Finition recolorée (1 référence : la vue de la teinte principale)

```text
Keep the ENTIRE photograph EXACTLY as in the reference: same [PRODUCT], same [MOVING PARTS] in the same position, same geometry, position, size and orientation, same camera, framing, studio, light, reflections and black floor. Change only the colour of the [MATERIAL NAME, e.g. anodized aluminium] of the [MAIN PARTS]: a natural bright silver aluminium, cool and neutral, fine bead-blasted satin finish. The polished chamfer and rings stay mirror-polished silver, [PARTS THAT KEEP THEIR COLOUR, e.g. the black glass band, the lens and the matte black parts] stay exactly the same. Strictly neutral colour, no warm tones, no beige. Real photograph. No text, no logo.
```

Variante Ardoise (même référence) :

```text
Keep the ENTIRE photograph EXACTLY as in the reference: same [PRODUCT], same [MOVING PARTS] in the same position, same geometry, position, size and orientation, same camera, framing, studio, light, reflections and black floor. Change only the colour of the [MATERIAL NAME] of the [MAIN PARTS]: a deep slate blue-grey anodized aluminium (dark stormy slate, desaturated, close to graphite with a cool blue undertone), fine bead-blasted satin finish. The polished chamfer and rings stay mirror-polished silver, [PARTS THAT KEEP THEIR COLOUR] stay exactly the same. No bright blue, no warm tones, no beige. Real photograph. No text, no logo.
```

## 10. Photo de vie (2k)
Références : 1re = maîtresse recadrée serrée, 2e = une autre vue recadrée (arrière, dessus ou rangé). Les autres scènes :
deux scènes d'usage = maîtresse + vue du dessus ; rangé ou tenu en main = vue rangée en 1re + maîtresse en 2e.

```text
Real candid outdoor photograph, not CGI. The exact [PRODUCT] from the reference images, [STATE AND POSE, e.g. deployed and resting on its small feet] on a flat grey granite boulder on an alpine ridge at sunrise, [READY TO BE USED]. Same design, proportions, colour and details as the references: [SHORT DESCRIPTION WITH THE SAME PART NAMES: body shape and material, polished line around the signature edge, repeated polished rings, signature detail, moving parts, thin parts]. Low camera angle, three-quarter front view, the [PRODUCT] about one third of the frame width, slightly right of centre, in sharp focus. Behind: a valley filled with a sea of clouds, distant peaks lit by warm first light, cool blue shadows, clear light sky. Full-frame mirrorless camera, 35mm lens, natural light only, true-to-life colours, no HDR, no glow, fine film grain, shallow depth of field. No people, no text, no logo, no watermark.
```

## 11. Image « prise par le produit » (2k, aucune référence)
Seulement pour un produit qui capte des images ; le point de vue est celui du produit.

```text
Real photograph taken [POINT OF VIEW AND DISTANCE OF THE PRODUCT, e.g. straight down from 60 metres]: [SUBJECT, e.g. waves breaking over black volcanic basalt rocks, deep teal water, white foam patterns, a few tide pools]. Natural overcast-to-sunny morning light, true-to-life colours, crisp detail, no HDR, no oversaturation, fine grain. No people, no text, no watermark, no sand or beige tones.
```

## 12. Film Kling 4.0 : suffixe de rigidité (à la fin de chaque prompt de plan)

```text
The [PRODUCT] is a rigid product in [MATERIAL] with thin polished silver edges; it never deforms, bends or changes shape; no parts appear or disappear; the [MOVING PARTS] do not move. Pure black studio, glossy black floor with a dim reflection. Photorealistic product film, neutral colour. No text.
```

## 13. Film en 7 plans (modèle), puis la version corrigée du plan où le mécanisme se déploie

**P1 révélation (K0 → K1)**

```text
Locked-off camera, no camera movement at all. The dark studio slowly lights up: first the thin polished silver chamfer around [SIGNATURE EDGE] of the [STORED STATE, e.g. closed] [PRODUCT] catches a soft light, then a large soft overhead light slowly fades in and reveals the [PRODUCT] and its dim reflection on the glossy black floor. The [PRODUCT] is a rigid product in [MATERIAL] with thin polished silver edges; it never moves, deforms, bends or changes shape; no parts appear or disappear; the [MOVING PARTS] do not move. Pure black studio, glossy black floor. Photorealistic product film, neutral colour, smooth gradual light. No text.
```

**P2 mécanisme qui se déploie, première version (K1 → K2) — à ne pas reprendre : les pièces fines se dressent**

```text
The [STORED STATE] [PRODUCT] [MECHANISM, e.g. opens out] on the glossy black floor: [MOVING PARTS A] swing [DIRECTION] on their hinges, [MOVING PARTS B] swing [DIRECTION], then [THIN PARTS] swing open into position, exactly as in the end frame. At the same time the camera slowly dollies back. The body never moves or changes shape; only the [MOVING PARTS] rotate around their hinges, rigid and mechanical, precise and smooth. [MATERIAL] with thin polished silver edges, [THIN PARTS MATERIAL]; no parts appear or disappear, nothing bends or melts. Pure black studio, glossy black floor with a dim reflection. Photorealistic product film, neutral colour. No text.
```

**P3 premier gros plan (K2 → K3)**

```text
The camera glides down and forward toward [DETAIL 1] of the static [PRODUCT], orbiting slightly to face it, ending on a close-up of [CENTRE OF DETAIL 1] exactly as in the end frame. One continuous smooth move at constant speed, no cut. [SUFFIX § 12]
```

**P4 deuxième gros plan (K3 → K4)**

```text
Close-up. The camera rises smoothly from [CENTRE OF DETAIL 1] up to [DETAIL 2] of the static [PRODUCT], and keeps orbiting to the right around [PART] until the end frame. One continuous smooth move at constant speed, no cut. Reflections slide across the polished edges and [GLOSSY SURFACE]. [SUFFIX § 12]
```

**P5 troisième gros plan (K4 → K5)**

```text
The camera glides out along [PART] of the static [PRODUCT], rising slightly and continuing its orbit, until it frames [DETAIL 3] in the foreground, exactly as in the end frame. One continuous smooth move at constant speed, no cut. [SUFFIX § 12]
```

**P6 arrière (K5 → K6)**

```text
The camera orbits around the side of the static [PRODUCT] at constant height, moving from [PART] to the rear three-quarter view, ending on [REAR FACE], exactly as in the end frame. One continuous smooth orbit at constant speed, no cut. Reflections slide along the polished edges. [SUFFIX § 12]
```

**P7 au-dessus (K6 → K7)**

```text
The camera rises in one continuous crane move above the static [PRODUCT], tilting down until it looks straight down at it from directly above, its front pointing to the top of the frame, exactly as in the end frame. Slow start, slow stop, ends perfectly still. [SUFFIX § 12]
```

**P2 mécanisme qui se déploie, version corrigée (à utiliser)**

```text
The camera slowly dollies back while the [STORED STATE] [PRODUCT] [MECHANISM] mechanically on the glossy black floor: [MOVING PARTS A] rotate [DIRECTION] and [MOVING PARTS B] rotate [DIRECTION], each one swinging flat in the horizontal plane around its vertical hinge pin, at a slow even speed. The [THIN PARTS] are rigid and stay perfectly flat and horizontal the whole time, parallel to the floor; at the very end they swing open flat around their axis, like scissors, into the exact positions of the end frame. No [THIN PART] ever tilts, lifts, stands up, flips or spins. The body never moves. [MATERIAL] with thin polished silver edges, [THIN PARTS MATERIAL]; no parts appear or disappear, nothing bends or melts. Pure black studio, glossy black floor with a dim reflection. Photorealistic product film, neutral colour. No text.
```
Leçon : des pièces fines qui s'ouvrent « into position » se dressent et tournoient en vidéo ; il faut décrire le plan
de leur mouvement, l'axe, et interdire chaque écart (« never tilts, lifts, stands up, flips or spins »).

# Partie B bis — Produit réel (exemple : un véhicule)

Images du studio en **Nano Banana 3** (`nano_banana_3`, 4k, 16:9, `thinking_level: high`, 2 crédits ; prompts écrits
pour GPT Image 2.6 high 2k, à reprendre si une vue dérive), photos de vie en **GPT Image 2.6** high 2k. `[PRODUCT]` = nom exact du produit réel (marque, modèle) ;
`[DESIGN]` et les autres champs = la description de son design, avec les mêmes noms de pièces partout. Chaque angle est
une **édition de la maîtresse validée** passée en référence, jamais une génération libre. Marque réelle : maquette non
officielle, aucun logo, aucune plaque, rien en ligne. Champs propres au véhicule : `[BODY MATERIAL]` (ex. « brushed
metal », « gloss paint »), `[FRONT LIGHTS]`, `[REAR LIGHTS]`, `[EDGES]` (les arêtes qui dessinent la silhouette).

## 14. Image maîtresse (référence de style : une capture de studio de référence)
```
A real automotive studio photograph of a [PRODUCT], front three-quarter view from the left, slightly low camera, the whole vehicle in frame and large, filling about 75 percent of the frame width, parked on a glossy black floor. Exact production design of the [PRODUCT]: [DESIGN: body shape and panels, roof line, front lights, windows, pillars, wheel arches and wheels], no badge, no logo, no lettering, no license plate. The reference image is ONLY a style reference for the studio and the light, ignore the car in it: a dark showroom with a back wall of fine vertical reeded panels glowing with two soft luminous blooms, deep black corners, a glossy black floor with long vertical reflections. The vehicle is the brightest thing: soft overhead key light running along the roof line and the body panels, the [BODY MATERIAL] reflecting the studio glow with natural reflections. Shot on a medium-format camera, 80 mm, f/8, true-to-life colors and metal, crisp edges, very subtle grain, no CGI look, no text.
```

## 15. Studio plus sombre (édition de la maîtresse ; c'est elle qui devient la vraie maîtresse)
```
Edit this exact photograph. Keep the [PRODUCT], the camera position, the framing, the lens and every detail of the vehicle exactly as they are, pixel for pixel. Only change the studio lighting around it: the room is much darker and moodier. The vertical reeded metal wall behind becomes almost black, with only a faint soft glow on its ribs behind the vehicle, no bright bloom. The glossy black floor becomes darker, keeping only the crisp mirror reflection of the vehicle and a few faint streaks. The vehicle itself stays brightly and beautifully lit by large soft overhead studio lights, [BODY MATERIAL] with crisp highlights, the [FRONT LIGHTS] glowing white. The view of the wall through the windows matches the darker wall. Real medium-format automotive studio photograph, natural contrast, no text, no logo, no badge.
```
Ne pas assombrir en local avec un masque : le mur vu à travers les vitres reste clair.

## 16. Départ dans le noir (édition, cadrage exact ; vérifier ECC décalage 0)
```
Edit this exact photograph, keeping the same vehicle and the same framing pixel for pixel. The studio lights are switched off: the scene is almost completely black. The [PRODUCT] is a dark silhouette, revealed only by thin cool-white rim highlights grazing its sharp edges: [EDGES, e.g. the roof line, the top edge of the rear, the edges of the hood and the front corner]. The [FRONT LIGHTS] are OFF and dark. The wall is pure black with no glow. The floor is black with only the faint mirrored reflection of the rim highlights. No visible light source, no light tubes, no lamps. Real photograph, natural film grain, no text, no logo, no badge.
```

## 17. Angles de l'orbite (éditions de la maîtresse, un seul sens de rotation)
Profil :
```
The same [PRODUCT] as in the reference photograph, in the same dark studio, now seen in an exact left side profile: the camera has moved around to look perpendicular at the vehicle's left side, at about 1.1 m height, 85 mm lens, no perspective tilt. The vehicle faces right, centered, filling about 80% of the frame width, its tires on the floor in the lower third like in the reference. [PROFILE: the silhouette line from front to rear, windshield and roof line, doors, wheel-arch details, wheels]. Same [BODY MATERIAL] lit by large soft overhead lights, crisp highlights. Almost-black vertical reeded metal wall with a faint soft glow on its ribs, glossy black lacquered floor with a crisp mirror reflection of the vehicle. Real medium-format automotive studio photograph, no text, no logo, no badge, no license plate.
```
Trois-quarts arrière :
```
The same [PRODUCT] as in the reference photograph, in the same dark studio, now seen from the rear three-quarter left: the camera has moved around to the rear-left corner of the vehicle, same height and distance as the reference. The vehicle points away to the right. Show [REAR: rear face, the [REAR LIGHTS], rear details], the left side with [SIDE DETAILS]. The vehicle fills about 80% of the frame width, tires on the floor in the lower third. Same [BODY MATERIAL] lit by large soft overhead lights, crisp highlights. Almost-black vertical reeded metal wall with a faint soft glow on its ribs, glossy black lacquered floor with a crisp mirror reflection. Real medium-format automotive studio photograph, no text, no logo, no badge, no license plate.
```
Vue du dessus (références : trois-quarts arrière + maîtresse) :
```
The same [PRODUCT] as in the reference photographs, in the same dark studio, now photographed from directly above: the camera points straight down, the vehicle is perfectly centered and symmetrical, its front pointing to the top of the frame, its length filling about 86 percent of the frame height. Seen from above: [TOP VIEW: hood, roof and glass, rear, the two side mirrors, the tops of the four tires just visible on each side]. [FRONT LIGHTS AND REAR LIGHTS AS SEEN FROM ABOVE]. Around it, the glossy black studio floor with a few soft long reflections of the overhead lights, deep black towards the edges. The same [BODY MATERIAL] lit by large soft overhead lights, crisp highlights. Real medium-format automotive studio photograph, no text, no logo, no badge, no license plate.
```
Pour détourer proprement une vue : **studio gris clair** « …stands in a bright, seamless light-grey photo studio (cyclorama, color #CFD1D4) with no visible floor line, no wall, no reflection on the floor, only a very soft faint contact shadow right under the tires… » (sur sol noir laqué, le détoureur perd les pneus dans le reflet).

## 18. Film Kling 4.0 (4 plans, 2 prises chacun)
S1 révélation (ne jamais y ajouter « the camera slowly pulls back » : cela donne un dézoom refusé) :
```
Cinematic automotive launch film in a dark studio. It starts in near-total darkness: only thin rim lights trace the sharp edges of the [PRODUCT]. The [FRONT LIGHTS] ignite first, a clean white line, then large soft overhead studio lights fade up slowly and evenly, revealing the [BODY MATERIAL] body from the roof line down, while a faint glow rises on the reeded wall behind. At the same time the camera arcs a few degrees around the vehicle, then settles. The vehicle is static, rigid and never changes shape. Smooth and continuous, no cuts, no morphing, no new objects, no people, no text.
```
S2 maîtresse → profil :
```
Cinematic automotive studio film. The camera glides smoothly around the static [PRODUCT], orbiting at constant height from the front three-quarter view to an exact side profile, keeping the vehicle centered. Reflections of the overhead lights slide across the [BODY MATERIAL] panels, and the mirror reflection on the glossy black floor follows. The vehicle is rigid and never changes shape, the wheels do not turn, nothing else moves. Smooth constant speed, no cuts, no morphing, no new objects, no text.
```
S3 profil → trois-quarts arrière :
```
Cinematic automotive studio film. The camera keeps gliding smoothly around the static [PRODUCT], orbiting at constant height from the exact side profile to the rear three-quarter view, revealing the rear and its [REAR LIGHTS]. Reflections slide over the [BODY MATERIAL] and the glossy black floor. The vehicle is rigid and never changes shape, the wheels do not turn, nothing else moves. Smooth constant speed, no cuts, no morphing, no new objects, no text.
```
S4 arrière → dessus :
```
Cinematic automotive studio film. The camera rises smoothly in one continuous crane move from the rear three-quarter view, up and over the static [PRODUCT], tilting down until it looks straight down from directly above, the vehicle's front pointing to the top of the frame. Reflections glide over the [BODY MATERIAL]; the glossy black floor and its long light reflections come into view. The vehicle is rigid and never changes shape, the wheels do not turn, nothing else moves. Slow start, slow stop, ends perfectly still. No cuts, no morphing, no new objects, no text.
```

## 19. Photos de vie « vraie prise de vue » (extérieurs ; référence : maîtresse pour l'avant, trois-quarts arrière pour l'arrière)
Scène (lumière banale + traces de vie), puis le brief commun :
```
Shot as a real, unretouched photograph on a full-frame mirrorless camera with a prime lens, natural available light only, true-to-life muted colors, realistic exposure with soft natural shadows and some crushed blacks, fine film grain, slight lens vignetting. Not HDR, no oversaturation, no glowing sky, no lens flares, no dramatic CGI look. Looks like a frame from a real automotive magazine shoot. Blank license plate, no text, no logos, no letters, no watermark.
```
Exemples de scènes :
- **Désert** : « driving on an empty two-lane desert highway in Nevada just after sunset, flat even dusk light, light grey-blue sky without dramatic colors, sparse scrub, front three-quarter view from a tracking car at bumper height, slight natural motion blur on the asphalt only, the [FRONT LIGHTS] on ».
- **Ville** (référence : vue arrière) : « parked at night on a wet street in a real European city after rain, ordinary sodium and LED streetlights, a few blurred parked cars and shop windows far behind (no readable signs), the [REAR LIGHTS] reflecting softly in the wet asphalt… 35mm prime at night… visible noise in the shadows… no neon ».
- **Montagne** : « driving slowly up a gravel mountain track in the Alps on an overcast day, flat diffuse light, grey rocks, patches of grass, real mud splashes on the lower body and tyres, distant hills fading in light haze… no dramatic clouds ».
- **Lac** (référence : vue arrière) : « parked on a gravel shore by a calm lake in early morning, soft grey-blue light, light mist on the water, pine trees, [OPENING, e.g. the rear hatch open], a real used camping setup inside (worn duffel bag, a cooler, a folded camp chair), dew on the body… no golden glow… no people ».
Post-traitement : `produit_photos_vie.py` (saturation 0,9, noirs à peine relevés, grain dans les tons moyens).
Ciels orange et bleu dramatiques, HDR, saturation = « filtre IA » : à éviter.

## 20. Intérieur (garder le mood sombre du site : jamais en plein jour)
```
Photorealistic automotive editorial photograph of the interior of a [PRODUCT] seen from the rear seat towards the front at blue hour: [INTERIOR: steering wheel, screen, dashboard, windshield, seats, trim], ambient light low. Outside the windshield: empty desert highway at dusk. Screen shows a dark abstract map with no text. Cinematic, moody, dark low-key tones, subtle cool light, shallow depth of field, 35mm lens. Absolutely no text, no logos, no letters, no watermark anywhere.
```
Même registre pour les gros plans (volant en lumière rasante froide, sièges sous le toit vitré de nuit) : « moody
premium automotive editorial, low-key », jamais « bright daylight ».
