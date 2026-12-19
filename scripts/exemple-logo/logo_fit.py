# EXEMPLE (symbole en forme de F) : ajustement paramétrique (droites + congés circulaires) d'un symbole en F contre son PNG.
# À ne réutiliser que pour redessiner à la main un logo géométrique quand logo_vectorise.py ne suffit pas (recouvrement < 0,99) :
# garder la méthode (rendu suréchantillonné ×4 comparé aux niveaux de gris, optimisation des paramètres), réécrire la géométrie.
# Reconstruit le symbole d’exemple en géométrie exacte (droites + congés circulaires) et le compare au fichier fourni.
# Usage : python -I tools/logo_fit.py sources/ref/logo.png assets/img/marque-symbole.svg [paramètre=valeur ...]
# Sorties : le SVG (fill currentColor) et <sortie>_diff.png (écarts avec le fichier fourni).
import sys, math, numpy as np
from PIL import Image, ImageDraw
SRC, OUT = sys.argv[1], sys.argv[2]
P = dict(top=282, bar=497, mid=711, bot=925.5, xl=298, xj=520, xr_top=1090, xr_low=820,
         sA=0.2930, sB=0.632, r_out=150, r_in=80, r_end=26, r_low=26)
if len(sys.argv) > 3:
    for kv in sys.argv[3:]:
        k, v = kv.split('='); P[k] = float(v)

def fillet(Pc, d1, d2, r):
    """Corner Pc, d1 = unit dir from corner along incoming edge (backwards), d2 = unit dir along outgoing edge.
    Returns tangent points t1, t2 and arc sweep flag info."""
    d1 = np.array(d1)/np.linalg.norm(d1); d2 = np.array(d2)/np.linalg.norm(d2)
    ang = math.acos(np.clip(np.dot(d1, d2), -1, 1))
    t = r/math.tan(ang/2)
    return np.array(Pc)+d1*t, np.array(Pc)+d2*t

def shapes(P):
    A, B = P['sA'], P['sB']
    xL = lambda y: P['xl'] + A*(P['mid']-y)            # bord gauche du fût
    xS = lambda y: P['xj'] + A*(P['mid']-y)            # bord droit du fût = bord gauche du bas
    xRt = lambda y: P['xr_top'] - B*(y-P['top'])       # extrémité droite de la barre
    xRl = lambda y: P['xr_low'] - B*(y-P['mid'])       # extrémité droite du bas
    # haut : coins (sens horaire) : TL(arrondi), TR, BR barre(arrondi), coin rentrant(arrondi), bas fût droite, bas fût gauche
    TL = (xL(P['top']), P['top']); TR = (P['xr_top'], P['top'])
    BRb = (xRt(P['bar']), P['bar']); IN = (xS(P['bar']), P['bar'])
    SBR = (P['xj'], P['mid']); SBL = (P['xl'], P['mid'])
    up = []
    def seg(pts): up.extend(pts)
    # contour en points denses pour le rendu de contrôle + chemin SVG
    path = []
    def arc_pts(t1, t2, Pc, r, n=40):
        # cercle tangent : centre = point à distance r des deux bords, côté intérieur
        bis = (t1-Pc)/np.linalg.norm(t1-Pc) + (t2-Pc)/np.linalg.norm(t2-Pc); bis/=np.linalg.norm(bis)
        h = math.sqrt(np.linalg.norm(t1-Pc)**2 + r*r)
        C = Pc + bis*h
        a1 = math.atan2(*(t1-C)[::-1]); a2 = math.atan2(*(t2-C)[::-1])
        da = (a2-a1+math.pi)%(2*math.pi)-math.pi
        return [C+r*np.array([math.cos(a1+da*i/n), math.sin(a1+da*i/n)]) for i in range(n+1)], C, da
    def build(corners):
        pts=[]; svg=[]
        N=len(corners)
        for i,(Pc,r) in enumerate(corners):
            Pc=np.array(Pc,float)
            prv=np.array(corners[i-1][0],float); nxt=np.array(corners[(i+1)%N][0],float)
            if r<=0:
                pts.append(Pc); svg.append(('L',Pc)); continue
            t1,t2=fillet(Pc,prv-Pc,nxt-Pc,r)
            ap,C,da=arc_pts(t1,t2,Pc,r)
            pts+=ap; svg.append(('L',t1)); svg.append(('A',t2,r,1 if da>0 else 0))
        return pts,svg
    upper=[(TL,P['r_out']),(TR,0),(BRb,P['r_end']),(IN,-P['r_in']),(SBR,0),(SBL,0)]
    lower=[((P['xj'],P['mid']),0),((P['xr_low'],P['mid']),0),((xRl(P['bot']),P['bot']),P['r_low']),((xS(P['bot']),P['bot']),0)]
    return [build([(c,abs(r)) for c,r in upper]), build(lower)]

def render(sh, W, H):
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im)
    for pts,_ in sh: d.polygon([tuple(p) for p in pts], fill=255)
    return np.asarray(im)>127

src=np.asarray(Image.open(SRC).convert('L'))>120
H,W=src.shape
sh=shapes(P); rec=render(sh,W,H)
inter=(src&rec).sum(); uni=(src|rec).sum()
print('IoU %.4f  manquants %d  en trop %d' % (inter/uni, (src&~rec).sum(), (rec&~src).sum()))
diff=np.zeros((H,W,3),np.uint8); diff[src&rec]=(120,120,120); diff[src&~rec]=(255,60,60); diff[rec&~src]=(60,160,255)
Image.fromarray(diff).save(OUT.replace('.svg','_diff.png'))
# SVG dans un carré centré
xs=[p[0] for s in sh for p in s[0]]; ys=[p[1] for s in sh for p in s[0]]
x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
def fmt(svg):
    out=[]; first=True
    for it in svg:
        p=it[1]-np.array([x0,y0])
        if it[0]=='L': out.append(('M' if first else 'L')+'%.2f %.2f'%tuple(p)); first=False
        else: out.append('A%.2f %.2f 0 0 %d %.2f %.2f'%(it[2],it[2],it[3],*p))
    return ' '.join(out)+' Z'
d=' '.join(fmt(s[1]) for s in sh)
open(OUT,'w', encoding='utf-8').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.2f %.2f"><path fill="currentColor" d="%s"/></svg>\n'%(x1-x0,y1-y0,d))
print('viewBox %.1f x %.1f' % (x1-x0, y1-y0))
