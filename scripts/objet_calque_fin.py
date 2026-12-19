"""Branche objet/scène — calque détouré tiré de la DERNIÈRE image du film (relais vidéo → photo invisible).
Sert à la transition finale : le mot géant passe derrière le sujet, le studio s'efface, le sujet recule ou part.
- couleurs = la dernière image du film telle que le navigateur la décode (BT.709, plage TV → PC) ;
- alpha = détourage pro de l'image clé d'arrivée (nettoyé : objet_nettoie.py + objet_bouche.py), recalé sur l'image
  du film par ECC (le film finit à ±0,7 px de l'image clé) ;
- bords dé-mélangés du fond noir (F = C / a).
usage : python -I tools/objet_calque_fin.py film_scroll.mp4 index_derniere_image image_cle.png detoure_net.png sortie.webp
sortie : le calque détouré (WebP RGBA) à la taille du film. Variante avec une maquette 3D : produit_calque_fin_masque.py.
Règles d'affichage (dans site.js du gabarit produit) : n'afficher le calque que quand la vidéo montre EXACTEMENT cette
image (viser duration − 0,001 en fin de course, sinon le navigateur s'arrête sur l'avant-dernière) ; le calque prend
d'abord le même fondu/vignettage que la vidéo, et se range SOUS le vignettage comme elle (sinon saut de luminosité). Le retrait des fondus et la sortie du studio suivent le défilement mais jamais plus vite qu'une durée minimale (≈ 1,4 s) depuis le relais : sinon, en défilant vite, « les ombres disparaissent d'un coup »."""
import sys, subprocess, tempfile, os, cv2, numpy as np
sys.path.append(os.path.dirname(os.path.abspath(__file__)))   # « python -I » : le dossier tools/ n'est pas dans sys.path
from outils_media import ffmpeg   # ffmpeg du système, sinon celui du paquet pip imageio-ffmpeg ; pas de ffprobe
from PIL import Image
film, idx, cle, det, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
png = os.path.join(tempfile.mkdtemp(), 'fin.png')
subprocess.check_call([ffmpeg(), '-nostdin', '-loglevel', 'error', '-y', '-i', film, '-vf',
                       f'select=eq(n\\,{idx}),scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24', '-frames:v', '1', png])
fin = Image.open(png).convert('RGB'); W0, H0 = fin.size
T = cv2.resize(cv2.imread(cle), (W0, H0), interpolation=cv2.INTER_AREA)   # l'image clé est étirée comme Kling l'a fait
A = cv2.cvtColor(cv2.cvtColor(np.asarray(fin), cv2.COLOR_RGB2BGR), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
B = cv2.cvtColor(T, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
M = np.eye(2, 3, dtype=np.float32)
cc, M = cv2.findTransformECC(A, B, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), None, 5)
print('corrélation fin du film / image clé', round(cc, 5), '(< 0,995 : le film ne finit pas sur l’image clé, vérifier)')
al = np.asarray(Image.open(det).split()[-1].resize((W0, H0), Image.LANCZOS)).astype(np.float32)
al = np.clip(cv2.warpAffine(al, M, (W0, H0), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP), 0, 255)
C = np.asarray(fin).astype(np.float32) / 255; a = al / 255
Fc = np.where(a[..., None] > 0.02, np.clip(C / np.maximum(a[..., None], 0.02), 0, 1), 0)
Fc = np.where(a[..., None] > 0.97, C, Fc)
Image.fromarray(np.dstack([(Fc * 255).astype(np.uint8), al.astype(np.uint8)]), 'RGBA').save(out, quality=92, method=6)
print('écrit', out)
