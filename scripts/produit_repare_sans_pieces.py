# Gabarit produit — répare c7-sans.webp sans refaire le relais : hors du cercle de chaque pièce tournante, l'alpha redevient
# celui de c7.webp (le masque des pièces avait aussi retiré un joint du corps : bande transparente en travers du corps).
# Usage : python -I tools/produit_repare_sans_pieces.py assets/img/c7.webp assets/img/c7-sans.webp "x,y;x,y;x,y;x,y" [rayon=184]
#   centres des axes de rotation en px du calque. Sortie : c7-sans.webp réécrit sur place (inutile si le calque vient de
#   produit_calque_fin_masque.py, déjà corrigé).
import sys, numpy as np, cv2
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('RGBA')).copy()
b = np.asarray(Image.open(sys.argv[2]).convert('RGBA')).copy()
r = int(sys.argv[4]) if len(sys.argv) > 4 else 184
zone = np.zeros(a.shape[:2], np.uint8)
for c in sys.argv[3].split(';'):
    x, y = (round(float(v)) for v in c.split(','))
    cv2.circle(zone, (x, y), r, 1, -1)
avant = int(((b[..., 3] < 128) & (a[..., 3] > 128) & (zone == 0)).sum())
b[..., 3] = np.where(zone > 0, b[..., 3], a[..., 3])
b[..., :3] = a[..., :3]
Image.fromarray(b, 'RGBA').save(sys.argv[2], quality=90, method=6)
print('pixels du corps rendus opaques hors des pièces tournantes :', avant)
