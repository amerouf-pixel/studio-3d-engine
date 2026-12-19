#!/usr/bin/env bash
# Installe, sans droits administrateur ni mot de passe, les outils dont le skill a besoin, dans UN dossier à part
# (~/.3d-premium-website) : Node.js (LTS), Python 3.12 (via uv), et Chromium seulement si aucun navigateur n'est trouvé.
# Rien d'autre n'est modifié : aucun profil de terminal, aucun PATH système, aucun logiciel déjà installé.
# Ce qui est déjà présent et assez récent sur l'ordinateur est gardé tel quel (rien n'est téléchargé pour lui).
# Pour tout enlever un jour : supprimer le dossier ~/.3d-premium-website.
#
# Usage : bash installer_outils.sh [--verifier] [--forcer] [--navigateur]
#   --verifier    ne télécharge rien : dit ce qui manque (code de sortie 0 = tout est là, 1 = il manque quelque chose)
#   --forcer      installe la version à part même si l'ordinateur a déjà Node ou Python
#   --navigateur  télécharge aussi Chromium (≈ 170 Mo) même si un navigateur existe
# Ensuite, au début de chaque commande qui utilise ces outils : [ -f ~/.3d-premium-website/env.sh ] && . ~/.3d-premium-website/env.sh
# Fonctionne sous macOS, Linux et Windows (Git Bash, le terminal de Claude Code sous Windows).
set -euo pipefail

BASE="${OUTILS_3DPW:-$HOME/.3d-premium-website}"
O="$BASE/outils"
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_LIGNE="latest-v22.x"
PY_VERSION="3.12"
PW_VERSION="1.62.1"

VERIFIER=0; FORCER=0; NAVIGATEUR=0
for a in "$@"; do
  case "$a" in
    --verifier) VERIFIER=1 ;;
    --forcer) FORCER=1 ;;
    --navigateur) NAVIGATEUR=1 ;;
    *) echo "Option inconnue : $a" >&2; exit 2 ;;
  esac
done

case "$(uname -s)" in
  Darwin) OS=mac ;;
  Linux) OS=linux ;;
  MINGW*|MSYS*|CYGWIN*) OS=win ;;
  *) echo "Système non reconnu : $(uname -s)" >&2; exit 1 ;;
esac
case "$(uname -m)" in
  arm64|aarch64) ARCH=arm64 ;;
  x86_64|amd64) ARCH=x64 ;;
  *) echo "Processeur non pris en charge : $(uname -m)" >&2; exit 1 ;;
esac

dire() { printf '%s\n' "$*"; }
erreur() { printf 'Erreur : %s\n' "$*" >&2; exit 1; }
empreinte() { if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1" | cut -d' ' -f1; else shasum -a 256 "$1" | cut -d' ' -f1; fi; }
telecharger() { curl -fsSL --retry 3 --connect-timeout 20 -o "$2" "$1" || erreur "téléchargement impossible : $1"; }
verifier_empreinte() { [ "$(empreinte "$1")" = "$2" ] || erreur "fichier abîmé (empreinte différente) : $(basename "$1")"; }
dezipper() { # archive dossier
  case "$1" in
    *.zip)
      if command -v unzip >/dev/null 2>&1; then unzip -q -o "$1" -d "$2"
      else powershell -NoProfile -Command "Expand-Archive -Force -Path '$(cygpath -w "$1")' -DestinationPath '$(cygpath -w "$2")'"; fi ;;
    *) tar -xzf "$1" -C "$2" ;;
  esac
}

# --- Ce que l'ordinateur a déjà ---------------------------------------------------------------------------------
node_systeme_ok() {
  command -v node >/dev/null 2>&1 || return 1
  local m; m="$(node -p 'process.versions.node.split(".")[0]' 2>/dev/null || echo 0)"
  [ "${m:-0}" -ge 20 ]
}
python_systeme() { # écrit le nom de la commande Python 3.10+ utilisable, sinon rien
  local c
  for c in python3 python py; do
    command -v "$c" >/dev/null 2>&1 || continue
    # Sous Windows, « python3 » peut être un raccourci vers le Microsoft Store qui ne fait rien : on teste vraiment.
    if "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' >/dev/null 2>&1; then echo "$c"; return 0; fi
  done
  return 1
}
NODE_BIN=""; [ -x "$O/node/bin/node" ] && NODE_BIN="$O/node/bin"; [ -x "$O/node/node.exe" ] && NODE_BIN="$O/node"
navigateur_ok() {
  local n="node"; [ -n "$NODE_BIN" ] && n="$NODE_BIN/node"
  command -v "$n" >/dev/null 2>&1 || [ -x "$n" ] || return 1
  local f="$ICI/chrome.mjs"; [ "$OS" = win ] && f="$(cygpath -m "$f")"
  local url="file://$f"; [ "$OS" = win ] && url="file:///$f"
  [ -d "$O/navigateurs" ] && export PLAYWRIGHT_BROWSERS_PATH="$O/navigateurs"
  "$n" -e "import(process.argv[1]).then(m=>{m.cheminChrome();process.exit(0)}).catch(()=>process.exit(1))" "$url" >/dev/null 2>&1
}

BESOIN_NODE=0; BESOIN_PY=0; BESOIN_NAV=0
if [ "$FORCER" = 1 ] || ! node_systeme_ok; then [ -n "$NODE_BIN" ] || BESOIN_NODE=1; fi
if [ "$FORCER" = 1 ] || ! python_systeme >/dev/null; then
  [ -n "$(ls -d "$O"/python/cpython-"$PY_VERSION"* 2>/dev/null | head -1)" ] || BESOIN_PY=1
fi

if [ "$VERIFIER" = 1 ]; then
  manque=0
  if [ "$BESOIN_NODE" = 1 ]; then dire "Node.js : manquant (ou trop ancien)"; manque=1; else dire "Node.js : présent"; fi
  if [ "$BESOIN_PY" = 1 ]; then dire "Python : manquant (ou trop ancien)"; manque=1; else dire "Python : présent"; fi
  if node_systeme_ok || [ -n "$NODE_BIN" ]; then
    if navigateur_ok; then dire "Navigateur : présent"; else dire "Navigateur : manquant"; manque=1; fi
  else dire "Navigateur : à vérifier après Node.js"; fi
  exit $manque
fi

mkdir -p "$O/bin" "$BASE/cache"
TMPD="$(mktemp -d "${TMPDIR:-/tmp}/3dpw.XXXXXX")"; trap 'rm -rf "$TMPD"' EXIT

# --- Node.js ----------------------------------------------------------------------------------------------------
if [ "$BESOIN_NODE" = 1 ]; then
  dire "Node.js : téléchargement de la version officielle (≈ 45 Mo)…"
  case "$OS" in mac) suf="darwin-$ARCH.tar.gz" ;; linux) suf="linux-$ARCH.tar.gz" ;; win) suf="win-$ARCH.zip" ;; esac
  sommes="$(curl -fsSL "https://nodejs.org/dist/$NODE_LIGNE/SHASUMS256.txt")" || erreur "liste des versions de Node.js inaccessible"
  ligne="$(printf '%s\n' "$sommes" | grep -E "node-v[0-9.]+-$suf\$" | head -1)"
  [ -n "$ligne" ] || erreur "aucune version de Node.js pour ce système ($suf)"
  fichier="${ligne##* }"; somme="${ligne%% *}"
  telecharger "https://nodejs.org/dist/$NODE_LIGNE/$fichier" "$TMPD/$fichier"
  verifier_empreinte "$TMPD/$fichier" "$somme"
  dezipper "$TMPD/$fichier" "$TMPD"
  rm -rf "$O/node"; mv "$TMPD/${fichier%.tar.gz}" "$O/node" 2>/dev/null || mv "$TMPD/${fichier%.zip}" "$O/node"
  [ -x "$O/node/bin/node" ] && NODE_BIN="$O/node/bin"; [ -x "$O/node/node.exe" ] && NODE_BIN="$O/node"
  dire "Node.js : $("$NODE_BIN/node" -v) installé à part."
fi

# --- Python (uv + Python autonome) -----------------------------------------------------------------------------
UV="$O/bin/uv"; [ "$OS" = win ] && UV="$O/bin/uv.exe"
if [ "$BESOIN_PY" = 1 ]; then
  dire "Python : téléchargement de uv puis de Python $PY_VERSION (≈ 50 Mo)…"
  case "$OS-$ARCH" in
    mac-arm64) a="uv-aarch64-apple-darwin.tar.gz" ;; mac-x64) a="uv-x86_64-apple-darwin.tar.gz" ;;
    linux-arm64) a="uv-aarch64-unknown-linux-gnu.tar.gz" ;; linux-x64) a="uv-x86_64-unknown-linux-gnu.tar.gz" ;;
    win-arm64) a="uv-aarch64-pc-windows-msvc.zip" ;; win-x64) a="uv-x86_64-pc-windows-msvc.zip" ;;
  esac
  if [ ! -x "$UV" ]; then
    telecharger "https://github.com/astral-sh/uv/releases/latest/download/$a" "$TMPD/$a"
    somme="$(curl -fsSL "https://github.com/astral-sh/uv/releases/latest/download/$a.sha256" | cut -d' ' -f1)"
    verifier_empreinte "$TMPD/$a" "$somme"
    mkdir -p "$TMPD/uv"; dezipper "$TMPD/$a" "$TMPD/uv"
    find "$TMPD/uv" -type f \( -name uv -o -name uv.exe -o -name uvx -o -name uvx.exe \) -exec mv {} "$O/bin/" \;
    chmod +x "$O/bin/"uv* 2>/dev/null || true
  fi
  UV_PYTHON_INSTALL_DIR="$O/python" UV_CACHE_DIR="$BASE/cache/uv" "$UV" python install "$PY_VERSION" -q \
    || erreur "installation de Python impossible"
fi
PY_EXE=""
if [ -x "$UV" ] && [ -d "$O/python" ]; then
  PY_EXE="$(UV_PYTHON_INSTALL_DIR="$O/python" UV_PYTHON_PREFERENCE=only-managed "$UV" python find "$PY_VERSION" 2>/dev/null || true)"
fi
if [ -n "$PY_EXE" ]; then
  [ "$OS" = win ] && PY_EXE="$(cygpath -u "$PY_EXE")"
  if [ "$OS" = win ]; then # Windows : le Python autonome s'appelle python.exe ; on ajoute « python3 » pour les commandes du skill
    printf '#!/usr/bin/env bash\nexec "%s" "$@"\n' "$PY_EXE" > "$O/bin/python3"; chmod +x "$O/bin/python3"
  fi
  [ "$BESOIN_PY" = 1 ] && dire "Python : $("$PY_EXE" --version 2>&1) installé à part."
fi

# --- Le fichier qui ajoute ces outils au PATH, commande par commande ------------------------------------------
{
  echo "# Ajoute, pour la commande en cours seulement, les outils installés à part par le skill 3d-premium-website."
  echo "# Rien n'est ajouté au système. Pour tout enlever : supprimer le dossier $BASE"
  dirs="$O/bin"
  [ -n "$NODE_BIN" ] && dirs="$NODE_BIN:$dirs"
  [ -n "$PY_EXE" ] && dirs="$(dirname "$PY_EXE"):$dirs"
  echo "export PATH=\"$dirs:\$PATH\""
  if [ -n "$NODE_BIN" ]; then echo "export npm_config_cache=\"$BASE/cache/npm\""; fi
  if [ -n "$PY_EXE" ]; then
    echo "export UV_PYTHON_INSTALL_DIR=\"$O/python\" UV_CACHE_DIR=\"$BASE/cache/uv\" PIP_CACHE_DIR=\"$BASE/cache/pip\""
  fi
  echo "[ -d \"$O/navigateurs\" ] && export PLAYWRIGHT_BROWSERS_PATH=\"$O/navigateurs\""
  echo "true"
} > "$BASE/env.sh"
# shellcheck disable=SC1091
. "$BASE/env.sh"

# --- Navigateur (seulement s'il n'y en a aucun) ---------------------------------------------------------------
if [ "$NAVIGATEUR" = 1 ] || ! navigateur_ok; then
  dire "Navigateur : aucun Chrome, Chromium ou Edge trouvé, téléchargement de Chromium (≈ 170 Mo)…"
  PLAYWRIGHT_BROWSERS_PATH="$O/navigateurs" npx --yes "playwright-core@$PW_VERSION" install chromium >/dev/null \
    || erreur "téléchargement de Chromium impossible"
  dire "Navigateur : Chromium installé à part."
fi

# --- Bilan --------------------------------------------------------------------------------------------------------
taille="$(du -sh "$BASE" 2>/dev/null | cut -f1)"
dire "Prêt. Outils à part dans $BASE ($taille). Au début de chaque commande : . $BASE/env.sh"
