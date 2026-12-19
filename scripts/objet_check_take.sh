#!/bin/bash
# Contrôle d'une prise Kling : planche de 10 images + écarts image à image (pics = saut ou morphing).
# Usage (depuis la racine du projet) : bash tools/objet_check_take.sh prise.mp4 sortie_prefixe
# Sorties : <prefixe>_planche.jpg, <prefixe>_scene.txt et, dans la console, l'écart moyen et le plus grand pic.
# Prérequis : Python (de préférence le .venv du projet). ffmpeg est facultatif : variable FFMPEG, sinon celui du système,
# sinon celui du paquet pip imageio-ffmpeg (requirements.txt). ffprobe n'est pas utilisé : la durée et le nombre
# d'images sont lus par tools/outils_media.py. Python : variable PYTHON, sinon .venv du projet, sinon python3 ou python.
set -e
in="$1"; out="$2"
ici="$(cd "$(dirname "$0")" && pwd)"
# Python : .venv du projet (macOS/Linux : bin/python ; Windows : Scripts/python.exe), sinon python3, sinon python
if [ -z "$PYTHON" ]; then
  for p in .venv/bin/python .venv/Scripts/python.exe "$ici/../.venv/bin/python" "$ici/../.venv/Scripts/python.exe"; do
    if [ -x "$p" ]; then PYTHON="$p"; break; fi
  done
fi
if [ -z "$PYTHON" ]; then
  for p in python3 python; do
    if "$p" -c 'import sys' >/dev/null 2>&1; then PYTHON="$p"; break; fi   # écarte le faux python3 du Microsoft Store
  done
fi
if [ -z "$PYTHON" ]; then echo "Python introuvable : installer Python 3 ou donner son chemin dans la variable PYTHON." >&2; exit 1; fi
FFMPEG="${FFMPEG:-$(command -v ffmpeg || "$PYTHON" -c 'import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())' 2>/dev/null || true)}"
if [ -z "$FFMPEG" ]; then
  echo "ffmpeg introuvable : pip install -r tools/requirements.txt dans le .venv du projet (imageio-ffmpeg), ou installer ffmpeg." >&2
  exit 1
fi
export FFMPEG   # le même ffmpeg pour outils_media.py
dur=$("$PYTHON" "$ici/outils_media.py" duree "$in")
n=$("$PYTHON" "$ici/outils_media.py" images "$in")
step=$("$PYTHON" -c "print(max(1,int($n/10)))")
"$FFMPEG" -loglevel error -y -i "$in" -vf "select='not(mod(n\,$step))',scale=480:-1,tile=5x2" -frames:v 1 "${out}_planche.jpg"
# écart moyen entre images successives (score de changement de scène)
"$FFMPEG" -loglevel error -i "$in" -vf "select='gte(n\,1)',metadata=print:key=lavfi.scene_score:file=${out}_scene.txt,select=0" -f null - 2>/dev/null || true
"$FFMPEG" -loglevel error -i "$in" -vf "scdet=threshold=0:sc_pass=0,metadata=print:file=${out}_scene.txt" -f null - 2>/dev/null || true
"$PYTHON" - "$out" "$dur" "$n" <<'EOF'
import sys,re
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
out,dur,n=sys.argv[1],sys.argv[2],sys.argv[3]
vals=[float(m) for m in re.findall(r'lavfi\.scd\.score=([0-9.]+)', open(out+'_scene.txt', encoding='utf-8').read())]
if vals:
    import statistics as st
    mean=st.mean(vals); mx=max(vals); i=vals.index(mx)
    print(f"{out}: {dur}s {n} images, écart moyen {mean:.2f}, max {mx:.2f} à l'image {i+1} (×{mx/max(mean,1e-6):.1f} la moyenne)")
else:
    print(out, 'pas de mesure')
EOF
