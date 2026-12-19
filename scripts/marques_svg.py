# Mots-symboles de marques en SVG blanc (vectoriel), composés avec des polices classiques installées sur l'ordinateur
# (macOS : Futura, Didot, Bodoni, Baskerville, Big Caslon, Helvetica Neue, Optima). Aucun fichier de logo téléchargé.
# Sous Windows et Linux (ou si une police manque), chaque style prend une police de repli proche (Windows : Century Gothic,
# Bahnschrift, Georgia, Times New Roman, Segoe UI, Arial… ; Linux : URW, DejaVu, Liberation, Noto s'ils sont présents),
# puis, en dernier recours, Archivo livrée avec le gabarit (assets/fonts/) : le script ne s'arrête jamais faute de police.
# Sert au carrousel de marques du gabarit marque (index.html). Mettre les VRAIS clients du site ; la liste par défaut
# ci-dessous ne contient que des noms fictifs (contenu modèle).
# Usage (depuis la racine du projet) : .venv/bin/python -I tools/marques_svg.py [marques.json | -] [dossier=assets/img/marques]
#   (Windows : .venv/Scripts/python au lieu de .venv/bin/python)
#   marques.json = [["slug", "TEXTE", "police", interlettrage, étirement], …] ; police = une clé de F ci-dessous ;
#   interlettrage en part de la hauteur de capitale ; étirement horizontal (1 = aucun).
# Sorties : <dossier>/<slug>.svg (hauteur = hauteur de capitale) et <dossier>/marques.json (slug, nom, hauteur relative h).
import os
from fontTools.ttLib import TTCollection, TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

S = '/System/Library/Fonts/Supplemental/'
# Par style : polices dans l'ordre de préférence. (chemin absolu ou nom de fichier cherché dans les dossiers de polices du
# système, numéro dans un .ttc, réglages d'une police variable). Les polices du Mac d'abord (rendu d'origine).
SANS_M = [('gothic.ttf', 0, None), ('bahnschrift.ttf', 0, {'wght': 400}), ('segoeui.ttf', 0, None), ('arial.ttf', 0, None),
          ('URWGothic-Book.otf', 0, None), ('DejaVuSans.ttf', 0, None), ('LiberationSans-Regular.ttf', 0, None), ('NotoSans-Regular.ttf', 0, None)]
SANS_B = [('gothicb.ttf', 0, None), ('bahnschrift.ttf', 0, {'wght': 700}), ('segoeuib.ttf', 0, None), ('arialbd.ttf', 0, None),
          ('URWGothic-Demi.otf', 0, None), ('DejaVuSans-Bold.ttf', 0, None), ('LiberationSans-Bold.ttf', 0, None), ('NotoSans-Bold.ttf', 0, None)]
SERIF_R = [('bod_r.ttf', 0, None), ('georgia.ttf', 0, None), ('times.ttf', 0, None),
           ('NotoSerifDisplay-Regular.ttf', 0, None), ('DejaVuSerif.ttf', 0, None), ('LiberationSerif-Regular.ttf', 0, None),
           ('NimbusRoman-Regular.otf', 0, None), ('NotoSerif-Regular.ttf', 0, None)]
SERIF_B = [('bod_b.ttf', 0, None), ('georgiab.ttf', 0, None), ('timesbd.ttf', 0, None),
           ('NotoSerifDisplay-Bold.ttf', 0, None), ('DejaVuSerif-Bold.ttf', 0, None), ('LiberationSerif-Bold.ttf', 0, None),
           ('NimbusRoman-Bold.otf', 0, None), ('NotoSerif-Bold.ttf', 0, None)]
HELV_B = [('arialbd.ttf', 0, None), ('segoeuib.ttf', 0, None),
          ('NimbusSans-Bold.otf', 0, None), ('LiberationSans-Bold.ttf', 0, None), ('DejaVuSans-Bold.ttf', 0, None), ('NotoSans-Bold.ttf', 0, None)]
HELV_M = [('arial.ttf', 0, None), ('segoeui.ttf', 0, None),
          ('NimbusSans-Regular.otf', 0, None), ('LiberationSans-Regular.ttf', 0, None), ('DejaVuSans.ttf', 0, None), ('NotoSans-Regular.ttf', 0, None)]
ARCHIVO = lambda wght: [('archivo-normal-latin.woff2', 0, {'wght': wght, 'wdth': 100})]   # gabarit : dernier recours
F = {
    'futura-m': [(S + 'Futura.ttc', 0, None)] + SANS_M + ARCHIVO(500),
    'futura-b': [(S + 'Futura.ttc', 2, None)] + SANS_B + ARCHIVO(700),
    'didot': [(S + 'Didot.ttc', 0, None)] + SERIF_R + ARCHIVO(400),
    'didot-b': [(S + 'Didot.ttc', 2, None)] + SERIF_B + ARCHIVO(700),
    'bodoni': [(S + 'Bodoni 72.ttc', 0, None)] + SERIF_R + ARCHIVO(400),
    'bodoni-b': [(S + 'Bodoni 72.ttc', 2, None)] + SERIF_B + ARCHIVO(700),
    'bask-sb': [(S + 'Baskerville.ttc', 4, None), ('baskvill.ttf', 0, None), ('NotoSerif-SemiBold.ttf', 0, None)] + SERIF_B[1:] + ARCHIVO(600),
    'caslon': [(S + 'BigCaslon.ttf', 0, None), ('georgia.ttf', 0, None), ('times.ttf', 0, None), ('C059-Roman.otf', 0, None)] + SERIF_R[3:] + ARCHIVO(500),
    'helv-b': [('/System/Library/Fonts/HelveticaNeue.ttc', 1, None)] + HELV_B + ARCHIVO(700),
    'helv-m': [('/System/Library/Fonts/HelveticaNeue.ttc', 10, None)] + HELV_M + ARCHIVO(500),
    'optima': [('/System/Library/Fonts/Optima.ttc', 0, None), ('candara.ttf', 0, None), ('segoeui.ttf', 0, None), ('calibri.ttf', 0, None),
               ('NotoSans-Regular.ttf', 0, None), ('DejaVuSans.ttf', 0, None), ('LiberationSans-Regular.ttf', 0, None)] + ARCHIVO(500),
}
# slug, texte, police, interlettrage (part de la hauteur de capitale), étirement horizontal — noms FICTIFS par défaut
MARQUES = [
    ('maison-verlaine', 'MAISON VERLAINE', 'futura-m', .16, 1.0),
    ('nordlane', 'NORDLANE', 'didot-b', .02, 1.0),
    ('atelier-brume', 'ATELIER BRUME', 'futura-m', .22, 1.06),
    ('ferval', 'FERVAL', 'bodoni', .14, 1.0),
    ('aubrac', 'AUBRAC', 'helv-m', .10, 1.0),
    ('quarto', 'QUARTO', 'helv-b', .02, 1.22),
    ('valmore', 'VALMORE', 'helv-b', .06, 1.0),
    ('lunesse', 'LUNESSE', 'bodoni-b', .10, 1.0),
    ('orselle', 'ORSELLE', 'caslon', .16, 1.0),
    ('sevrin', 'SÉVRIN', 'optima', .14, 1.0),
    ('castel-noir', 'CASTEL NOIR', 'didot', .20, 1.0),
    ('delorme', 'DELORME', 'helv-m', .26, 1.32),
]
import sys, json
if len(sys.argv) > 1 and sys.argv[1] != '-': MARQUES = [tuple(m) for m in json.load(open(sys.argv[1], encoding='utf-8'))]
DOSSIER = sys.argv[2] if len(sys.argv) > 2 else 'assets/img/marques'
ICI = os.path.dirname(os.path.abspath(__file__))
def dossiers_polices():
    """Dossiers de polices du système (macOS, Windows, Linux), puis ceux du projet et du skill (Archivo)."""
    home = os.path.expanduser('~')
    win = os.environ.get('WINDIR', 'C:/Windows')
    local = os.environ.get('LOCALAPPDATA', os.path.join(home, 'AppData', 'Local'))
    return ['/System/Library/Fonts', '/System/Library/Fonts/Supplemental', '/Library/Fonts', os.path.join(home, 'Library', 'Fonts'),
            os.path.join(win, 'Fonts'), os.path.join(local, 'Microsoft', 'Windows', 'Fonts'),
            '/usr/share/fonts', '/usr/local/share/fonts', os.path.join(home, '.local', 'share', 'fonts'), os.path.join(home, '.fonts'),
            'assets/fonts', os.path.join(ICI, '..', 'assets', 'fonts'), os.path.join(ICI, '..', 'template', 'marque', 'assets', 'fonts'),
            os.path.join(home, '.claude', 'skills', '3d-premium-website', 'template', 'marque', 'assets', 'fonts')]
_index = None
def cherche(nom):
    """Chemin d'une police : chemin absolu existant, ou nom de fichier trouvé (sans tenir compte des majuscules)."""
    global _index
    if os.path.isabs(nom): return nom if os.path.isfile(nom) else None
    if _index is None:
        _index = {}
        for d in dossiers_polices():
            for racine, _, fichiers in os.walk(d):
                for fi in fichiers: _index.setdefault(fi.lower(), os.path.join(racine, fi))
    return _index.get(nom.lower())

cache = {}
def charge(p, i):
    if (p, i) not in cache:
        try: cache[(p, i)] = TTCollection(p).fonts[i] if p.lower().endswith('.ttc') else TTFont(p)
        except Exception: cache[(p, i)] = None   # fichier illisible : on passe au suivant
    return cache[(p, i)]
def font(key, txt):
    """Première police du style qui existe et contient toutes les lettres du texte (sinon la première qui existe)."""
    trouvees = []
    for nom, i, reglages in F[key]:
        p = cherche(nom)
        f = charge(p, i) if p else None
        if f is None: continue
        cmap = f.getBestCmap() or {}
        complet = all(ord(ch) in cmap for ch in txt if ch != ' ')
        trouvees.append((f, reglages, os.path.basename(p), complet))
        if complet: break
    if not trouvees: raise SystemExit(f'Aucune police pour le style {key} (même pas Archivo dans assets/fonts/).')
    choix = next((t for t in trouvees if t[3]), trouvees[0])
    if choix[2] != os.path.basename(F[key][0][0]): print(f'  ({key} : police de repli {choix[2]})')
    return choix[0], choix[1]

os.makedirs(DOSSIER, exist_ok=True)
out = []
for slug, txt, fk, track, stretch in MARQUES:
    f, reglages = font(fk, txt)
    gs = f.getGlyphSet(location=reglages) if (reglages and 'fvar' in f) else f.getGlyphSet()
    cmap = f.getBestCmap()
    cap = getattr(f['OS/2'], 'sCapHeight', 0) or f['head'].unitsPerEm * .7
    pen = SVGPathPen(gs); bp = BoundsPen(gs)
    x = 0
    for ch in txt:
        g = cmap.get(ord(ch))
        if not g: continue
        adv = gs[g].width   # chasse du caractère (celle de la graisse choisie pour une police variable)
        if ch != ' ':
            t = (stretch, 0, 0, -1, x * stretch, cap)       # y vers le bas, origine en haut de la capitale
            gs[g].draw(TransformPen(pen, t)); gs[g].draw(TransformPen(bp, t))
        x += adv + track * cap
    x0, y0, x1, y1 = bp.bounds
    w, h = x1 - x0, y1 - y0
    d = pen.getCommands()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" role="img" aria-label="{txt.title()}">'
           f'<path fill="#fff" d="{d}"/></svg>')
    open(f'{DOSSIER}/{slug}.svg', 'w', encoding='utf-8').write(svg)
    out.append({'slug': slug, 'nom': txt.title(), 'h': round(h / cap, 3)})   # h = hauteur du SVG en hauteurs de capitale
    print(f'{slug:16} {w / h:5.2f} : 1  (hauteur {h / cap:.2f} capitale)')
json.dump(out, open(f'{DOSSIER}/marques.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
