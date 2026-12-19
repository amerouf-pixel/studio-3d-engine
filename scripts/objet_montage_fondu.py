"""Branche objet/scène — monte les plans Kling retenus en UN plan-séquence pour le défilement (méthode validée).
- chaque plan (sauf le premier) perd sa 1re image : Kling la redessine (léger saut d'exposition/texture) ;
- raccord : fondu COURT (FADE, défaut 0,25 s = 6 images) posé en plein mouvement, jamais pendant une pause
  (un fondu sur lequel on s'arrête = image dédoublée, « fond mal calé ») ;
- sortie maître 1920×1080 24 i/s (CRF 16), puis version défilement : image clé toutes les 4 images, sans B-frames,
  couleurs BT.709 étiquetées (le navigateur rend alors la vidéo comme ffmpeg extrait les images → calques détourés exacts) ;
- version mobile 1280×720 (CRF 23) pour les écrans en portrait.
usage : FADE=0.25 python -I tools/objet_montage_fondu.py plan1.mp4 plan2.mp4 ... sortie_prefixe
sorties : <prefixe>_maitre.mp4, <prefixe>_scroll.mp4, <prefixe>_mobile.mp4 ; imprime un JSON (débuts/fins de chaque plan)
à enregistrer en montage.json pour tools/produit_film_data.py."""
import sys, subprocess, json, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))   # « python -I » : le dossier tools/ n'est pas dans sys.path
from outils_media import ffmpeg, duree, nb_images   # ffmpeg du système, sinon celui du paquet pip imageio-ffmpeg ; pas de ffprobe
clips, out = sys.argv[1:-1], sys.argv[-1]
FADE = float(os.environ.get('FADE', '0.25'))
TAGS = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
SEEK = ['-x264-params', 'keyint=4:min-keyint=4:scenecut=0:bframes=0']
def dur(p):
    return duree(p)   # durée du fichier (comme ffprobe format=duration)
inputs, filt, durs = [], [], []
for i, c in enumerate(clips):
    inputs += ['-i', c]
    trim = '' if i == 0 else 'trim=start_frame=1,setpts=PTS-STARTPTS,'
    filt.append(f'[{i}:v]{trim}fps=24,scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p[v{i}]')
    durs.append(dur(c) - (0 if i == 0 else 1 / 24))
cur, off, starts = 'v0', 0.0, [0.0]
for i in range(1, len(clips)):
    off += durs[i - 1] - FADE
    starts.append(off)
    filt.append(f'[{cur}][v{i}]xfade=transition=fade:duration={FADE}:offset={off:.4f}[x{i}]')
    cur = f'x{i}'
total = off + durs[-1]
subprocess.check_call([ffmpeg(), '-nostdin', '-loglevel', 'error', '-y', *inputs, '-filter_complex', ';'.join(filt), '-map', f'[{cur}]',
                       '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', *TAGS, f'{out}_maitre.mp4'])
subprocess.check_call([ffmpeg(), '-nostdin', '-loglevel', 'error', '-y', '-i', f'{out}_maitre.mp4', '-an', '-c:v', 'libx264', '-crf', '20',
                       *SEEK, '-pix_fmt', 'yuv420p', *TAGS, '-movflags', '+faststart', f'{out}_scroll.mp4'])
subprocess.check_call([ffmpeg(), '-nostdin', '-loglevel', 'error', '-y', '-i', f'{out}_maitre.mp4', '-an', '-vf', 'scale=1280:720:flags=lanczos',
                       '-c:v', 'libx264', '-crf', '23', *SEEK, '-pix_fmt', 'yuv420p', *TAGS, '-movflags', '+faststart', f'{out}_mobile.mp4'])
ends = [starts[i] + durs[i] for i in range(len(clips))]
n = nb_images(f'{out}_maitre.mp4')
print(json.dumps({'total': round(total, 3), 'images': n, 'derniere_image': n - 1, 'debuts': [round(s, 3) for s in starts], 'fins': [round(e, 3) for e in ends]}))
