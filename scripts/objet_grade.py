"""Branche objet/scène — assombrit le décor (mur + sol) autour du sujet, en lumière linéaire, pour que le sujet reste
le plus lumineux (son reflet sur le sol laqué est protégé).
usage : python -I tools/objet_grade.py entree.png masque.png(alpha du sujet) sortie.png gain_mur gain_sol fraction_horizon
sortie : l'image étalonnée."""
import sys, numpy as np
from PIL import Image, ImageFilter
src, msk, dst = sys.argv[1:4]
wg, fg, hz = float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32) / 255
H, W, _ = im.shape
a = Image.open(msk).split()[-1].resize((W, H))
a = a.filter(ImageFilter.GaussianBlur(2.5))
a = np.asarray(a).astype(np.float32) / 255
# reflet du sujet sur le sol laqué : masque retourné autour du bas du sujet
ys = np.where(a.max(1) > 0.5)[0]
yb = ys.max()
refl = np.zeros_like(a)
for y in range(yb, H):
    sy = 2 * yb - y
    if sy >= 0:
        refl[y] = a[sy] * max(0, 1 - (y - yb) / (0.35 * H))
refl = np.asarray(Image.fromarray((refl * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(24))).astype(np.float32) / 255
yy = (np.arange(H) / H)[:, None]
t = np.clip((yy - hz + 0.02) / 0.04, 0, 1)  # 0 mur, 1 sol
gain = (1 - t) * wg + t * (fg + (1 - fg) * 0.6 * refl)
gain = gain * (1 - a) + a
lin = im ** 2.2
out = (lin * gain[..., None]) ** (1 / 2.2)
Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)).save(dst)
print('bas du sujet', yb, 'horizon', int(hz * H))
