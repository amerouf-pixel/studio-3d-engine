# Régularité du mouvement de chaque prise Kling : écart moyen entre images successives (miniatures) ; à-coup = pic > 2× la médiane locale.
# Usage (depuis la racine du projet) : python -I tools/smooth.py   (lit sources/video/raw/P*.mp4) ; à prise égale, garder la variation la plus faible.
# Sortie : une ligne par prise dans la console.
import subprocess, os, sys, numpy as np, glob
sys.path.append(os.path.dirname(os.path.abspath(__file__)))   # « python -I » : le dossier tools/ n'est pas dans sys.path
from outils_media import ffmpeg   # ffmpeg du système, sinon celui du paquet pip imageio-ffmpeg ; pas de ffprobe
for f in sorted(glob.glob('sources/video/raw/P*.mp4')):
    raw = subprocess.run([ffmpeg(),'-v','error','-i',f,'-vf','scale=240:136,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a = np.frombuffer(raw,np.uint8).reshape(-1,136,240).astype(float)
    d = np.abs(np.diff(a,axis=0)).mean((1,2))
    med = np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))])
    jerk = d/np.maximum(med,1e-3)
    acc = np.abs(np.diff(d))
    print(os.path.basename(f), f'mouvement moyen {d.mean():.2f}  pic/médiane max {jerk.max():.2f} (image {jerk.argmax()+1})  variation {acc.mean():.3f}')
