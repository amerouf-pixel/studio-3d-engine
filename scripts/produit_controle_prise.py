# Gabarit produit — contrôle d'une prise Kling : planche de 12 images, ressemblance début/fin avec les images clés (corrélation sur les
# contours, image clé étirée en 16:9 comme Kling le fait), et pics d'écart image à image (saut, morphing).
# Usage : python -I tools/produit_controle_prise.py prise.mp4 cle_debut.png cle_fin.png sortie_planche.jpg
# Sorties : la planche (JPEG) et une ligne de mesures dans la console.
import sys, os, cv2, numpy as np
from PIL import Image, ImageDraw
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')   # Windows : flèches et symboles dans la console
src, k0, k1, out = sys.argv[1:5]
cap = cv2.VideoCapture(src); F = []
while True:
    ok, f = cap.read()
    if not ok: break
    F.append(f)
n = len(F); h, w = F[0].shape[:2]
def g(a): return cv2.GaussianBlur(cv2.cvtColor(cv2.resize(a, (960, 540)), cv2.COLOR_BGR2GRAY).astype(np.float32), (3, 3), 0)
def corr(a, b):
    a = cv2.Laplacian(g(a), cv2.CV_32F); b = cv2.Laplacian(g(b), cv2.CV_32F)
    a -= a.mean(); b -= b.mean(); return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))
def lum(a): return g(a).mean()
K0 = cv2.resize(cv2.imread(k0), (w, h)); K1 = cv2.resize(cv2.imread(k1), (w, h))
c0, c1 = corr(F[0], K0), corr(F[-1], K1)
d = [float(np.mean(np.abs(g(F[i]) - g(F[i - 1])))) for i in range(1, n)]
med = float(np.median(d)); pics = [(i + 1, round(x / max(med, 1e-6), 1)) for i, x in enumerate(d) if x > 3 * med and x > 1.0]
print(f'{os.path.basename(src)} : {n} images {w}×{h} | début≈clé {c0:.3f}  fin≈clé {c1:.3f} | lum début {lum(F[0]):.1f}/{lum(K0):.1f} fin {lum(F[-1]):.1f}/{lum(K1):.1f} | écart médian {med:.2f} | pics {pics[:8] or "aucun"}')
idx = np.linspace(0, n - 1, 12).round().astype(int)
T = 480; th = round(T * h / w)
sheet = Image.new('RGB', (T * 4, (th + 18) * 3), (12, 12, 12)); dr = ImageDraw.Draw(sheet)
for j, i in enumerate(idx):
    im = Image.fromarray(cv2.cvtColor(cv2.resize(F[i], (T, th)), cv2.COLOR_BGR2RGB))
    x, y = (j % 4) * T, (j // 4) * (th + 18)
    sheet.paste(im, (x, y)); dr.text((x + 6, y + th + 3), f'image {i}', fill=(200, 200, 200))
sheet.save(out, quality=85)
