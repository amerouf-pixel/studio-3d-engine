# Superpose le contour du masque 3D exact (rouge) sur une image clé, recadré sur le logo.
# Usage : python -I tools/overlay.py image_cle masque_3d sortie.png [marge_px=80]
# Sortie : sortie.png (image clé recadrée, contour en rouge).
import sys, numpy as np
from PIL import Image, ImageFilter
kf = Image.open(sys.argv[1]).convert('RGB'); m = Image.open(sys.argv[2]).convert('L').resize(kf.size)
pad = int(sys.argv[4]) if len(sys.argv) > 4 else 80
a = np.asarray(m) > 128
edge = np.asarray(m.point(lambda v: 255 if v > 128 else 0).filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3))) > 0
k = np.asarray(kf).copy(); k[edge] = (255, 40, 40)
ys, xs = np.where(a)
box = (max(0, xs.min() - pad), max(0, ys.min() - pad), min(kf.width, xs.max() + pad), min(kf.height, ys.max() + pad))
Image.fromarray(k).crop(box).save(sys.argv[3]); print('boîte', box)
