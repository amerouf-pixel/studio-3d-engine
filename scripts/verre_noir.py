# Verre plus noir et plus neutre sur une ambiance colorée, sans régénérer : retouche limitée à l'intérieur du logo
# (masque 3D exact, adouci de 1,5 px). Les panneaux de verre sont assombris et perdent l'essentiel de la couleur
# qu'ils reflètent ; les arêtes argentées (pixels clairs) sont gardées telles quelles ; le reste de l'image ne bouge pas.
# But : que l'ambiance colorée ne ressemble pas à un filtre de couleur posé sur l'image grise.
# Usage : python tools/verre_noir.py masque.png entree.png sortie.png [saturation=0.3] [assombrir=0.6] [echelle_masque=0.984]
import sys, os
import numpy as np
from PIL import Image, ImageFilter
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')   # Windows : flèches et symboles dans la console
mask, src, out = sys.argv[1:4]
sat = float(sys.argv[4]) if len(sys.argv) > 4 else .3      # part de couleur gardée dans le verre (1 = inchangé)
dark = float(sys.argv[5]) if len(sys.argv) > 5 else .6     # facteur de luminance des panneaux (1 = inchangé)
im = Image.open(src).convert('RGB')
W, H = im.size
# le masque 3D est ≈ 1,6 % plus grand que le logo dessiné (échelle optimale 0,984 mesurée par fidelite.py) :
# on le ramène à l'échelle autour de son centre, puis on le resserre de quelques pixels pour rester DANS les arêtes
# (sinon la retouche assombrit le ciel juste au bord et dessine une ombre autour du logo)
scale = float(sys.argv[6]) if len(sys.argv) > 6 else .984
m0 = Image.open(mask).convert('RGB').convert('L').resize((W, H), Image.LANCZOS)
ys, xs = np.nonzero(np.asarray(m0) > 128); cx, cy = xs.mean(), ys.mean()
m0 = m0.transform((W, H), Image.AFFINE, (1 / scale, 0, cx - cx / scale, 0, 1 / scale, cy - cy / scale), Image.BILINEAR)
er = max(3, round(W / 640)) | 1                     # 7 px en 4K
m0 = m0.filter(ImageFilter.MinFilter(er))
m = np.asarray(m0.filter(ImageFilter.GaussianBlur(1.5)), dtype=np.float64)[..., None] / 255
a = np.asarray(im, dtype=np.float64)
L = (.2126 * a[..., 0] + .7152 * a[..., 1] + .0722 * a[..., 2])[..., None]
# arêtes argentées = pixels clairs du logo : protégées (transition douce entre 110 et 190)
t = np.clip((L - 110) / 80, 0, 1); keep = t * t * (3 - 2 * t)
k = dark + (1 - dark) * keep              # assombrissement : plein sur les panneaux, nul sur les arêtes
s = sat + (1 - sat) * keep * .6           # désaturation : forte sur les panneaux, plus légère sur les arêtes
glass = L * k + (a - L) * s * k
res = a * (1 - m) + glass * m
Image.fromarray(np.clip(res, 0, 255).round().astype(np.uint8)).save(out)
print(f'{os.path.basename(src)} → {os.path.basename(out)} (couleur gardée {sat:.0%}, panneaux × {dark})')
