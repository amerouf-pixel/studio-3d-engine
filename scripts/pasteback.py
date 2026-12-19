# Recolle le logo d'une image clé GPT sur le décor maître (ciel identique entre images clés).
# Masque = silhouette 3D exacte dilatée (inclut les arêtes) puis adoucie.
# Usage : python -I tools/pasteback.py image_gpt decor masque_3d sortie [dilatation_px=10] [adoucissement_px=4]
import sys, numpy as np
from PIL import Image, ImageFilter
g = Image.open(sys.argv[1]).convert('RGB'); p = Image.open(sys.argv[2]).convert('RGB').resize(g.size)
m = Image.open(sys.argv[3]).convert('L').resize(g.size).point(lambda v: 255 if v > 128 else 0)
dil = int(sys.argv[5]) if len(sys.argv) > 5 else 10; soft = float(sys.argv[6]) if len(sys.argv) > 6 else 4
m = m.filter(ImageFilter.MaxFilter(2 * dil + 1)).filter(ImageFilter.GaussianBlur(soft))
a = np.asarray(m).astype(float)[..., None] / 255
o = np.asarray(g).astype(float) * a + np.asarray(p).astype(float) * (1 - a)
Image.fromarray(o.round().astype(np.uint8)).save(sys.argv[4]); print('ok', sys.argv[4])
