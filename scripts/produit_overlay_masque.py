# Gabarit produit — superpose le contour exact de la maquette 3D (masque) sur une image clé, pour voir où la forme dérive.
# Usage : python -I tools/produit_overlay_masque.py image masque sortie.jpg [x0 y0 x1 y1 (zone 1920x1080)]
# Sortie : sortie.jpg (image éclaircie, contour en vert, recadrée si une zone est donnée).
import sys, numpy as np
from PIL import Image, ImageFilter
W, H = 1920, 1080
img = Image.open(sys.argv[1]).convert('RGB').resize((W, H), Image.LANCZOS)
m = Image.open(sys.argv[2]).convert('L').resize((W, H)).point(lambda v: 255 if v > 128 else 0)
e = np.asarray(m.filter(ImageFilter.FIND_EDGES)) > 0
a = np.asarray(img).copy().astype(float)
a = a * 1.6 + 10  # éclaircir pour voir le sujet sombre
a[e] = (0, 255, 120)
o = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
if len(sys.argv) > 4:
    o = o.crop(tuple(int(v) for v in sys.argv[4:8]))
o.save(sys.argv[3], quality=90)
