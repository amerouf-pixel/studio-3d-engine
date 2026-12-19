# Mesure la dérive de forme d'une image clé générée par rapport au rendu 3D exact.
# Le logo est isolé par différence avec le décor (plate), après recalage du décor (corrélation de phase).
# Usage : python -I tools/mesure.py <image_cle> <plate> <masque_3d> [sortie_planche.png]
# Sorties : mesures dans la console (décalage du décor, IoU, écarts de largeur/hauteur/centre) ; planche facultative.
import sys, numpy as np
from PIL import Image, ImageFilter

kf_p, plate_p, mask_p = sys.argv[1:4]
out = sys.argv[4] if len(sys.argv) > 4 else None
W, H = 1920, 1080
def load(p, mode='RGB'): return np.asarray(Image.open(p).convert(mode).resize((W, H), Image.LANCZOS)).astype(float)
kf, pl = load(kf_p), load(plate_p)
m3 = load(mask_p, 'L') > 128

# recalage du décor : corrélation de phase sur la luminance, logo exclu
def lum(a): return a @ [0.299, 0.587, 0.114]
A, B = lum(kf), lum(pl)
keep = ~np.asarray(Image.fromarray((m3 * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(41))) > 0
A2 = np.where(keep, A, A[keep].mean()); B2 = np.where(keep, B, B[keep].mean())
F = np.fft.fft2(A2 - A2.mean()) * np.conj(np.fft.fft2(B2 - B2.mean()))
r = np.fft.ifft2(F / (np.abs(F) + 1e-9)).real
dy, dx = np.unravel_index(r.argmax(), r.shape)
dy = dy - H if dy > H // 2 else dy; dx = dx - W if dx > W // 2 else dx
pl_s = np.roll(np.roll(pl, dy, 0), dx, 1)

# masque du logo dans l'image clé : écart au décor recalé (flou pour ignorer le grain), puis nettoyage
d = np.abs(kf - pl_s).sum(2)
d = np.asarray(Image.fromarray(np.clip(d, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(float)
mg = d > 28
mg = np.asarray(Image.fromarray((mg * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))) > 0
# ne garder que la zone du logo (boîte du masque 3D élargie) : le reste = dérive du décor
ys, xs = np.where(m3); pad = 60
box = np.zeros_like(m3); box[max(0, ys.min() - pad):ys.max() + pad, max(0, xs.min() - pad):xs.max() + pad] = True
bg_drift = (mg & ~box).mean()
mg &= box

def bbox(m):
    ys, xs = np.where(m); return xs.min(), ys.min(), xs.max(), ys.max()
iou = (mg & m3).sum() / max(1, (mg | m3).sum())
b3, bg = bbox(m3), bbox(mg)
w3, h3 = b3[2] - b3[0], b3[3] - b3[1]; wg, hg = bg[2] - bg[0], bg[3] - bg[1]
# épaisseur moyenne de la barre haute : hauteur du masque dans une colonne au 70 % de la largeur
def bar(m, b):
    x = int(b[0] + 0.72 * (b[2] - b[0])); col = m[:, x - 3:x + 4].any(1); ys = np.where(col)[0]
    if len(ys) == 0: return 0
    runs = np.split(ys, np.where(np.diff(ys) > 1)[0] + 1); return len(runs[0])
r3, rg = bar(m3, b3) / w3, bar(mg, bg) / wg
print(f'décalage décor {dx:+d},{dy:+d} px  | dérive décor hors logo {bg_drift*100:.1f} %')
print(f'IoU silhouette {iou:.3f}')
print(f'largeur {wg/w3-1:+.1%}  hauteur {hg/h3-1:+.1%}  centre x {(bg[0]+bg[2]-b3[0]-b3[2])/2:+.0f}px y {(bg[1]+bg[3]-b3[1]-b3[3])/2:+.0f}px (sur 1920x1080)')
print(f'barre/largeur : 3D {r3:.3f}  image {rg:.3f}  écart {rg/r3-1:+.1%}')
if out:
    v = np.zeros((H, W, 3), np.uint8)
    v[m3 & mg] = (150, 150, 150); v[mg & ~m3] = (255, 70, 70); v[m3 & ~mg] = (70, 140, 255)
    o = Image.new('RGB', (W, H * 2)); o.paste(Image.fromarray(kf.astype(np.uint8)), (0, 0)); o.paste(Image.fromarray(v), (0, H))
    o.resize((W // 2, H)).save(out)
