# Prises Kling : téléchargement, planches image par image, contrôle des extrémités contre les images clés.
# Usage (depuis la racine du projet) : python -I tools/takes.py   (lit work/takes.json : {"P1": [{"id":..., "url":...}], ...})
# Sorties : sources/video/raw/<plan>-<n>.mp4, planches work/sheets/<plan>-<n>.jpg, SSIM des extrémités dans la console.
import json, subprocess, os, sys, shutil, urllib.request
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, 'tools')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))   # « python -I » : le dossier tools/ n'est pas dans sys.path
from outils_media import ffmpeg, duree, infos   # ffmpeg du système, sinon celui du paquet pip imageio-ffmpeg ; pas de ffprobe
ROOT = 'sources/video/raw'; os.makedirs(ROOT, exist_ok=True); os.makedirs('work/sheets', exist_ok=True)
# KF / ENDS : mêmes valeurs que tools/build_film.py (surchargées par work/film-config.json s'il existe)
_C = {'kf': {'A': 'final/A.png', 'B': 'final/B.png', 'C2': 'final/C2-up.png', 'G2': 'final/G2-up.png', 'D2': 'final/D2-up.png', 'E': 'final/E.png'},
      'ends': {'P1': ['A', 'B'], 'P2': ['B', 'C2'], 'P3': ['C2', 'G2'], 'P4': ['G2', 'D2'], 'P5': ['D2', 'E']}}
import os as _os
if _os.path.exists('work/film-config.json'): _C.update(json.load(open('work/film-config.json', encoding='utf-8')))
KF = _C['kf']; ENDS = {k: tuple(v) for k, v in _C['ends'].items()}
takes = json.load(open('work/takes.json', encoding='utf-8'))

def lum(im, size=(480, 270)):
    return np.asarray(im.convert('L').resize(size, Image.LANCZOS)).astype(float)
def ssim(a, b):
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    ma, mb = a.mean(), b.mean(); va, vb = a.var(), b.var(); cov = ((a - ma) * (b - mb)).mean()
    return ((2 * ma * mb + c1) * (2 * cov + c2)) / ((ma ** 2 + mb ** 2 + c1) * (va + vb + c2))
def frame(path, t):
    out = subprocess.run([ffmpeg(), '-v', 'error', '-ss', str(t), '-i', path, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    from io import BytesIO
    return Image.open(BytesIO(out)).convert('RGB')
def dur(path):
    return duree(path)   # durée du fichier (comme ffprobe format=duration)
def telecharge(url, path):
    if shutil.which('curl'): subprocess.run(['curl', '-s', '-o', path, url], check=True)
    else:   # sans curl : la bibliothèque standard de Python
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as r, open(path, 'wb') as f: shutil.copyfileobj(r, f)

for shot, lst in takes.items():
    a, b = ENDS[shot]
    ka, kb = Image.open('sources/keyframes/' + KF[a]).convert('RGB'), Image.open('sources/keyframes/' + KF[b]).convert('RGB')
    for k, t in enumerate(lst):
        path = f'{ROOT}/{shot}-{k + 1}.mp4'
        if not os.path.exists(path):
            telecharge(t['url'], path)
        d = dur(path)
        f0, f1 = frame(path, 0), frame(path, max(0, d - 0.12))
        s0, s1 = ssim(lum(f0), lum(ka)), ssim(lum(f1), lum(kb))
        info = infos(path)   # largeur,hauteur,cadence,images
        print(f'{shot}-{k + 1} {t["id"][:8]} durée {d:.2f}s [{info}] SSIM début/{a} {s0:.3f}  fin/{b} {s1:.3f}')
        # planche : 12 images régulières + image clé de début et de fin aux deux bouts
        n = 12; ims = [ka] + [frame(path, min(d * i / (n - 1), d - 0.12)) for i in range(n)] + [kb]
        tw, th = 384, 216
        sheet = Image.new('RGB', (tw * 7 + 6 * 4, th * 2 + 4), (30, 30, 30))
        for i, im in enumerate(ims):
            x, y = (i % 7) * (tw + 4), (i // 7) * (th + 4)
            sheet.paste(im.resize((tw, th), Image.LANCZOS), (x, y))
            ImageDraw.Draw(sheet).text((x + 6, y + 4), (f'clé {a}' if i == 0 else f'clé {b}' if i == len(ims) - 1 else f'{d * (i - 1) / (n - 1):.1f}s'), fill=(255, 255, 0))
        sheet.save(f'work/sheets/{shot}-{k + 1}.jpg', quality=85)
