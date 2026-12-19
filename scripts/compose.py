# Pose chaque rendu 3D exact (fond transparent) sur le décor maître → composition à envoyer à GPT Image comme référence.
# Affiche aussi la place du logo dans le cadre (haut, bas, hauteur, gauche, droite en fraction) pour régler work/cam.json :
# Réglage de référence : logo grand et centré au-dessus du sommet : environ 50 % de la hauteur du cadre en plan large (A 54 %, C 48 %),
# entre 33 % et 66 % de la largeur.
# Usage (depuis la racine du projet) : python -I tools/compose.py sources/keyframes/plate-v1.png A B C G D E
#   lit work/render/kfX.png et kfX_mask.png, écrit work/render/compX.jpg (qualité 95) et work/render/compsheet.jpg (planche)
import sys
import numpy as np
from PIL import Image
plate_p, names = sys.argv[1], sys.argv[2:]
pl = Image.open(plate_p).convert('RGBA')
thumbs = []
for n in names:
    r = Image.open(f'work/render/kf{n}.png').convert('RGBA')
    if r.size != pl.size: r = r.resize(pl.size, Image.LANCZOS)
    c = Image.alpha_composite(pl, r).convert('RGB'); c.save(f'work/render/comp{n}.jpg', quality=95)
    a = np.asarray(Image.open(f'work/render/kf{n}_mask.png').convert('L')) > 128; ys, xs = np.where(a); H, W = a.shape
    print(f'{n} : haut {ys.min() / H:.3f} bas {ys.max() / H:.3f} hauteur {(ys.max() - ys.min()) / H:.3f} '
          f'gauche {xs.min() / W:.3f} droite {xs.max() / W:.3f}')
    thumbs.append(c.resize((768, 432), Image.LANCZOS))
sheet = Image.new('RGB', (768 * len(thumbs), 432))
for i, t in enumerate(thumbs): sheet.paste(t, (i * 768, 0))
sheet.save('work/render/compsheet.jpg', quality=88)
print('planche : work/render/compsheet.jpg')
