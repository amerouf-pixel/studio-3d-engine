"""Rebouche les petits trous d'un détourage (fermeture morphologique de l'alpha), couleur reprise de la photo source.
usage : python -I tools/objet_bouche.py detoure.png source.png sortie.png [taille=9]
sortie : le détouré rebouché (PNG RGBA)."""
import sys, numpy as np
from PIL import Image, ImageFilter
cut, srcp, dst = sys.argv[1:4]; k = int(sys.argv[4]) if len(sys.argv) > 4 else 9
im = Image.open(cut).convert('RGBA'); A = np.asarray(im).astype(np.float32)
src = np.asarray(Image.open(srcp).convert('RGB').resize(im.size)).astype(np.float32)
al = Image.fromarray(A[..., 3].astype(np.uint8))
closed = np.asarray(al.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.MinFilter(k))).astype(np.float32)
fill = closed > A[..., 3] + 40
A[..., 3] = np.where(fill, closed, A[..., 3])
A[..., :3] = np.where(fill[..., None], src, A[..., :3])
Image.fromarray(A.astype(np.uint8), 'RGBA').save(dst)
print(dst, int(fill.sum()), 'px rebouchés')
