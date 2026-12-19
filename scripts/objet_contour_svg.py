"""Mot en CONTOUR propre et animable (sinon : « les contours du texte sont mal faits, on voit à l'intérieur les
tracés des différentes formes de la lettre »), avec une animation des contours au début.
Cause : une police VARIABLE superpose plusieurs tracés par lettre ; -webkit-text-stroke (et un SVG <text>) les dessine tous.
Solution : instance figée de la police (axes fixés) aux tracés FUSIONNÉS (fontTools, OverlapMode.REMOVE), puis
le mot converti en <path> (un par lettre) → animation de tracé (stroke-dashoffset) lettre par lettre.
usage : python -I tools/objet_contour_svg.py police_variable.woff2 "MOT" sortie.svg [axes wdth=125,wght=200] [approche=-0.02]
  écrit aussi sortie-police.woff2 (l'instance fusionnée, renommée « Contour Instance » pour respecter les licences de
  polices à nom réservé ; utilisable en @font-face pour un contour CSS propre, avec le fichier de licence de la police).
dépendances : fonttools brotli skia-pathops
Animation (site.js du gabarit produit, nom d'ouverture en lettres pleines avec wght=600 : le trait se dessine, puis la
lettre se remplit et le trait s'efface) ; version contour seul : pour chaque path, L = getTotalLength(), stroke-dasharray L L, stroke-dashoffset L → 0
(2,2 s, power2.inOut, décalage 0,09 s par lettre), trait blanc lumineux qui se pose ensuite à 42 % d'opacité ;
stroke-width ≈ 6 unités pour ≈ 1 px à l'écran (pas de vector-effect, sinon les pointillés se calculent mal)."""
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont, OverlapMode
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
src, mot, out = sys.argv[1], sys.argv[2], sys.argv[3]
axes = dict((k, float(v)) for k, v in (a.split('=') for a in (sys.argv[4] if len(sys.argv) > 4 else 'wdth=125,wght=200').split(',')))
appr = float(sys.argv[5]) if len(sys.argv) > 5 else -0.02
f = TTFont(src)
if 'fvar' in f: f = instantiateVariableFont(f, axes, overlap=OverlapMode.REMOVE)
# Licence : l'instance est une version MODIFIÉE de la police ; certaines polices libres réservent leur nom (« Reserved
# Font Name », ex. Mona Sans). On lui donne donc un nom neutre, sans le nom d'origine.
for rec in f['name'].names:
    if rec.nameID in (1, 16, 21): rec.string = 'Contour Instance'
    elif rec.nameID == 4: rec.string = 'Contour Instance'
    elif rec.nameID == 6: rec.string = 'ContourInstance'
    elif rec.nameID == 3: rec.string = 'ContourInstance;modified-instance'
f.flavor = 'woff2'; f.save(out.rsplit('.', 1)[0] + '-police.woff2')
gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm; cap = f['OS/2'].sCapHeight
x = 0; paths = []
for ch in mot:
    g = gs[cmap[ord(ch)]]; pen = SVGPathPen(gs)
    g.draw(TransformPen(pen, (1, 0, 0, -1, x, cap))); paths.append(pen.getCommands())
    x += g.width + appr * upm
W = x - appr * upm; pad = 20
svg = (f'<svg class="intro__svg" viewBox="{-pad} {-pad} {round(W + 2 * pad)} {cap + 2 * pad}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
       + ''.join(f'<path d="{p}"/>' for p in paths) + '</svg>')
open(out, 'w', encoding='utf-8').write(svg); print('écrit', out, 'largeur', round(W), 'hauteur de capitale', cap)
