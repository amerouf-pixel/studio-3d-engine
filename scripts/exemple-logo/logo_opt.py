# EXEMPLE (symbole en forme de F) : ajustement paramétrique (droites + congés circulaires) d'un symbole en F contre son PNG.
# À ne réutiliser que pour redessiner à la main un logo géométrique quand logo_vectorise.py ne suffit pas (recouvrement < 0,99) :
# garder la méthode (rendu suréchantillonné ×4 comparé aux niveaux de gris, optimisation des paramètres), réécrire la géométrie.
# Optimise la géométrie exacte du symbole d’exemple (droites + congés circulaires) contre le PNG fourni,
# en comparaison sous-pixel (rendu suréchantillonné ×4 vs niveaux de gris normalisés).
# Usage : python -I tools/logo_opt.py sources/ref/1.png assets/img/marque-symbole.svg
import sys, math, json, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, __file__.rsplit('/', 1)[0])
SRC, OUT = sys.argv[1], sys.argv[2]
SS = 4
g = np.asarray(Image.open(SRC).convert('L')).astype(float)
BG, FG = 16.4, 172.0
tgt = np.clip((g - BG) / (FG - BG), 0, 1)
H, W = tgt.shape
# zone utile (on ignore les traînées lumineuses du fond)
Y0, Y1, X0, X1 = 250, 960, 270, 1120
tgt_c = tgt[Y0:Y1, X0:X1]

P = dict(top=282, bar=497, mid=711, bot=925.5, xl=298, xj=520, xr_top=1090, xr_low=820,
         sA=0.2930, sB=0.632, r_out=300, r_in=80, r_end=50, r_low=50)

def unit(v): return v / np.linalg.norm(v)

def corner_arc(Pc, prv, nxt, r, n=48):
    d1 = unit(prv - Pc); d2 = unit(nxt - Pc)
    ang = math.acos(np.clip(np.dot(d1, d2), -1, 1))
    t = r / math.tan(ang / 2)
    t1 = Pc + d1 * t; t2 = Pc + d2 * t
    bis = unit(d1 + d2)
    C = Pc + bis * math.sqrt(t * t + r * r)
    a1 = math.atan2(*(t1 - C)[::-1]); a2 = math.atan2(*(t2 - C)[::-1])
    da = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    pts = [C + r * np.array([math.cos(a1 + da * i / n), math.sin(a1 + da * i / n)]) for i in range(n + 1)]
    return pts, t1, t2, da

def polys(P):
    A, B = P['sA'], P['sB']
    xL = lambda y: P['xl'] + A * (P['mid'] - y)
    xS = lambda y: P['xj'] + A * (P['mid'] - y)
    xRt = lambda y: P['xr_top'] - B * (y - P['top'])
    xRl = lambda y: P['xr_low'] - B * (y - P['mid'])
    upper = [((xL(P['top']), P['top']), P['r_out']), ((P['xr_top'], P['top']), 0),
             ((xRt(P['bar']), P['bar']), P['r_end']), ((xS(P['bar']), P['bar']), P['r_in']),
             ((P['xj'], P['mid']), 0), ((P['xl'], P['mid']), 0)]
    lower = [((P['xj'], P['mid']), 0), ((P['xr_low'], P['mid']), 0),
             ((xRl(P['bot']), P['bot']), P['r_low']), ((xS(P['bot']), P['bot']), 0)]
    out = []
    for corners in (upper, lower):
        pts, svg = [], []
        N = len(corners)
        for i, (c, r) in enumerate(corners):
            Pc = np.array(c, float); prv = np.array(corners[i - 1][0], float); nxt = np.array(corners[(i + 1) % N][0], float)
            if r <= 0:
                pts.append(Pc); svg.append(('L', Pc)); continue
            ap, t1, t2, da = corner_arc(Pc, prv, nxt, r)
            pts += ap; svg.append(('L', t1)); svg.append(('A', t2, r, 1 if da > 0 else 0))
        out.append((pts, svg))
    return out

def render(P):
    im = Image.new('L', ((X1 - X0) * SS, (Y1 - Y0) * SS), 0); d = ImageDraw.Draw(im)
    for pts, _ in polys(P):
        d.polygon([((p[0] - X0) * SS, (p[1] - Y0) * SS) for p in pts], fill=255)
    a = np.asarray(im).astype(float) / 255
    return a.reshape(Y1 - Y0, SS, X1 - X0, SS).mean(axis=(1, 3))

def err(P): return np.abs(render(P) - tgt_c).sum()

steps = dict(top=1, bar=1, mid=1, bot=1, xl=1, xj=1, xr_top=1, xr_low=1, sA=0.003, sB=0.006,
             r_out=10, r_in=6, r_end=5, r_low=5)
best = err(P)
print('départ', round(best, 1))
for scale in (4, 2, 1, 0.5, 0.25, 0.125):
    improved = True
    while improved:
        improved = False
        for k in steps:
            for sgn in (1, -1):
                Q = dict(P); Q[k] = P[k] + sgn * steps[k] * scale
                e = err(Q)
                if e < best - 1e-6:
                    P, best, improved = Q, e, True
                    break
    print('échelle', scale, 'erreur', round(best, 1))

rec = render(P)
print('erreur moyenne sur les bords (px de surface) :', round(best, 1), '| IoU', round(((rec > .5) & (tgt_c > .5)).sum() / ((rec > .5) | (tgt_c > .5)).sum(), 5))
print(json.dumps({k: round(v, 4) for k, v in P.items()}))
diff = np.zeros(rec.shape + (3,), np.uint8)
diff[..., 0] = np.clip((tgt_c - rec) * 255 * 3, 0, 255); diff[..., 2] = np.clip((rec - tgt_c) * 255 * 3, 0, 255)
diff[..., 1] = (np.minimum(rec, tgt_c) * 90).astype(np.uint8)
Image.fromarray(diff).save(OUT.replace('.svg', '_diff.png'))
json.dump(P, open(OUT.replace('.svg', '.json'), 'w', encoding='utf-8'), indent=1)

sh = polys(P)
xs = [p[0] for s in sh for p in s[0]]; ys = [p[1] for s in sh for p in s[0]]
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
def fmt(svg):
    o = []; first = True
    for it in svg:
        p = it[1] - np.array([x0, y0])
        if it[0] == 'L': o.append(('M' if first else 'L') + '%.2f %.2f' % tuple(p)); first = False
        else: o.append('A%.2f %.2f 0 0 %d %.2f %.2f' % (it[2], it[2], it[3], *p))
    return ' '.join(o) + ' Z'
d = ' '.join(fmt(s[1]) for s in sh)
open(OUT, 'w', encoding='utf-8').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.2f %.2f"><path fill="currentColor" d="%s"/></svg>\n' % (x1 - x0, y1 - y0, d))
# contours denses (pour l'extrusion 3D), origine en haut à gauche du symbole
json.dump({'w': x1 - x0, 'h': y1 - y0, 'shapes': [[[round(p[0] - x0, 3), round(p[1] - y0, 3)] for p in s[0]] for s in sh]},
          open(OUT.replace('.svg', '_contours.json'), 'w', encoding='utf-8'))
print('viewBox %.2f x %.2f' % (x1 - x0, y1 - y0))
