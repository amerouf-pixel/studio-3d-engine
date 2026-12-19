# Fidélité de forme d'une image clé : distance entre le contour 3D exact et les arêtes réelles de l'image,
# et échelle optimale (1,000 = taille identique). Indépendant du ciel (seules les arêtes près du contour comptent).
# Usage : python -I tools/fidelite.py image_cle masque_3d
# Sortie (console) : distance médiane contour → arête, part du contour à ≤ 2 px, échelle optimale.
import sys, os, numpy as np
from PIL import Image, ImageFilter
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')   # Windows : flèches et symboles dans la console
W, H = 1920, 1080
img = Image.open(sys.argv[1]).convert('L').resize((W, H), Image.LANCZOS)
m = Image.open(sys.argv[2]).convert('L').resize((W, H)).point(lambda v: 255 if v > 128 else 0)
g = np.asarray(img.filter(ImageFilter.GaussianBlur(1.2))).astype(float)
gx = np.zeros_like(g); gy = np.zeros_like(g)
gx[:, 1:-1] = g[:, 2:] - g[:, :-2]; gy[1:-1] = g[2:] - g[:-2]
mag = np.hypot(gx, gy)
cont = np.asarray(m.filter(ImageFilter.FIND_EDGES)) > 0
cy, cx = np.where(cont)
keep = (cx > 4) & (cx < W - 5) & (cy > 4) & (cy < H - 5)  # le bord du cadre n'est pas une arête
cy, cx = cy[keep], cx[keep]
ys, xs = np.where(np.asarray(m) > 0); c0 = np.array([xs.mean(), ys.mean()])
thr = np.percentile(mag[np.asarray(m.filter(ImageFilter.MaxFilter(15))) > 0], 80)
edges = (mag > thr).astype(np.uint8) * 255
dist = np.full(len(cx), 99.0)
E = Image.fromarray(edges)
for r in range(0, 9):
    d = np.asarray(E.filter(ImageFilter.MaxFilter(2 * r + 1))) > 0 if r else edges > 0
    hit = d[cy, cx] & (dist == 99)
    dist[hit] = r
def score(s):
    px = np.clip(((cx - c0[0]) * s + c0[0]).round().astype(int), 0, W - 1)
    py = np.clip(((cy - c0[1]) * s + c0[1]).round().astype(int), 0, H - 1)
    return mag[py, px].mean()
scales = np.arange(0.94, 1.061, 0.004); sc = [score(s) for s in scales]
best = scales[int(np.argmax(sc))]
print(f'{os.path.basename(sys.argv[1])} : contour 3D → arête la plus proche : médiane {np.median(dist):.0f} px, '
      f'≤ 2 px {np.mean(dist <= 2) * 100:.0f} %, ≤ 4 px {np.mean(dist <= 4) * 100:.0f} % (image 1920 px) | échelle optimale {best:.3f}')
