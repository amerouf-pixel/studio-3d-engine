# Mesure le décalage géométrique entre la dernière image Kling de chaque plan et l'image clé de fin
# (et entre la première image et l'image clé de début) : échelle + translation (+ petite rotation),
# recherche exhaustive sur images réduites, score = corrélation des contours.
# Usage (depuis la racine du projet) : python -I tools/align.py   (lit work/choix.json, écrit work/align.json)
# Sert à vérifier qu'un dédoublement aux jonctions vient du montage et non d'un décalage des fins Kling.
import json, subprocess, os, sys, numpy as np
sys.path.append(os.path.dirname(os.path.abspath(__file__)))   # « python -I » : le dossier tools/ n'est pas dans sys.path
from outils_media import ffmpeg   # ffmpeg du système, sinon celui du paquet pip imageio-ffmpeg ; pas de ffprobe
from PIL import Image, ImageFilter
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')   # Windows : flèches et symboles dans la console
W, H = 960, 540
# KF / ENDS : mêmes valeurs que tools/build_film.py (surchargées par work/film-config.json s'il existe)
_C = {'kf': {'A': 'final/A.png', 'B': 'final/B.png', 'C2': 'final/C2-up.png', 'G2': 'final/G2-up.png', 'D2': 'final/D2-up.png', 'E': 'final/E.png'},
      'ends': {'P1': ['A', 'B'], 'P2': ['B', 'C2'], 'P3': ['C2', 'G2'], 'P4': ['G2', 'D2'], 'P5': ['D2', 'E']}}
import os as _os
if _os.path.exists('work/film-config.json'): _C.update(json.load(open('work/film-config.json', encoding='utf-8')))
KF = _C['kf']; ENDS = {k: tuple(v) for k, v in _C['ends'].items()}
choix = json.load(open('work/choix.json', encoding='utf-8'))

def frames(path):
    raw = subprocess.run([ffmpeg(), '-v', 'error', '-i', path, '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
def edges(a):
    im = Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
    g = np.asarray(im).astype(np.float32)
    gx = np.zeros_like(g); gy = np.zeros_like(g); gx[:, 1:-1] = g[:, 2:] - g[:, :-2]; gy[1:-1] = g[2:] - g[:-2]
    e = np.hypot(gx, gy); return (e - e.mean()) / (e.std() + 1e-6)
def warp(a, s, dx, dy, rot=0.0):
    # transformation autour du centre : x' = s·R·(x − c) + c + d
    im = Image.fromarray(a.astype(np.float32), mode='F')
    c = np.array([W / 2, H / 2]); th = np.radians(rot)
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]) * s
    Ri = np.linalg.inv(R)
    off = c - Ri @ (c + np.array([dx, dy]))
    return np.asarray(im.transform((W, H), Image.AFFINE, (Ri[0, 0], Ri[0, 1], off[0], Ri[1, 0], Ri[1, 1], off[1]), resample=Image.BILINEAR))
def score(a, b):
    m = slice(30, -30)
    return float((a[m, m] * b[m, m]).mean())
def ssim(a, b):
    a = a[30:-30, 30:-30]; b = b[30:-30, 30:-30]; c1, c2 = 6.5025, 58.5225; ma, mb = a.mean(), b.mean()
    return ((2 * ma * mb + c1) * (2 * ((a - ma) * (b - mb)).mean() + c2)) / ((ma ** 2 + mb ** 2 + c1) * (a.var() + b.var() + c2))
def best(src, ref):
    er = edges(ref); bestv = (-1, 1, 0, 0, 0)
    for s in np.arange(0.94, 1.061, 0.01):
        for dx in range(-24, 25, 3):
            for dy in range(-24, 25, 3):
                v = score(edges(warp(src, s, dx, dy)), er) if False else None
    # recherche grossière puis fine (plus rapide : on déforme les contours, pas l'image)
    es = edges(src)
    for s in np.arange(0.93, 1.071, 0.01):
        for dx in range(-30, 31, 3):
            for dy in range(-30, 31, 3):
                v = score(warp(es, s, dx, dy), er)
                if v > bestv[0]: bestv = (v, s, dx, dy, 0.0)
    v0, s0, x0, y0, _ = bestv
    for s in np.arange(s0 - 0.008, s0 + 0.0081, 0.002):
        for dx in np.arange(x0 - 2.5, x0 + 2.6, 0.5):
            for dy in np.arange(y0 - 2.5, y0 + 2.6, 0.5):
                for rot in (-0.6, -0.3, 0.0, 0.3, 0.6):
                    v = score(warp(es, s, dx, dy, rot), er)
                    if v > bestv[0]: bestv = (v, s, dx, dy, rot)
    return bestv

out = {}
for shot, path in choix.items():
    fr = frames(path)
    a, b = ENDS[shot]
    ka = np.asarray(Image.open('sources/keyframes/' + KF[a]).convert('L').resize((W, H), Image.LANCZOS)).astype(np.float32)
    kb = np.asarray(Image.open('sources/keyframes/' + KF[b]).convert('L').resize((W, H), Image.LANCZOS)).astype(np.float32)
    last, first = fr[-1], fr[0]
    v, s, dx, dy, rot = best(last, kb)
    al = warp(last, s, dx, dy, rot)
    vf, sf, dxf, dyf, rotf = best(first, ka)
    # vitesse de la caméra en fin de plan (déplacement moyen entre images, pour juger si un recalage passera inaperçu)
    sp = np.abs(fr[-1] - fr[-9]).mean() / 8
    out[shot] = dict(end=dict(s=round(float(s), 4), dx=round(float(dx) * 2, 1), dy=round(float(dy) * 2, 1), rot=rot),
                     start=dict(s=round(float(sf), 4), dx=round(float(dxf) * 2, 1), dy=round(float(dyf) * 2, 1), rot=rotf))
    print(f'{shot} fin → {b} : échelle {s:.3f}, décalage {dx*2:+.0f},{dy*2:+.0f} px (1920), rotation {rot:+.1f}° | SSIM brut {ssim(last, kb):.3f} → recalé {ssim(al, kb):.3f}'
          f' || début ← {a} : échelle {sf:.3f}, {dxf*2:+.0f},{dyf*2:+.0f} px, SSIM {ssim(first, ka):.3f} | mouvement fin {sp:.2f}')
json.dump(out, open('work/align.json', 'w', encoding='utf-8'), indent=1)
