# Image clé finale du parcours marque : sortie GPT telle quelle + un étalonnage commun à toutes les images, puis mesure
# de la fidélité de forme. PAR DÉFAUT, AUCUN COLLAGE : le logo n'est pas recollé sur le décor maître
# (« je veux pas de collage » : le recollage laisse un halo gris puis un liseré sombre visibles sur les gros plans ×3).
# On accepte que les nuages diffèrent un peu d'une image clé à l'autre.
#
# Usage (depuis la racine du projet) : python -I tools/finalise.py sources/keyframes/plate-v1.png A B C G D E [options]
#   lit sources/keyframes/X-gpt-v1.png (+ work/render/kfX_mask.png pour la mesure), écrit sources/keyframes/final/X.png
#   et affiche la mesure de forme (tools/fidelite.py) de chaque image. Le décor (1er argument) ne sert qu'avec --collage.
# Options :
#   --ambiance       film dans une ambiance couleur : l'étalonnage garde la couleur de la lueur (chroma 1,0 / 0,85,
#                    exposition 0,86, gamma 1,08 ; réglage de référence : « Dernière lumière ») au lieu de l'éteindre
#   --lumineux       ambiance claire et lumineuse (ciel doré, aube…) : étalonnage doux qui n'assombrit pas le ciel (exposition
#                    1,0, gamma 1,0, noirs 2, chroma 1,0 / 0,9, vignettage 0,08) ; --ambiance l'aurait ramené de 75 à 46
#   --sans-grade     aucun étalonnage (image GPT brute)
#   --collage        méthode de collage, à n'utiliser que si le client l'a acceptée après un avant/après zoomé : le logo de
#                    la sortie GPT est recollé sur le décor maître (ciel identique partout) ; --marge N règle la marge
#                    reprise autour du contour (10 px par défaut ; 3 px limite le halo sans le supprimer)
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from grade import grade
here = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[1:]
args = [a for i, a in enumerate(argv) if not a.startswith('--') and (i == 0 or argv[i - 1] != '--marge')]
plate, names = args[0], args[1:]
nograde = '--sans-grade' in argv
collage = '--collage' in argv
marge = argv[argv.index('--marge') + 1] if '--marge' in argv else '10'
reglage = (dict(shadow_chroma=1.0, high_chroma=0.9, exposure=1.0, gamma=1.0, black=2.0, vignette=0.08) if '--lumineux' in argv
           else dict(shadow_chroma=1.0, high_chroma=0.85, exposure=0.86, gamma=1.08) if '--ambiance' in argv else {})
os.makedirs('sources/keyframes/final', exist_ok=True)
for k in names:
    if collage:
        subprocess.run([sys.executable, '-I', f'{here}/pasteback.py', f'sources/keyframes/{k}-gpt-v1.png', plate,
                        f'work/render/kf{k}_mask.png', f'work/{k}-paste.png', marge, '4' if marge == '10' else '1.5'],
                       check=True, capture_output=True)
        im = Image.open(f'work/{k}-paste.png').convert('RGB')
    else:
        im = Image.open(f'sources/keyframes/{k}-gpt-v1.png').convert('RGB')
    (im if nograde else grade(im, **reglage)).save(f'sources/keyframes/final/{k}.png')
    r = subprocess.run([sys.executable, '-I', f'{here}/fidelite.py', f'sources/keyframes/final/{k}.png', f'work/render/kf{k}_mask.png'],
                       capture_output=True, encoding='utf-8', errors='replace')
    print(r.stdout.strip() or r.stderr.strip())
