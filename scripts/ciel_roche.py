# Contraste de composition d'un fond : luminance moyenne du ciel (moitié haute hors logo), de la roche (bas centre)
# et du logo (masque 3D). Règle validée : ciel un peu plus clair que la roche, pour que le verre fumé ressorte.
# Usage : python tools/ciel_roche.py masque.png image1 [image2 ...]
# Sortie : un tableau dans la console (luminances ciel, roche, logo, autour, rapport ciel/roche).
import sys, os
import numpy as np
from PIL import Image
m = Image.open(sys.argv[1]).convert('RGB').convert('L')  # masque blanc (logo) sur noir
M = np.asarray(m.resize((192, 108)), dtype=float) / 255
ys, xs = np.mgrid[0:108, 0:192]
sky = (ys < 60) & (M < .05)
rock = (ys > 86) & (np.abs(xs - 96) < 46)
from PIL import ImageFilter
ring = (M < .05) & (np.asarray(m.resize((192, 108)).filter(ImageFilter.MaxFilter(9)), dtype=float) > 128)  # bande de ciel collée au logo
print(f"{'image':<34} {'ciel':>5} {'roche':>6} {'logo':>5} {'autour':>7} {'ciel/roche':>10}")
for f in sys.argv[2:]:
    a = np.asarray(Image.open(f).convert('RGB').resize((192, 108)), dtype=float)
    L = .2126 * a[..., 0] + .7152 * a[..., 1] + .0722 * a[..., 2]
    print(f"{os.path.basename(f):<34} {L[sky].mean():5.1f} {L[rock].mean():6.1f} {L[M > .5].mean():5.1f} {L[ring].mean():7.1f} {L[sky].mean() / max(1, L[rock].mean()):10.2f}")
