# Gabarit produit — photos en situation → web : léger grain (vraie prise de vue, pas le lissé IA), WebP.
# Usage : python -I tools/produit_photos_vie.py entree.png sortie.webp [largeur=2400] [grain=2.6]
# Sortie : sortie.webp (qualité 84).
import sys, numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
W = int(sys.argv[3]) if len(sys.argv) > 3 else 2400
g = float(sys.argv[4]) if len(sys.argv) > 4 else 2.6
im = Image.open(src).convert('RGB')
im = im.resize((W, round(W * im.height / im.width)), Image.LANCZOS)
a = np.asarray(im).astype(np.float32)
rng = np.random.default_rng(7)
n = rng.normal(0, g, a.shape[:2])[..., None]          # grain de luminance, identique sur les 3 canaux
lum = a.mean(axis=2, keepdims=True) / 255
a = a + n * (0.55 + 0.45 * (1 - np.abs(lum - 0.5) * 2))   # plus visible dans les tons moyens, comme un vrai capteur
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(dst, quality=84, method=6)
print(dst, im.size)
