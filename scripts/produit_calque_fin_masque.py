# Gabarit produit — calques détourés de la DERNIÈRE image du film (relais vidéo → calque invisible), avec le masque EXACT
# de la maquette 3D (exemple : K7 = vue du dessus, c7 = calques de fin).
# 1. dernière image telle que le navigateur la décode (BT.709, plage TV → PC) ;
# 2. recalage de l'image clé K7 sur cette image (ECC affine) → masques produit / pièces tournantes / centres des axes recalés ;
# 3. c7.webp (produit entier) et c7-sans.webp (sans les pièces tournantes, centres gardés) à la taille du film.
# Usage : python -I tools/produit_calque_fin_masque.py film_scroll.mp4 index_derniere K7.png masque.png masque_pieces.png "x,y;x,y…(px 1920)" dossier
#   centres des axes de rotation en px d'une image 1920 de large (work/render/_proj.json de produit_previz.mjs).
# Sorties : dossier/c7.webp et dossier/c7-sans.webp ; dans la console, la qualité du recalage et les centres en %
#   (à recopier dans les --x/--y des .disque de index.html). Les pièces ne sont retirées que dans le cercle de chaque axe de rotation.
import sys, subprocess, tempfile, os, json, cv2, numpy as np
sys.path.append(os.path.dirname(os.path.abspath(__file__)))   # « python -I » : le dossier tools/ n'est pas dans sys.path
from outils_media import ffmpeg   # ffmpeg du système, sinon celui du paquet pip imageio-ffmpeg ; pas de ffprobe
from PIL import Image
film, idx, cle, mp, pp, cents, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], sys.argv[7]
png = os.path.join(tempfile.mkdtemp(), 'fin.png')
subprocess.check_call([ffmpeg(), '-nostdin', '-loglevel', 'error', '-y', '-i', film, '-vf',
                       f'select=eq(n\\,{idx}),scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24', '-frames:v', '1', png])
fin = np.asarray(Image.open(png).convert('RGB')); H, W = fin.shape[:2]
T = cv2.resize(cv2.imread(cle), (W, H), interpolation=cv2.INTER_AREA)
def prep(a): g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255; return np.power(g, 0.45)
A = prep(cv2.cvtColor(fin, cv2.COLOR_RGB2BGR)); B = prep(T)
M = np.eye(2, 3, dtype=np.float32)
cc, M = cv2.findTransformECC(A, B, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 400, 1e-7), None, 5)
print('corrélation fin du film / K7', round(cc, 4), '| décalage', np.round(M[:, 2], 2).tolist(), '| échelle', round(float(np.sqrt(abs(np.linalg.det(M[:, :2])))), 4))
def masque(p, d, blur=1.4):
    a = cv2.resize(cv2.imread(p, 0), (W, H), interpolation=cv2.INTER_LINEAR)
    a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP)
    a = (a > 128).astype(np.uint8) * 255
    if d: a = cv2.dilate(a, np.ones((2 * d + 1, 2 * d + 1), np.uint8))
    return cv2.GaussianBlur(a, (0, 0), blur).astype(np.float32) / 255
k = W / 1920
alpha = masque(mp, 2); pieces = masque(pp, 5)
Mi = cv2.invertAffineTransform(M)
centres = []
zone = np.zeros((H, W), np.float32)
for c in cents.split(';'):
    x, y = (float(v) * k for v in c.split(','))
    X, Y = Mi @ np.array([x, y, 1.0])
    centres.append((round(X / W * 100, 2), round(Y / H * 100, 2)))
    cv2.circle(pieces, (round(X), round(Y)), round(26 * k), 0, -1, lineType=cv2.LINE_AA)
    cv2.circle(zone, (round(X), round(Y)), round(184 * k), 1, -1, lineType=cv2.LINE_AA)
# les pièces tournantes n'existent que dans le cercle de chaque axe : hors de ces cercles, le masque des pièces de la
# maquette peut aussi prendre un joint du corps (bande transparente en travers du corps = « produit coupé en deux »)
pieces = pieces * zone
for name, a in (('c7', alpha), ('c7-sans', alpha * (1 - pieces))):
    Image.fromarray(np.dstack([fin, (np.clip(a, 0, 1) * 255).astype(np.uint8)]), 'RGBA').save(f'{out}/{name}.webp', quality=90, method=6)
print(json.dumps({'centres_pourcent': centres}))
