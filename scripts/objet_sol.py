"""Retire le voile de reflet/ombre resté sous un détourage : dans le bas de l'objet, alpha durci.
usage : python -I tools/objet_sol.py detoure.png sortie.png [fraction_basse=0.30]
sortie : le détouré sans voile sous le sujet (PNG RGBA)."""
import sys, numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
fr = float(sys.argv[3]) if len(sys.argv) > 3 else 0.30
im = Image.open(src).convert('RGBA'); A = np.asarray(im).astype(np.float32)
a = A[..., 3] / 255
ys = np.where(a.max(1) > 0.5)[0]; y0, y1 = ys.min(), ys.max()
yb = int(y1 - fr * (y1 - y0))
t = np.clip((np.arange(a.shape[0]) - yb) / 40.0, 0, 1)[:, None]
s = np.clip((a - 0.55) / 0.35, 0, 1); hard = s * s * (3 - 2 * s)
a2 = a * (1 - t) + hard * t
A[..., 3] = a2 * 255
Image.fromarray(A.astype(np.uint8), 'RGBA').save(dst)
print(dst, 'bande dès y =', yb)
