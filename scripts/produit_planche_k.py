# Gabarit produit — planche de contrôle d'une image clé : guide 3D | essai A | essai B, avec le contour exact de la maquette superposé
# sur chaque essai, et la mesure de fidélité (rapportée à celle du guide lui-même, qui est le plafond de la mesure).
# Usage (depuis la racine du projet) : python -I tools/produit_planche_k.py K3 sortie.jpg
#   lit work/render/g_K3.png (guide 3D), work/render/m_K3.png (masque) et les essais sources/img/K3_a.png, _b, _c.
# Sortie : sortie.jpg (planche avec mesures ; appelle tools/fidelite.py).
import sys, subprocess, os, numpy as np
from PIL import Image, ImageFilter, ImageDraw
k, out = sys.argv[1], sys.argv[2]
W, H = 960, 540
m = Image.open(f'work/render/m_{k}.png').convert('L').resize((W, H)).point(lambda v: 255 if v > 128 else 0)
e = np.asarray(m.filter(ImageFilter.FIND_EDGES)) > 0
def mes(p):
    r = subprocess.run([sys.executable, '-I', 'tools/fidelite.py', p, f'work/render/m_{k}.png'], capture_output=True, encoding='utf-8', errors='replace').stdout
    try:
        pc = int(r.split('≤ 2 px ')[1].split(' %')[0]); sc = float(r.split('échelle optimale ')[1])
        return pc, sc
    except Exception: return None, None
g_pc, _ = mes(f'work/render/g_{k}.png')
tiles = [('guide 3D', f'work/render/g_{k}.png', False)]
for v in 'abc':
    p = f'sources/img/{k}_{v}.png'
    if os.path.exists(p): tiles.append((f'essai {v.upper()}', p, True))
sheet = Image.new('RGB', (W * len(tiles), H * 2 + 40), (12, 12, 12))
d = ImageDraw.Draw(sheet)
for i, (lab, p, ov) in enumerate(tiles):
    im = Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS)
    sheet.paste(im, (i * W, 0))
    a = np.asarray(im).astype(float) * 1.7 + 8
    a[e] = (0, 255, 120)
    sheet.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), (i * W, H))
    txt = lab
    if ov:
        pc, sc = mes(p)
        txt += f'  contour ≤2 px {pc} % (guide {g_pc} %, rapport {pc / g_pc:.2f})  échelle {sc:.3f}'
    d.text((i * W + 12, 2 * H + 12), txt, fill=(230, 230, 230))
sheet.save(out, quality=86)
print(out)
