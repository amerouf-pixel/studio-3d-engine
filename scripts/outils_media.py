# Outils vidéo communs aux scripts Python de tools/ : où trouver ffmpeg, et lire une vidéo SANS ffprobe.
# - ffmpeg()          : la variable FFMPEG si elle est définie ; sinon le ffmpeg installé sur l'ordinateur (PATH) ;
#                       sinon celui du paquet pip imageio-ffmpeg (dans requirements.txt). Installer ffmpeg est donc facultatif.
# - duree(video)      : durée en secondes, comme « ffprobe -show_entries format=duration » (valeur identique pour les
#                       prises Kling et les films montés ; à 5 ms près sinon, voir la fonction).
# - nb_images(video)  : nombre d'images décodées, comme « ffprobe -count_frames … stream=nb_read_frames ».
# - infos(video)      : « largeur,hauteur,cadence,images » comme « ffprobe … stream=width,height,r_frame_rate,nb_frames ».
# imageio-ffmpeg ne fournit pas ffprobe : tout est lu avec ffmpeg lui-même (aucun paquet Python nécessaire si ffmpeg
# est installé sur l'ordinateur).
# Dans un script lancé avec « python -I » (le dossier du script n'est alors pas dans sys.path) :
#   sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
#   from outils_media import ffmpeg, duree, nb_images
# En ligne de commande (sert à objet_check_take.sh) :
#   python tools/outils_media.py ffmpeg               → chemin de ffmpeg
#   python tools/outils_media.py duree video.mp4      → durée en secondes
#   python tools/outils_media.py images video.mp4     → nombre d'images
#   python tools/outils_media.py infos video.mp4      → largeur,hauteur,cadence,images
import os, re, shutil, subprocess, sys
from fractions import Fraction

_FFMPEG = None


def ffmpeg():
    """Chemin de ffmpeg (variable FFMPEG, sinon ffmpeg du système, sinon celui d'imageio-ffmpeg)."""
    global _FFMPEG
    if _FFMPEG: return _FFMPEG
    force = os.environ.get('FFMPEG')
    if force:
        p = shutil.which(force)
        if not p: sys.exit(f'La variable FFMPEG vaut « {force} », mais ce programme est introuvable.')
    else:
        p = shutil.which('ffmpeg')
        if not p:
            try:
                import imageio_ffmpeg   # paquet pip : un ffmpeg complet, pour macOS, Windows et Linux
                p = imageio_ffmpeg.get_ffmpeg_exe()
            except Exception:
                p = None
        if not p:
            sys.exit('ffmpeg introuvable. Installer les dépendances Python du projet (pip install -r tools/requirements.txt, '
                     'qui contient imageio-ffmpeg) et lancer le script avec le Python du .venv, ou installer ffmpeg '
                     '(https://ffmpeg.org), ou donner son chemin dans la variable FFMPEG.')
    _FFMPEG = p
    return p


def _lance(args):
    """Lance ffmpeg et rend (code de retour, sortie standard, sortie d'erreur) en texte UTF-8."""
    r = subprocess.run([ffmpeg(), '-nostdin', '-hide_banner', *args], capture_output=True, encoding='utf-8', errors='replace')
    return r.returncode, r.stdout, r.stderr


def _cadence(texte):
    """Cadence écrite par ffmpeg (« 24 », « 23.98 », « 29.97 », « 1k »…) → fraction exacte (24/1, 24000/1001…)."""
    x = float(texte[:-1]) * 1000 if texte.endswith('k') else float(texte)
    if x == int(x): return Fraction(int(x), 1)
    k = round(x * 1.001)                      # cadences « NTSC » : 24000/1001, 30000/1001, 60000/1001…
    if abs(k * 1000 / 1001 - x) < 0.006: return Fraction(k * 1000, 1001)
    return Fraction(texte).limit_denominator(1001)


def _sonde(video):
    """Lit l'en-tête de la vidéo avec ffmpeg (sans rien décoder) : durée au centième, taille et cadence de la 1re piste
    vidéo, et nombre d'images annoncé par le fichier (paquets de la piste vidéo)."""
    code, out, err = _lance(['-progress', 'pipe:1', '-nostats', '-i', video, '-map', '0:v:0', '-c', 'copy', '-f', 'null', '-'])
    entree = err.split('Output #0')[0]
    d = re.search(r'Duration: (\d+):(\d+):(\d+(?:\.\d+)?)', entree)
    v = re.search(r'Stream #\d+:\d+.*?: Video: .*', entree)
    n = re.findall(r'^frame=\s*(\d+)', out, re.M)
    if code != 0 or not d or not v or not n: raise RuntimeError(f'lecture impossible : {video}\n{err.strip()[-800:]}')
    taille = re.search(r', (\d+)x(\d+)', v.group(0))
    tbr = re.search(r'([\d.]+k?) tbr', v.group(0))
    return {'duree': int(d.group(1)) * 3600 + int(d.group(2)) * 60 + float(d.group(3)),
            'largeur': int(taille.group(1)) if taille else 0, 'hauteur': int(taille.group(2)) if taille else 0,
            'cadence': _cadence(tbr.group(1)) if tbr else None, 'images': int(n[-1])}


def duree(video):
    """Durée de la vidéo en secondes, comme ffprobe -show_entries format=duration.
    ffmpeg n'écrit la durée qu'au centième : quand elle correspond à « nombre d'images ÷ cadence » (cas des prises Kling
    et des films montés ici), on rend cette valeur exacte, arrondie à la microseconde comme ffprobe ; sinon (piste son
    plus longue, vidéo à cadence variable) la durée au centième, à 5 ms près."""
    s = _sonde(video)
    if s['cadence'] and s['images']:
        exacte = round(float(s['images'] / s['cadence']) * 1e6) / 1e6
        if abs(exacte - s['duree']) <= 0.005 + 1e-9: return exacte
    return s['duree']


def nb_images(video):
    """Nombre d'images de la 1re piste vidéo, en les décodant toutes (comme ffprobe -count_frames)."""
    for synchro in ('-fps_mode', '-vsync'):   # -fps_mode depuis ffmpeg 5.1, -vsync avant
        code, out, err = _lance(['-v', 'error', '-progress', 'pipe:1', '-nostats', '-i', video,
                                 '-map', '0:v:0', synchro, 'passthrough', '-f', 'null', '-'])
        if code == 0: break
    else:
        raise RuntimeError(f'lecture impossible : {video}\n{err.strip()}')
    n = re.findall(r'^frame=\s*(\d+)', out, re.M)
    if not n: raise RuntimeError(f'nombre d\'images illisible : {video}')
    return int(n[-1])


def infos(video):
    """« largeur,hauteur,cadence,images » de la 1re piste vidéo (cadence en fraction, ex. 24/1 ; images = nombre annoncé
    par le fichier), comme ffprobe -show_entries stream=width,height,r_frame_rate,nb_frames -of csv=p=0."""
    s = _sonde(video)
    c = s['cadence'] or Fraction(0, 1)
    return f"{s['largeur']},{s['hauteur']},{c.numerator}/{c.denominator},{s['images']}"


if __name__ == '__main__':
    quoi = sys.argv[1] if len(sys.argv) > 1 else ''
    if quoi == 'ffmpeg': print(ffmpeg())
    elif quoi == 'duree' and len(sys.argv) > 2: print(f'{duree(sys.argv[2]):.6f}')   # même écriture que ffprobe
    elif quoi == 'images' and len(sys.argv) > 2: print(nb_images(sys.argv[2]))
    elif quoi == 'infos' and len(sys.argv) > 2: print(infos(sys.argv[2]))
    else: sys.exit('usage : python tools/outils_media.py ffmpeg | duree video.mp4 | images video.mp4 | infos video.mp4')
