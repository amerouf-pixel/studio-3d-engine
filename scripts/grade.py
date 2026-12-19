# Étalonnage commun à toutes les images clés (même réglage partout) :
# plus sombre, noirs plus profonds, couleur d'ambiance froide gardée seulement dans les ombres,
# hautes lumières et reflets du verre ramenés au blanc neutre.
# Usage : python -I tools/grade.py entree.png sortie.png   (ou from grade import grade ; finalise.py l'applique à toutes les images clés)
# Réglage de référence (décor sombre) : exposition ×0,8, gamma 1,12, noirs −6, saturation 70 % ombres → 18 % hautes lumières, vignettage 0,16.
import numpy as np
from PIL import Image

def grade(rgb, exposure=0.80, gamma=1.12, black=6.0, shadow_chroma=0.70, high_chroma=0.18, vignette=0.16):
    a = np.asarray(rgb).astype(np.float32)
    L = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    ch = a - L[..., None]
    t = np.clip(L / 200.0, 0, 1)[..., None]
    ch *= (shadow_chroma * (1 - t) + high_chroma * t)  # saturation selon la luminance
    Ln = np.clip(L / 255.0, 0, 1)
    Ln = (Ln * exposure) ** gamma
    Ln = np.clip((Ln * 255 - black) / (255 - black), 0, 1) * 255
    h, w = Ln.shape
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / 1.414
    Ln *= 1 - vignette * r ** 2.2
    out = Ln[..., None] + ch * (Ln[..., None] / np.maximum(L[..., None], 1))
    return Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8))

if __name__ == '__main__':
    import sys
    grade(Image.open(sys.argv[1]).convert('RGB')).save(sys.argv[2])
