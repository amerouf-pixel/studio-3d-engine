# Gabarit produit — pièces fines tournantes seules de la vue du dessus, une image par axe de rotation, pour les faire
#   tourner au départ du produit.
#   piece-N.webp = pixels de c7.webp là où c7-sans.webp n'a plus rien (alpha c7 − alpha c7-sans), carré centré sur l'axe.
#   À l'angle 0 elles recomposent exactement c7.webp par-dessus c7-sans.webp : le passage pièces fixes → pièces qui
#   tournent ne se voit pas.
# Usage : python -I tools/produit_pieces_fines.py assets/img/c7.webp assets/img/c7-sans.webp assets/img "x,y;x,y;x,y;x,y" [demi-côté=180]
#   centres en px de l'image (work/render/_proj.json, m_K7, 1 point sur 3)
# Sorties : dossier/piece-N.webp ; dans la console, le style --x/--y/--d de chaque .piece à recopier dans index.html.
import sys, numpy as np, cv2
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(np.float32)
b = np.asarray(Image.open(sys.argv[2]).convert('RGBA')).astype(np.float32)
out = sys.argv[3]
H, W = a.shape[:2]
r = int(sys.argv[5]) if len(sys.argv) > 5 else 180
al = np.clip(a[..., 3] - b[..., 3], 0, 255)
# alpha « non prémultiplié » : là où le produit sans ses pièces reste partiellement visible, la pièce garde la couleur de c7
rgba = np.dstack([a[..., :3], al]).astype(np.uint8)
for n, c in enumerate(sys.argv[4].split(';')):
    x, y = (round(float(v)) for v in c.split(','))
    crop = np.asarray(Image.fromarray(rgba, 'RGBA').crop((x - r, y - r, x + r, y + r))).copy()
    # garder seulement les pièces : disque de rayon r autour de l'axe, et les grandes taches (les pièces) ; tout petit
    # éclat (bord du corps, joint présents dans la différence des deux calques) tournerait avec elles
    disque = np.zeros(crop.shape[:2], np.uint8); cv2.circle(disque, (r, r), r - 2, 1, -1)
    n_, lab, st, _ = cv2.connectedComponentsWithStats(((crop[..., 3] > 12) & (disque > 0)).astype(np.uint8), 8)
    garde = np.zeros(crop.shape[:2], bool)
    for k in range(1, n_):
        if st[k, cv2.CC_STAT_AREA] > 400: garde |= lab == k
    garde = cv2.dilate(garde.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    crop[..., 3] = np.where(garde & (disque > 0), crop[..., 3], 0)
    print(f'piece-{n}: {sum(st[k, cv2.CC_STAT_AREA] > 400 for k in range(1, n_))} taches gardées sur {n_ - 1}')
    crop = Image.fromarray(crop, 'RGBA')
    crop.save(f'{out}/piece-{n}.webp', quality=90, method=6)
    print(f'piece-{n}: --x:{x / W * 100:.3f}%;--y:{y / H * 100:.3f}%;--d:{2 * r / W * 100:.3f}%')
