# Vectorise le logo du client (PNG, JPG, WebP… ou un SVG déjà passé en PNG par svg_raster.mjs) en géométrie exacte :
# suréchantillonnage ×4, seuil automatique (Otsu), tracé potrace, puis contrôle par recouvrement avec l'original.
# Produit : <prefix>-symbole.svg (fill currentColor, cadré au plus juste), <prefix>-symbole_contours.json (extrusion 3D, glass.js)
#           et <prefix>_diff.png (rouge = en trop, cyan = manquant).
# Usage (depuis la racine du projet) : python -I tools/logo_vectorise.py sources/ref/logo.png assets/img/marque [--seuil 0.5] [--moteur potrace|python]
#   Gabarit marque : avec le préfixe assets/img/marque, les noms attendus par le gabarit sont produits directement.
#   (nom lu par assets/js/glass.js) ; marque-symbole.svg est déjà au bon nom.
#   Le fond = la couleur médiane des 4 coins (logo clair sur fond sombre ou l'inverse, peu importe) ; un PNG détouré
#   (transparent) est tracé d'après son alpha. --seuil : 0,5 par défaut (milieu de l'anticrénelage).
#   --moteur : « potrace » = le programme potrace installé sur l'ordinateur ; « python » = le paquet pip potracer
#   (même algorithme, écrit en Python, dans requirements.txt). Par défaut : potrace s'il est installé, sinon python.
#   Les deux donnent les mêmes fichiers, aux arrondis près.
# Cible : recouvrement ≥ 0,99 (valeur de référence : 0,998 avec l'ajustement paramétrique). En dessous : regarder _diff.png, corriger
# le seuil, ou redessiner la forme à la main (droites + congés, voir scripts/exemple-logo/logo_opt.py).
# Le symbole seul doit être donné ici (sans le nom de la marque) : détourer d'abord si le logo contient du texte.
import sys, json, subprocess, tempfile, os, shutil
import numpy as np
from PIL import Image, ImageOps

args = [a for a in sys.argv[1:] if not a.startswith('--')]
flags = sys.argv[1:]
seuil = float(flags[flags.index('--seuil') + 1]) if '--seuil' in flags else None
if '--seuil' in flags: args.remove(flags[flags.index('--seuil') + 1])
moteur = flags[flags.index('--moteur') + 1] if '--moteur' in flags else None
if '--moteur' in flags: args.remove(moteur)
SRC, PREFIX = args[0], args[1]
SS = 4

# Choix du moteur de tracé : le programme potrace s'il est installé, sinon le paquet pip potracer
if moteur is None: moteur = 'potrace' if shutil.which('potrace') else 'python'
if moteur not in ('potrace', 'python'): sys.exit(f'--moteur {moteur} : valeurs possibles « potrace » ou « python ».')
if moteur == 'potrace' and not shutil.which('potrace'):
    sys.exit('Le programme potrace est introuvable. Lancer sans --moteur (ou avec --moteur python) pour utiliser le paquet pip '
             'potracer (pip install -r tools/requirements.txt), ou installer potrace (https://potrace.sourceforge.net).')
if moteur == 'python':
    try:
        import potrace   # paquet pip « potracer »
    except ImportError:
        sys.exit('Ni le programme potrace ni le paquet pip potracer ne sont installés : '
                 'pip install -r tools/requirements.txt (dans le .venv du projet).')

im = Image.open(SRC)
alpha = np.asarray(im.convert('RGBA'))[..., 3].astype(float) / 255 if (im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info)) else None
if alpha is not None and alpha.min() < 0.9 and alpha.max() > 0.5:
    # logo détouré (fond transparent) : l'alpha EST la forme
    fg = alpha
else:
    g = np.asarray(im.convert('L')).astype(float)
    corners = np.concatenate([g[:8, :8].ravel(), g[:8, -8:].ravel(), g[-8:, :8].ravel(), g[-8:, -8:].ravel()])
    bg = np.median(corners)
    # niveau du logo = percentile opposé au fond
    fgv = np.percentile(g, 99.5 if bg < 128 else 0.5)
    fg = np.clip((g - bg) / (fgv - bg + 1e-6), 0, 1)
H0, W0 = fg.shape
big = np.asarray(Image.fromarray((fg * 255).astype(np.uint8)).resize((W0 * SS, H0 * SS), Image.LANCZOS)).astype(float) / 255
if seuil is None: seuil = 0.5  # fg est normalisé fond → logo : 0,5 = milieu de l'anticrénelage = vrai bord
mask = big >= seuil
Hb = mask.shape[0]
TURDSIZE, ALPHAMAX, OPTTOLERANCE = 4 * SS * SS, 1.0, 0.2

def area(r):
    x = np.array([p[0] for p in r]); y = np.array([p[1] for p in r])
    return 0.5 * float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def shapes_potrace():
    """Tracé par le programme potrace (sortie GeoJSON). Formes : contour seul, ou {outer, holes}, en px de l'image source."""
    tmp = tempfile.mkdtemp()
    Image.fromarray(np.where(mask, 0, 255).astype(np.uint8)).convert('1').save(f'{tmp}/l.pbm')
    opt = ['--alphamax', str(ALPHAMAX), '--opttolerance', str(OPTTOLERANCE), '--turdsize', str(TURDSIZE)]
    subprocess.run(['potrace', '-b', 'geojson', *opt, '-o', f'{tmp}/l.json', f'{tmp}/l.pbm'], check=True)
    gj = json.load(open(f'{tmp}/l.json', encoding='utf-8'))
    shutil.rmtree(tmp, ignore_errors=True)
    # potrace GeoJSON : y vers le haut (origine en bas) → on retourne en y vers le bas, unités = px de l'image source
    shapes = []
    for f in gj['features']:
        geom = f['geometry']
        for poly in (geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]):
            rings = [[[p[0] / SS, (Hb - p[1]) / SS] for p in r[:-1]] for r in poly]
            rings = [r for r in rings if len(r) >= 3 and abs(area(r)) > 2]
            if not rings: continue
            outer, holes = rings[0], rings[1:]
            shapes.append({'outer': outer, 'holes': holes} if holes else outer)
    return shapes


def shapes_python():
    """Même tracé avec le paquet pip potracer (aucun programme à installer). Les courbes de Bézier sont changées en points
    comme le fait la sortie GeoJSON de potrace (8 points par courbe, 2 par coin), coordonnées arrondies au 1/10 de px
    (comme potrace) ; puis chaque trou est rangé dans la plus petite forme pleine qui le contient."""
    # potracer inverse l'image qu'on lui donne : on lui passe le négatif pour qu'il trace le masque du logo
    courbes = potrace.Bitmap(~mask).trace(turdsize=TURDSIZE, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,
                                          alphamax=ALPHAMAX, opticurve=True, opttolerance=OPTTOLERANCE)
    q = lambda v: round(v * 10) / 10  # arrondi au 1/10 de px (unité par défaut de potrace)
    rings = []                         # (plein ?, contour en px du masque ×4, y vers le bas)
    for c in courbes:
        cur = c.start_point
        r = [(cur.x, cur.y)]
        for s in c:
            if s.is_corner:
                r += [(s.c.x, s.c.y), (s.end_point.x, s.end_point.y)]
            else:
                p0, p1, p2, p3 = cur, s.c1, s.c2, s.end_point
                for i in range(1, 9):
                    t = i / 8; u = 1 - t
                    r.append((u * u * u * p0.x + 3 * u * u * t * p1.x + 3 * t * t * u * p2.x + t * t * t * p3.x,
                              u * u * u * p0.y + 3 * u * u * t * p1.y + 3 * t * t * u * p2.y + t * t * t * p3.y))
            cur = s.end_point
        r = [[q(x), q(y)] for x, y in r[:-1]]   # le dernier point = le premier
        r.reverse()                              # même sens de parcours que la sortie du programme potrace
        rings.append((bool(c._path.sign), r))

    def dedans(pt, r):   # le point est-il dans le contour r ? (règle pair-impair)
        x, y = pt; a = np.asarray(r); xs, ys = a[:, 0], a[:, 1]; xs2, ys2 = np.roll(xs, -1), np.roll(ys, -1)
        coupe = ((ys > y) != (ys2 > y)) & (x < (xs2 - xs) * (y - ys) / np.where(ys2 == ys, 1e-12, ys2 - ys) + xs)
        return bool(coupe.sum() % 2)

    def repere(r):       # point intérieur au bord : milieu du 1er segment, à peine décalé, testé contre les autres contours
        return ((r[0][0] + r[1][0]) / 2, (r[0][1] + r[1][1]) / 2)

    def haut(r):         # point le plus haut, puis le plus à gauche (ordre de lecture de potrace)
        ymin = min(p[1] for p in r)
        return (ymin, min(p[0] for p in r if p[1] == ymin))

    pleins = [r for s, r in rings if s]
    vides = [r for s, r in rings if not s]
    # chaque trou appartient à la plus petite forme pleine qui le contient ; chaque îlot (forme pleine posée dans un trou)
    # dépend du plus petit trou qui le contient
    trous = {i: [] for i in range(len(pleins))}
    for r in vides:
        parents = [i for i, o in enumerate(pleins) if dedans(repere(r), o)]
        if parents: trous[min(parents, key=lambda i: abs(area(pleins[i])))].append(r)
    for i in trous: trous[i].sort(key=haut)
    ilots = {id(h): [] for h in vides}
    racines = []
    for i, r in enumerate(pleins):
        contenants = [h for h in vides if dedans(repere(r), h)]
        if contenants: ilots[id(min(contenants, key=lambda h: abs(area(h))))].append(i)
        else: racines.append(i)
    # ordre de potrace : chaque forme de premier niveau (de haut en bas), puis les îlots de ses trous, et ainsi de suite
    ordre = []
    def visite(i):
        ordre.append(i)
        for h in trous[i]:
            for j in sorted(ilots[id(h)], key=lambda j: haut(pleins[j])): visite(j)
    for i in sorted(racines, key=lambda i: haut(pleins[i])): visite(i)
    shapes = []
    for i in ordre:
        outer = [[p[0] / SS, p[1] / SS] for p in pleins[i]]
        holes = [[[p[0] / SS, p[1] / SS] for p in h] for h in trous[i]]
        holes = [h for h in holes if len(h) >= 3 and abs(area(h)) > 2]
        if len(outer) < 3 or abs(area(outer)) <= 2: continue
        shapes.append({'outer': outer, 'holes': holes} if holes else outer)
    return shapes


shapes = shapes_potrace() if moteur == 'potrace' else shapes_python()
if not shapes: sys.exit('Aucune forme trouvée : vérifier l\'image (logo trop petit, fond non uni ?) ou le --seuil.')

def pts(sh): return sh if isinstance(sh, list) and sh and isinstance(sh[0][0], float) else (sh['outer'] if isinstance(sh, dict) else sh)
allp = np.array([p for sh in shapes for p in pts(sh)])
x0, y0 = allp.min(0); x1, y1 = allp.max(0)
# échelle de référence : plus grande dimension ≈ 800 unités (caméra cam.json et profondeur 170 calibrées pour ça)
k = 800 / max(x1 - x0, y1 - y0)
def tr(r): return [[round((p[0] - x0) * k, 3), round((p[1] - y0) * k, 3)] for p in r]
out_shapes = []
for sh in shapes:
    if isinstance(sh, dict): out_shapes.append({'outer': tr(sh['outer']), 'holes': [tr(h) for h in sh['holes']]})
    else: out_shapes.append(tr(sh))
C = {'w': round((x1 - x0) * k, 3), 'h': round((y1 - y0) * k, 3), 'shapes': out_shapes, 'source': os.path.basename(SRC), 'scale_px_to_units': round(k, 5)}
json.dump(C, open(PREFIX + '-symbole_contours.json', 'w', encoding='utf-8'))

# SVG propre, cadré au plus juste (coordonnées en unités de C)
def d_of(r): return 'M' + ' L'.join(f'{p[0]:.2f} {p[1]:.2f}' for p in r) + ' Z'
paths = []
for sh in out_shapes:
    if isinstance(sh, dict): paths.append(' '.join([d_of(sh['outer'])] + [d_of(h) for h in sh['holes']]))
    else: paths.append(d_of(sh))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {C["w"]} {C["h"]}">'
       f'<path fill="currentColor" fill-rule="evenodd" d="{" ".join(paths)}"/></svg>\n')
open(PREFIX + '-symbole.svg', 'w', encoding='utf-8').write(svg)

# Contrôle : re-rastérise les contours à la taille ×4 et compare au masque seuillé
from PIL import ImageDraw
chk = Image.new('L', (mask.shape[1], mask.shape[0]), 0); d = ImageDraw.Draw(chk)
for sh in shapes:
    if isinstance(sh, dict):
        d.polygon([(p[0] * SS, p[1] * SS) for p in sh['outer']], fill=255)
        for h in sh['holes']: d.polygon([(p[0] * SS, p[1] * SS) for p in h], fill=0)
    else: d.polygon([(p[0] * SS, p[1] * SS) for p in sh], fill=255)
r = np.asarray(chk) > 127
iou = (r & mask).sum() / max(1, (r | mask).sum())
diff = np.zeros(mask.shape + (3,), np.uint8); diff[mask & r] = (200, 200, 200); diff[r & ~mask] = (255, 40, 40); diff[mask & ~r] = (40, 220, 255)
Image.fromarray(diff).resize((W0, H0), Image.LANCZOS).save(PREFIX + '_diff.png')
nh = sum(len(sh['holes']) for sh in shapes if isinstance(sh, dict))
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')   # Windows : flèches et accents dans la console
print(f'{len(shapes)} forme(s), {nh} trou(s) · recouvrement {iou:.4f} (cible ≥ 0,99) · seuil {seuil:.3f} · moteur {moteur}')
print(f'→ {PREFIX}-symbole.svg, {PREFIX}-symbole_contours.json ({C["w"]:.0f} × {C["h"]:.0f} unités), {PREFIX}_diff.png')
if nh: print('ATTENTION : le logo a des trous → assets/js/glass.js doit gérer shape.holes (voir references/film.md, « Logo avec trous »).')
