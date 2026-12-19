# Écrit la liste des vues 3D à rendre (une vue + un masque par angle), caméra commune lue dans work/cam.json.
# Usage (depuis la racine du projet) : python -I tools/views.py "A:-30,B:-15,C:0,G:7.5,D:15,E:30" > work/views.json
#   [--taille 3840x2160] (défaut 4K)
# Puis : cd tools && ENV=../sources/keyframes/plate-v1.png node render3d.mjs ../work/views.json ../work/render
import sys, json
spec = sys.argv[1]
w, h = 3840, 2160
if '--taille' in sys.argv:
    w, h = map(int, sys.argv[sys.argv.index('--taille') + 1].split('x'))
cam = json.load(open('work/cam.json', encoding='utf-8'))
views = []
for item in spec.split(','):
    name, yaw = item.split(':')
    views.append(dict(cam, name=f'kf{name}', yaw=float(yaw), w=w, h=h, bg='none'))
    views.append(dict(cam, name=f'kf{name}_mask', yaw=float(yaw), w=w, h=h, mask=True))
print(json.dumps(views))
