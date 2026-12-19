"""Branche objet/scène — garde EXACTEMENT la même échelle pendant un plan (sinon : « effet de dézoom pas smooth,
possible que ça ait exactement la même échelle ? »).
Cas typique : la révélation part d'une image rapprochée (×1,10) pour que la caméra recule ; le recul se voit et saute.
Méthode : chaque image est recalée sur la DERNIÈRE image du plan (ECC affine sur les contours d'images éclaircies,
gamma 0,35 → marche aussi sur les images presque noires), paramètres lissés dans le temps (gaussienne sigma 4), puis
recadrage. Bords révélés = noir (à cacher par le fondu du plateau). Garder ensuite l'affiche du site = 1re image du film
corrigé (sinon gros dézoom au premier défilement).
usage : python -I tools/objet_stabilise.py plan.mp4 plan_fixe.mp4
sortie : plan_fixe.mp4 (même nombre d'images, échelle constante).
"""
import sys, json, subprocess, tempfile, os, cv2, numpy as np
sys.path.append(os.path.dirname(os.path.abspath(__file__)))   # « python -I » : le dossier tools/ n'est pas dans sys.path
from outils_media import ffmpeg   # ffmpeg du système, sinon celui du paquet pip imageio-ffmpeg ; pas de ffprobe
src, dst = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src); F = []
while True:
    ok, f = cap.read()
    if not ok: break
    F.append(f)
h, w = F[0].shape[:2]; sw, sh = 956, round(956 * h / w)
def prep(f):
    g = cv2.cvtColor(cv2.resize(f, (sw, sh)), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g = np.power(g, 0.35)
    gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
    e = cv2.GaussianBlur(np.sqrt(gx * gx + gy * gy), (0, 0), 2)
    return e / (e.max() + 1e-6)
ref = prep(F[-1]); W = np.eye(2, 3, dtype=np.float32); P = [None] * len(F)
crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6)
for i in range(len(F) - 1, -1, -1):
    try: cc, W = cv2.findTransformECC(ref, prep(F[i]), W, cv2.MOTION_AFFINE, crit, None, 5)
    except cv2.error: cc = -1
    P[i] = W.ravel().astype(np.float64).copy()
    if i % 20 == 0: print('image', i, 'corrélation', round(cc, 3), 'échelle', round(float(np.sqrt(abs(W[0, 0] * W[1, 1] - W[0, 1] * W[1, 0]))), 4))
P = np.array(P)
k = np.exp(-0.5 * (np.arange(-12, 13) / 4.0) ** 2); k /= k.sum()
Ps = np.stack([np.convolve(np.pad(P[:, j], 12, mode='edge'), k, mode='same')[12:-12] for j in range(6)], 1)
Ps[-1] = [1, 0, 0, 0, 1, 0]
tmp = os.path.join(tempfile.mkdtemp(), 'fixe.avi')
vw = cv2.VideoWriter(tmp, cv2.VideoWriter_fourcc(*'FFV1'), 24, (w, h))
for i, f in enumerate(F):
    M = Ps[i].reshape(2, 3).copy(); M[:, 2] *= w / sw
    vw.write(cv2.warpAffine(f, M.astype(np.float32), (w, h), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderValue=(0, 0, 0)))
vw.release()
subprocess.check_call([ffmpeg(), '-nostdin', '-loglevel', 'error', '-y', '-i', tmp, '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', dst])
print('écrit', dst)
