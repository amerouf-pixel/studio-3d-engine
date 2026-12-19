# Prépare les images de début / fin envoyées à Kling 4.0 : images clés finales en 2560×1440 JPEG qualité 95
# (les mêmes fichiers d'un plan à l'autre : fin du plan N = début du plan N+1) + images du site en 1920×1080 :
# assets/img/film/<clé>.jpg (data-end des calques) et affiches provisoires f1-5.jpg = image de début de chaque plan
# (la maquette d'avant le film s'affiche donc complète ; build_film.py les remplace par la 1re image de chaque prise).
# Usage (depuis la racine du projet) : python -I tools/kling_in.py   (lit la clé « kf » de work/film-config.json, sinon les noms par défaut)
import json, os
from PIL import Image
kf = {'A': 'final/A.png', 'B': 'final/B.png', 'C2': 'final/C2-up.png', 'G2': 'final/G2-up.png', 'D2': 'final/D2-up.png', 'E': 'final/E.png'}
ends = {'P1': ['A', 'B'], 'P2': ['B', 'C2'], 'P3': ['C2', 'G2'], 'P4': ['G2', 'D2'], 'P5': ['D2', 'E']}
if os.path.exists('work/film-config.json'):
    cfg = json.load(open('work/film-config.json', encoding='utf-8')); kf = cfg.get('kf', kf); ends = cfg.get('ends', ends)
os.makedirs('work/kling-in', exist_ok=True); os.makedirs('assets/img/film', exist_ok=True)
for k, f in kf.items():
    im = Image.open('sources/keyframes/' + f).convert('RGB')
    im.resize((2560, 1440), Image.LANCZOS).save(f'work/kling-in/{k}.jpg', quality=95)
    im.resize((1920, 1080), Image.LANCZOS).save(f'assets/img/film/{k}.jpg', quality=86, optimize=True, progressive=True)
    print('ok', k)
import shutil
for i, (shot, (a, b)) in enumerate(ends.items()):
    shutil.copyfile(f'assets/img/film/{a}.jpg', f'assets/img/film/f{i + 1}.jpg')
    print('affiche provisoire', f'f{i + 1}.jpg', '=', a)
