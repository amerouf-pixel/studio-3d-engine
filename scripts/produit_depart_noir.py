# Gabarit produit — image de départ de la révélation, au pixel près de l'image d'arrivée : studio éteint, seuls les reflets polis
# (fil d'argent, anneaux, bague de l'objectif) restent faiblement allumés. Aucun décalage possible (même image).
# Usage : python -I tools/produit_depart_noir.py arrivee.png sortie.png [fond=0.035] [reflets=0.5]
# Sortie : sortie.png (image de début du plan 1 pour Kling, et affiche provisoire du site).
import sys, numpy as np
from PIL import Image
src, out = sys.argv[1:3]
fond = float(sys.argv[3]) if len(sys.argv) > 3 else 0.035
refl = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
a = np.asarray(Image.open(src).convert('RGB')).astype(np.float32) / 255
L = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
t = np.clip((L - 0.55) / 0.35, 0, 1); h = t * t * (3 - 2 * t)          # seuls les reflets très clairs
o = a * fond + a * h[..., None] * refl
Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8)).save(out)
print('ok', out, 'part allumée', round(float((h > 0.1).mean()) * 100, 2), '%')
