# Gabarit produit — efface les barres lumineuses verticales du fond (halo et reflet au sol compris) sans toucher au
# produit ni à son reflet, protégés par les masques exacts de la maquette 3D (produit + reflet miroir). Dans la bande de chaque barre,
# chaque pixel hors du produit est ramené au plus au noir de sa ligne (mesuré loin des barres), avec des bords fondus.
# Aucune propagation de couleur (l'inpainting étalait les pièces fines dans le fond).
# Usage : python -I tools/produit_efface_barres.py entree.png masque_3d.png reflet_3d.png sortie.png [demi_largeur=150]
# Sortie : sortie.png ; position des barres trouvées dans la console.
import sys, numpy as np, cv2
src, mpath, rpath, out = sys.argv[1:5]
hw = int(sys.argv[5]) if len(sys.argv) > 5 else 150
im = cv2.imread(src).astype(np.float32); H, W = im.shape[:2]
def lm(p): return cv2.resize(cv2.imread(p, 0), (W, H)) > 128
prot = (lm(mpath) | lm(rpath)).astype(np.uint8)
prot = cv2.dilate(prot, np.ones((5, 5), np.uint8)).astype(np.float32)
prot = cv2.GaussianBlur(prot, (0, 0), 1.5)
g = im.mean(2)
top = g[: int(H * 0.25)].mean(0)
cols = np.where(top > 30)[0]
groups = np.split(cols, np.where(np.diff(cols) > 5)[0] + 1) if len(cols) else []
w = np.zeros(W, np.float32); x = np.arange(W)
for gr in groups:
    c = gr.mean()
    w = np.maximum(w, np.clip((hw - np.abs(x - c)) / 40.0, 0, 1))
safe = w == 0
base = np.zeros((H, 3), np.float32)
for y in range(H):
    row = im[y, safe]; base[y] = np.percentile(row, 20, axis=0)
base = cv2.GaussianBlur(base[:, None, :], (1, 31), 0)[:, 0, :]
cible = np.minimum(im, base[:, None, :] + 1.5)
wt = (w[None, :] * (1 - prot))[..., None]
res = im * (1 - wt) + cible * wt
cv2.imwrite(out, np.clip(res, 0, 255).astype(np.uint8))
print('barres', [int(gr.mean()) for gr in groups])
