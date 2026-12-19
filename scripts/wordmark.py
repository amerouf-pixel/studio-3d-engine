# Dessine le logotype (nom de la marque) en contours (indépendant du chargement de police) à partir d'Archivo variable,
# instancié à une largeur et une graisse fixes, avec approche resserrée et inclinaison optionnelle.
# Produit aussi le bloc-marque (symbole + logotype) en SVG. À lancer depuis la racine du projet.
# Usage : python -I tools/wordmark.py wdth wght track(em/1000) shear(°) sortie_prefix "Nom" [symbole.svg]
# Sorties : <sortie_prefix>-logotype.svg et <sortie_prefix>-bloc.svg (le gabarit marque attend assets/img/marque-*).
# Exemple (réglage choisi sur une planche de 4 essais) : python -I tools/wordmark.py 125 500 0 0 assets/img/marque Marque assets/img/marque-symbole.svg
# (à utiliser seulement si l'entreprise n'a PAS de logotype : sinon on garde son logotype vectorisé tel quel)
import sys, math, re
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

wdth, wght, track, shear = map(float, sys.argv[1:5]); out = sys.argv[5]
f = TTFont('assets/fonts/archivo-normal-latin.woff2')
f = instantiateVariableFont(f, {'wdth': wdth, 'wght': wght})
gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
hm = f['hmtx']
text = sys.argv[6] if len(sys.argv) > 6 else 'Marque'
SYM = sys.argv[7] if len(sys.argv) > 7 else 'assets/img/logo-symbole.svg'
names = [cmap[ord(c)] for c in text if ord(c) in cmap]  # caractères absents de la police (sous-ensemble latin) ignorés
# crénage GPOS simple (paires) si disponible
def kern(a, b):
    try:
        for lookup in f['GPOS'].table.LookupList.Lookup:
            for st in lookup.SubTable:
                st = getattr(st, 'ExtSubTable', st)
                if getattr(st, 'Format', None) == 1 and hasattr(st, 'PairSet') and a in st.Coverage.glyphs:
                    ps = st.PairSet[st.Coverage.glyphs.index(a)]
                    for pv in ps.PairValueRecord:
                        if pv.SecondGlyph == b and pv.Value1 and getattr(pv.Value1, 'XAdvance', 0):
                            return pv.Value1.XAdvance
                if getattr(st, 'Format', None) == 2 and a in st.Coverage.glyphs:
                    c1 = st.ClassDef1.classDefs.get(a, 0); c2 = st.ClassDef2.classDefs.get(b, 0)
                    v = st.Class1Record[c1].Class2Record[c2].Value1
                    if v and getattr(v, 'XAdvance', 0): return v.XAdvance
    except Exception:
        pass
    return 0
sh = math.tan(math.radians(shear))
x = 0; paths = []; bxs = []
for i, n in enumerate(names):
    bpen = BoundsPen(gs); gs[n].draw(TransformPen(bpen, (1, 0, sh, -1, x, 0)))
    if bpen.bounds: bxs += [bpen.bounds[0], bpen.bounds[2]]
    pen = SVGPathPen(gs)
    # y vers le bas en SVG ; inclinaison : x += sh * y (y vers le haut)
    tp = TransformPen(pen, (1, 0, sh, -1, x, 0))
    gs[n].draw(tp)
    paths.append(pen.getCommands())
    adv = hm[n][0] + track * upm / 1000
    if i + 1 < len(names): adv += kern(n, names[i + 1])
    x += adv
cap = f['OS/2'].sCapHeight
bp = BoundsPen(gs);
d = ' '.join(paths)
x0, x1 = min(bxs), max(bxs); y0, y1 = -cap, 0
W = x1 - x0; H = cap
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.1f} {y0:.1f} {W:.1f} {H:.1f}"><path fill="currentColor" d="{d}"/></svg>\n'
open(out + '-logotype.svg', 'w', encoding='utf-8').write(svg)
# bloc-marque : symbole à la hauteur de capitale × 1.32, espace = 0,42 hauteur de symbole
sym = open(SYM, encoding='utf-8').read()
vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', sym).group(1).split()]
sd = re.search(r' d="([^"]+)"', sym).group(1)
sh_h = cap * 1.32; s = sh_h / vb[3]; sw = vb[2] * s; gap = sh_h * 0.42
oy = -cap - (sh_h - cap) / 2  # symbole centré optiquement sur la hauteur de capitale
lock_w = sw + gap + W
lock = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {oy:.1f} {lock_w:.1f} {sh_h:.1f}">'
        f'<path fill="currentColor" transform="translate(0 {oy:.1f}) scale({s:.5f})" d="{sd}"/>'
        f'<path fill="currentColor" transform="translate({sw + gap - x0:.1f} 0)" d="{d}"/></svg>\n')
open(out + '-bloc.svg', 'w', encoding='utf-8').write(lock)
print('logotype', round(W), 'x', round(H), '| bloc', round(lock_w), 'x', round(sh_h))
