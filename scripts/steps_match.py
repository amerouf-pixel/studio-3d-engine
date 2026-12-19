# Images des 3 étapes de la méthode (sculptures abstraites en verre, même décor) : exposition calée sur l'image clé A
# et dominante neutralisée (saturation ×0,6), puis recadrage 16:9 → 4:3 environ pour les cartes du site.
# Usage (depuis la racine du projet) : python -I tools/steps_match.py [--ambiance]   (--ambiance : garde la couleur d'une
#   ambiance au lieu de la neutraliser ; lit sources/steps/step-N-raw.png, N = 1..3)
#   écrit sources/steps/step-N.png et assets/img/step-N.jpg (1200 px de large)
import sys
import numpy as np
from PIL import Image
A = np.asarray(Image.open('sources/keyframes/final/A.png').convert('RGB').resize((960, 540))).astype(float)
for i in (1, 2, 3):
    im = Image.open(f'sources/steps/step-{i}-raw.png').convert('RGB')
    a = np.asarray(im.resize((960, 540))).astype(float)
    g = A[:200].mean() / max(1, a[:200].mean())          # même exposition du ciel que l'image A
    arr = np.asarray(im).astype(float) * g
    L = arr.mean(2, keepdims=True); arr = L + (arr - L) * (0.95 if '--ambiance' in sys.argv else 0.6)   # dominante neutralisée ; --ambiance : couleur d'ambiance gardée
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); out.save(f'sources/steps/step-{i}.png')
    w, h = out.size; c = out.crop((int(w * .12), int(h * .04), int(w * .88), int(h * .80)))
    c.resize((1200, int(c.height * 1200 / c.width)), Image.LANCZOS).save(f'assets/img/step-{i}.jpg', quality=84, optimize=True, progressive=True)
    print('ok', i, 'gain %.2f' % g)
