# Monte le film à partir des prises Kling retenues. À lancer depuis la racine du projet : python -I tools/build_film.py
# Entrées : work/choix.json ({"P1": "sources/video/raw/P1-1.mp4", …}) + work/film-config.json (facultatif, voir CONFIG).
# Pour chaque plan :
#  - images extraites à 24 i/s en 1920×1080 ;
#  - raccord SANS dédoublement : aucune fin de plan n'est fondue vers une image clé fixe (la caméra Kling bouge encore,
#    le fondu crée des images « en double ») ; seules les 5 premières images d'un plan partent de la
#    dernière image RÉELLE du plan précédent → jonctions identiques au pixel (work/raccords.txt, SSIM 1,000) ;
#  - table « défilement → temps » (remap) calculée sur le mouvement réel image par image : vitesse visuelle constante,
#    gomme les démarrages/arrêts lents de Kling (plus de « pause » en fin de plan) ; le plan 1 (rotation lente) reste linéaire ;
#  - encodage bureau 1920×1080 CRF 22, une image complète toutes les 4 (keyint 4), sans son + affiche (première image) ;
#  - encodage mobile : fenêtre 760×1080 centrée sur le logo → 720×1024, CRF 24, keyint 4.
# Écrit assets/video/f1-5(.mp4|-m.mp4), assets/img/film/f1-5.jpg, assets/js/film-data.js (clips, remap, motion) et work/raccords.txt.
import json, subprocess, sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))   # « python -I » : le dossier tools/ n'est pas dans sys.path
from outils_media import ffmpeg   # ffmpeg du système, sinon celui du paquet pip imageio-ffmpeg ; pas de ffprobe
import numpy as np
from PIL import Image
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')   # Windows : flèches et symboles dans la console
W, H, FPS, K = 1920, 1080, 24, 8
# ---- CONFIG (valeurs de référence ; surchargées par work/film-config.json s'il existe) ----
CONFIG = {
    # image clé exacte de chaque raccord, chemin sous sources/keyframes/
    'kf': {'A': 'final/A.png', 'B': 'final/B.png', 'C2': 'final/C2-up.png', 'G2': 'final/G2-up.png', 'D2': 'final/D2-up.png', 'E': 'final/E.png'},
    # image de début et de fin de chaque plan, dans l'ordre des chapitres
    'ends': {'P1': ['A', 'B'], 'P2': ['B', 'C2'], 'P3': ['C2', 'G2'], 'P4': ['G2', 'D2'], 'P5': ['D2', 'E']},
    'linear': ['P1'],      # plans gardés en temps linéaire (rotation lente quasi immobile)
    'mobile_cx': None,     # centre x (px sur 1920) de la fenêtre mobile 760 px ; None = centre de l'image
}
if os.path.exists('work/film-config.json'): CONFIG.update(json.load(open('work/film-config.json', encoding='utf-8')))
KF = CONFIG['kf']; ENDS = {k: tuple(v) for k, v in CONFIG['ends'].items()}; SHOTS = list(ENDS)
_cx = CONFIG['mobile_cx'] if CONFIG['mobile_cx'] is not None else W // 2
MOBILE_X = int(min(W - 760, max(0, _cx - 380)))
choix = json.load(open('work/choix.json', encoding='utf-8'))
os.makedirs('assets/video', exist_ok=True); os.makedirs('assets/img/film', exist_ok=True); os.makedirs('work/frames', exist_ok=True)

def key(name):
    return np.asarray(Image.open('sources/keyframes/' + KF[name]).convert('RGB').resize((W, H), Image.LANCZOS)).astype(np.float32)
def read(path):
    raw = subprocess.run([ffmpeg(), '-v', 'error', '-i', path, '-vf', f'scale={W}:{H}:flags=lanczos,fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
def ease(x): return x * x * (3 - 2 * x)
def encode(frames, out, w, h, crf, keyint, crop=None):
    vf = []
    if crop: vf.append(crop)
    vf.append(f'scale={w}:{h}:flags=lanczos,format=yuv420p')
    p = subprocess.Popen([ffmpeg(), '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an',
                          '-vf', ','.join(vf), '-c:v', 'libx264', '-preset', 'slow', '-crf', str(crf),
                          '-x264-params', f'keyint={keyint}:min-keyint={max(2, keyint - 3)}:scenecut=0:bframes=3:ref=5:me=hex:subme=8:trellis=2',
                          '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
def ssim(a, b):
    a = a.mean(2)[::4, ::4]; b = b.mean(2)[::4, ::4]
    c1, c2 = 6.5025, 58.5225; ma, mb = a.mean(), b.mean()
    return ((2 * ma * mb + c1) * (2 * ((a - ma) * (b - mb)).mean() + c2)) / ((ma ** 2 + mb ** 2 + c1) * (a.var() + b.var() + c2))

clips, mobile, rap, ends = [], [], [], {}
remaps, motion = [], []
prev_last = None
KS = 5  # raccord : les 5 premières images d'un plan partent de la dernière image RÉELLE du plan précédent
for i, shot in enumerate(SHOTS):
    fr = read(choix[shot]).astype(np.float32)
    ka, kb = key(ENDS[shot][0]), key(ENDS[shot][1])
    raw0, raw1 = fr[0].copy(), fr[-1].copy()
    n = len(fr)
    # Plus de fondu vers une image clé fixe sur un plan en mouvement (il créait un dédoublement) :
    # les fins de plans restent les images Kling d'origine. Seul le début du plan suivant rejoint
    # la dernière image du précédent, sur 5 images où la caméra démarre à peine (aucun double visible).
    if prev_last is not None:
        for j in range(KS):
            t = ease(1 - j / KS)  # 1 à la première image → 0
            fr[j] = fr[j] * (1 - t) + prev_last * t
    prev_last = raw1.copy()
    fr = np.clip(fr, 0, 255).round().astype(np.uint8)
    rap.append(f'{shot} : prise brute début/clé {ssim(raw0, ka):.3f}, fin/clé {ssim(raw1, kb):.3f} ; {n} images, aucun fondu en fin de plan')
    name = f'f{i + 1}'
    # mouvement image par image (miniatures en niveaux de gris), lissé ; plancher = 20 % de la médiane
    small = np.stack([np.asarray(Image.fromarray(f).convert('L').resize((240, 135), Image.BILINEAR)).astype(np.float32) for f in fr])
    m = np.abs(np.diff(small, axis=0)).mean((1, 2))
    m = np.convolve(np.pad(m, 6, mode='edge'), np.ones(13) / 13, mode='valid')
    m = np.maximum(m, 0.2 * np.median(m))
    C = np.concatenate([[0], np.cumsum(m)]); C /= C[-1]
    frac = np.arange(len(C)) / (len(C) - 1)
    remap = [round(float(np.interp(k / 100, C, frac)), 4) for k in range(101)]
    if shot in CONFIG['linear']: remap = None  # rotation lente quasi immobile : temps linéaire
    remaps.append(remap); motion.append(round(float(np.abs(np.diff(small, axis=0)).mean((1, 2)).sum()), 1))
    encode(fr, f'assets/video/{name}.mp4', 1920, 1080, 22, 4)
    encode(fr, f'assets/video/{name}-m.mp4', 720, 1024, 24, 4, crop=f'crop=760:1080:{MOBILE_X}:0')
    Image.fromarray(fr[0]).save(f'assets/img/film/{name}.jpg', quality=84, optimize=True, progressive=True)
    Image.fromarray(fr[-1]).save(f'work/frames/{name}-fin.png')
    Image.fromarray(fr[0]).save(f'work/frames/{name}-debut.png')
    clips.append(f'assets/video/{name}.mp4'); mobile.append(f'assets/video/{name}-m.mp4')
    print('ok', shot, n, 'images')
# jonctions : fin du plan N contre début du plan N+1
for i in range(len(SHOTS) - 1):
    a = np.asarray(Image.open(f'work/frames/f{i + 1}-fin.png')).astype(np.float32)
    b = np.asarray(Image.open(f'work/frames/f{i + 2}-debut.png')).astype(np.float32)
    rap.append(f'jonction f{i + 1} → f{i + 2} : SSIM {ssim(a, b):.4f}, écart moyen {np.abs(a - b).mean():.2f}')
open('work/raccords.txt', 'w', encoding='utf-8').write('\n'.join(rap) + '\n'); print('\n'.join(rap))
v = int(__import__('time').time())
open('assets/js/film-data.js', 'w', encoding='utf-8').write('/* généré par tools/build_film.py */\nwindow.FILM_MARQUE = ' + json.dumps({'clips': [c + f'?v={v}' for c in clips], 'mobile': [m + f'?v={v}' for m in mobile], 'remap': remaps, 'motion': motion}) + ';\n')
