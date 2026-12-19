"""Variante de montage : coupes franches (aucun fondu). Plan 1 entier, puis chaque plan suivant sans sa 1re image
(identique à la dernière du plan précédent, recalage mesuré < 0,3 px). Sortie 1920x1080 24 i/s, couleurs BT.709 étiquetées.
usage : python -I tools/objet_montage_coupe.py plan1.mp4 plan2.mp4 ... sortie_prefixe
sorties : le film monté (préfixe) et, dans la console, le début de chaque plan. Préférer objet_montage_fondu.py."""
import sys, subprocess, json, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))   # « python -I » : le dossier tools/ n'est pas dans sys.path
from outils_media import ffmpeg, nb_images   # ffmpeg du système, sinon celui du paquet pip imageio-ffmpeg ; pas de ffprobe
clips, out = sys.argv[1:-1], sys.argv[-1]
inp, filt, starts, n = [], [], [], 0
for i, c in enumerate(clips):
    inp += ['-i', c]
    trim = '' if i == 0 else 'trim=start_frame=1,setpts=PTS-STARTPTS,'
    filt.append(f'[{i}:v]{trim}fps=24,scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p[v{i}]')
    nb = nb_images(c)
    starts.append(n); n += nb - (0 if i == 0 else 1)
filt.append(''.join(f'[v{i}]' for i in range(len(clips))) + f'concat=n={len(clips)}:v=1:a=0[o]')
tags = ['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
subprocess.check_call([ffmpeg(),'-nostdin','-loglevel','error','-y',*inp,'-filter_complex',';'.join(filt),'-map','[o]',
    '-c:v','libx264','-crf','14','-preset','slow','-pix_fmt','yuv420p',*tags,f'{out}_maitre.mp4'])
# version défilement : image clé toutes les 4 images, sans B-frames (seek rapide et exact)
subprocess.check_call([ffmpeg(),'-nostdin','-loglevel','error','-y','-i',f'{out}_maitre.mp4','-an','-c:v','libx264','-crf','20',
    '-x264-params','keyint=4:min-keyint=4:scenecut=0:bframes=0','-pix_fmt','yuv420p',*tags,'-movflags','+faststart',f'{out}_scroll.mp4'])
print(json.dumps({'images': n, 'duree': round(n/24, 4), 'raccords_s': [round(s/24, 4) for s in starts[1:]], 'derniere_image_s': round((n-1)/24, 4)}))
