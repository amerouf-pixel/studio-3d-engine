"""Nettoie un détourage pro : bords dé-mélangés du fond noir (F = C / a), alpha resserré d'1 px,
on ne garde que la plus grande zone connexe.
usage : python -I tools/objet_nettoie.py detoure_brut.png source.png sortie.png
sortie : le détouré propre (PNG RGBA)."""
import sys, numpy as np
from PIL import Image, ImageFilter
from collections import deque
cut, srcp, dst = sys.argv[1:4]
c = Image.open(cut).convert('RGBA')
src = Image.open(srcp).convert('RGB').resize(c.size)
a = np.asarray(c.split()[-1]).astype(np.float32) / 255
# resserrer d'1 px
a = np.minimum(a, np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))).astype(np.float32) / 255 * 0.5 + a * 0.5)
a[a < 0.04] = 0
# plus grande zone connexe (sur une version réduite pour la vitesse)
sm = Image.fromarray((a * 255).astype(np.uint8)).resize((c.width // 4, c.height // 4))
b = np.asarray(sm) > 40
lab = np.zeros(b.shape, np.int32); n = 0; sizes = {}
H, W = b.shape
for y in range(H):
    for x in range(W):
        if b[y, x] and not lab[y, x]:
            n += 1; q = deque([(y, x)]); lab[y, x] = n; s = 0
            while q:
                cy, cx = q.popleft(); s += 1
                for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < H and 0 <= nx < W and b[ny, nx] and not lab[ny, nx]:
                        lab[ny, nx] = n; q.append((ny, nx))
            sizes[n] = s
keep = max(sizes, key=sizes.get)
km = Image.fromarray(((lab == keep) * 255).astype(np.uint8)).resize(c.size).filter(ImageFilter.MaxFilter(9))
a = a * (np.asarray(km) > 0)
# couleurs : depuis la source, dé-mélangées du fond noir sur les bords
C = np.asarray(src).astype(np.float32) / 255
F = np.where(a[..., None] > 0.02, np.clip(C / np.maximum(a[..., None], 0.02), 0, 1), 0)
F = np.where(a[..., None] > 0.97, C, F)
out = np.dstack([F, a])
Image.fromarray((out * 255 + 0.5).astype(np.uint8), 'RGBA').save(dst)
print(dst, 'zones', n, 'gardée', sizes[keep])
