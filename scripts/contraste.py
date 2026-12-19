# Contrôle du contraste réel dans chaque ambiance, élément par élément : couleur calculée du texte (rgba composée sur le fond)
# contre les pixels du fond capturé SANS texte (voile compris). Cibles = celles de mood.js :
# petit texte (< 24 px) 4,5:1 sur ses 8 % de pixels les plus défavorables ; grand texte 3,5:1 (WCAG grand texte : 3:1).
# Usage : python tools/contraste.py dossier_de_moods.mjs   (lit textes.json et les captures fond-N*.png écrits par moods.mjs)
# Sortie : la marge de contraste de chaque zone dans la console, et la liste des éléments sous la cible.
import sys, json, re
from PIL import Image

def lin(c):
    c = c / 255
    return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4

def lum(r, g, b):
    return .2126 * lin(r) + .7152 * lin(g) + .0722 * lin(b)

def parse(col):
    v = [float(x) for x in re.findall(r'[\d.]+', col)]
    return v[:3], (v[3] if len(v) > 3 else 1.0)

d = sys.argv[1]
rep = json.load(open(f'{d}/textes.json', encoding='utf-8'))
print(f"{'fond':>4} {'zone':<7} {'marge':>6}  élément le plus juste (p08 / cible)")
fails = 0
for n, els in rep.items():
    bg = Image.open(f'{d}/fond-{n}-sans-texte.png').convert('RGB')
    W, H = bg.size
    for zone in ('texte', 'entete'):
        worst = None
        for e in [x for x in els if x['zone'] == zone]:
            (r, g, b), a = parse(e['color'])
            x0, y0 = max(0, int(e['x'])), max(0, int(e['y']))
            x1, y1 = min(W, int(e['x'] + e['w'])), min(H, int(e['y'] + e['h']))
            if x1 - x0 < 3 or y1 - y0 < 3:
                continue
            crop = bg.crop((x0, y0, x1, y1)).resize((max(1, (x1 - x0) // 2), max(1, (y1 - y0) // 2)))
            cs = []
            for pr, pg, pb in crop.getdata():
                tr, tg, tb = r * a + pr * (1 - a), g * a + pg * (1 - a), b * a + pb * (1 - a)
                l1, l2 = lum(tr, tg, tb), lum(pr, pg, pb)
                cs.append((max(l1, l2) + .05) / (min(l1, l2) + .05))
            cs.sort()
            p = cs[int(len(cs) * .08)]
            target = 3.5 if e['size'] >= 24 else 4.5
            if p < target:
                fails += 1
            if worst is None or p / target < worst[0]:
                worst = (p / target, e['cls'], p, target)
        if worst:
            flag = '' if worst[0] >= 1 else '  <-- sous la cible'
            print(f"{n:>4} {zone:<7} {worst[0]:6.2f}  {str(worst[1])[:26]} ({worst[2]:.2f} / {worst[3]}){flag}")
print('éléments sous la cible :', fails)
