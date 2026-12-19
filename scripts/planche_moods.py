# Planche des captures d'ambiances produites par tools/moods.mjs (fond-N.png), une vignette légendée par ambiance.
# Usage : python tools/planche_moods.py dossier sortie.jpg colonnes largeur_vignette ["0:Base,12:Bleu nuit,..."]
import sys, os, re
from PIL import Image, ImageDraw, ImageFont
d, out, cols, tw = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
if len(sys.argv) > 5:
    items = [(int(k), v) for k, v in (x.split(':', 1) for x in sys.argv[5].split(','))]
else:
    nums = sorted(int(m.group(1)) for f in os.listdir(d) if (m := re.fullmatch(r'fond-(\d+)\.png', f)))
    items = [(n, 'Base (film)' if n == 0 else f'Ambiance {n}') for n in nums]
ims = [Image.open(f'{d}/fond-{n}.png').convert('RGB') for n, _ in items]
w, h = ims[0].size; th = int(tw * h / w); gap = 14; lab = 30
rows = (len(items) + cols - 1) // cols
sheet = Image.new('RGB', (cols * tw + (cols + 1) * gap, rows * (th + lab) + (rows + 1) * gap), (16, 17, 19))
dr = ImageDraw.Draw(sheet)
# police des légendes : Arial (macOS, Windows), DejaVu Sans ou Liberation Sans (Linux), sinon la police de Pillow
POLICES = ['/System/Library/Fonts/Supplemental/Arial.ttf',
           os.path.join(os.environ.get('WINDIR', 'C:/Windows'), 'Fonts', 'arial.ttf'),
           '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/dejavu/DejaVuSans.ttf',
           '/usr/share/fonts/TTF/DejaVuSans.ttf', '/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf',
           '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf', '/usr/share/fonts/liberation-sans/LiberationSans-Regular.ttf',
           '/usr/share/fonts/TTF/LiberationSans-Regular.ttf']
f = None
for chemin in POLICES:
    try:
        f = ImageFont.truetype(chemin, 17); break
    except Exception:
        pass
if f is None:
    try: f = ImageFont.load_default(17)   # Pillow 10.1 et plus : police vectorielle intégrée
    except TypeError: f = ImageFont.load_default()
for i, (im, (n, name)) in enumerate(zip(ims, items)):
    r, c = divmod(i, cols)
    x, y = gap + c * (tw + gap), gap + r * (th + lab + gap)
    dr.text((x, y + 4), name, fill=(220, 223, 226), font=f)
    sheet.paste(im.resize((tw, th), Image.LANCZOS), (x, y + lab))
sheet.save(out, quality=88)
print(sheet.size)
