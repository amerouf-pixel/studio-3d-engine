# Gros plans = RECADRAGES des vues larges (jamais un prompt « close-up » : la géométrie dériverait).
# Usage (depuis la racine du projet) :
#   python -I tools/crop.py prepare   → work/X-crop.png pour chaque entrée de work/crops.json (à agrandir ensuite avec
#                                        upscale_image Higgsfield, bytedance 4k, 2 crédits) + planche work/render/crops.jpg
#   python -I tools/crop.py masques   → après téléchargement de sources/keyframes/final/X-up.png : masque 3D recadré à la
#                                        même taille (work/render/kfX_mask.png) puis mesure de fidélité
# work/crops.json : {"C2": {"src": "C", "box": [x0, y0, x1, y1], "note": "…"}} en px de l'image 4K (3840×2160), boîte en 16:9.
# Exemple : C2 = bout de barre (×2,4), G2 = grand arrondi (×2,67), D2 = jonction en damier (×3) — exemple-logo/crops.json.
import sys, json, os, subprocess
from PIL import Image, ImageDraw
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')   # Windows : flèches et symboles dans la console
here = os.path.dirname(os.path.abspath(__file__))
mode = sys.argv[1]
crops = {k: v for k, v in json.load(open('work/crops.json', encoding='utf-8')).items() if not k.startswith('_')}
if mode == 'prepare':
    sheet = []
    for k, v in crops.items():
        x0, y0, x1, y1 = v['box']
        r = (x1 - x0) / (y1 - y0)
        if abs(r - 16 / 9) > 0.01: print(f'ATTENTION {k} : boîte {r:.3f}, pas 16:9 (1,778)')
        src = Image.open(f'sources/keyframes/final/{v["src"]}.png').convert('RGB')
        src.crop(tuple(v['box'])).save(f'work/{k}-crop.png')
        print(k, 'zoom ×%.2f' % (src.width / (x1 - x0)), (x1 - x0), '×', (y1 - y0), '→ work/%s-crop.png' % k)
        im = src.copy(); d = ImageDraw.Draw(im); d.rectangle(v['box'], outline=(255, 255, 255), width=8)
        sheet.append(im.resize((960, 540), Image.LANCZOS))
    o = Image.new('RGB', (960 * len(sheet), 540))
    for i, t in enumerate(sheet): o.paste(t, (i * 960, 0))
    o.save('work/render/crops.jpg', quality=88); print('planche des cadres : work/render/crops.jpg')
elif mode == 'masques':
    for k, v in crops.items():
        up = Image.open(f'sources/keyframes/final/{k}-up.png')
        Image.open(f'work/render/kf{v["src"]}_mask.png').crop(tuple(v['box'])).resize(up.size, Image.NEAREST).save(f'work/render/kf{k}_mask.png')
        r = subprocess.run([sys.executable, '-I', f'{here}/fidelite.py', f'sources/keyframes/final/{k}-up.png', f'work/render/kf{k}_mask.png'],
                           capture_output=True, encoding='utf-8', errors='replace')
        print(r.stdout.strip() or r.stderr.strip())
