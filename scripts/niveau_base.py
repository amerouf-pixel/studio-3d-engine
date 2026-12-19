# Ramène un fond d'ambiance au niveau de luminance du fond de base (ciel ≈ 72 sur 255) sans changer ses teintes :
# courbe de puissance sur la luminance, appliquée aux trois canaux par le même rapport (la chroma est conservée).
# Usage : python tools/niveau_base.py masque.png entree.png sortie.png [ciel_cible=72]
import sys
import numpy as np
from PIL import Image
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')   # Windows : flèches et symboles dans la console
mask, src, out = sys.argv[1:4]
target = float(sys.argv[4]) if len(sys.argv) > 4 else 72.0
m = np.asarray(Image.open(mask).convert('RGB').convert('L').resize((192, 108)), dtype=float) / 255
ys = np.mgrid[0:108, 0:192][0]
sky = (ys < 60) & (m < .05)
im = Image.open(src).convert('RGB')
a = np.asarray(im, dtype=np.float64)
small = np.asarray(im.resize((192, 108)), dtype=float)
Ls = .2126 * small[..., 0] + .7152 * small[..., 1] + .0722 * small[..., 2]
cur = Ls[sky].mean()
g = np.log(target / 255) / np.log(cur / 255)
L = .2126 * a[..., 0] + .7152 * a[..., 1] + .0722 * a[..., 2]
L2 = 255 * np.power(np.clip(L, 1e-3, 255) / 255, g)
r = (L2 / np.clip(L, 1e-3, None))[..., None]
Image.fromarray(np.clip(a * r, 0, 255).round().astype(np.uint8)).save(out)
print(f'{src} : ciel {cur:.1f} → {target:.0f} (gamma {g:.2f})')
