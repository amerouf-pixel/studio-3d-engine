# Étape 0 : vérifier les outils (avant le questionnaire)

Le skill fait sur l'ordinateur de l'utilisateur tout ce qui doit être exact et sans crédit : vectorisation du logo, rendus
3D de contrôle, mesures, montage du film, captures, tests. Il lui faut donc quelques outils. On les vérifie **avant**
le questionnaire, en une seule fois, pour ne jamais échouer au milieu du travail.

## 1. Ce qu'il faut, et ce qui est facultatif

| Outil | Rôle | Si absent |
|---|---|---|
| **Node.js 20+** | rendus 3D (three.js), captures, enregistrements, tests du site | installé à part, sans mot de passe (§ 3) |
| **Python 3.10+** | vectorisation du logo, mesures, montage, étalonnage | installé à part, sans mot de passe (§ 3) |
| **Navigateur** (Chrome, Chromium ou Edge) | affiche les pages pour les rendus et les captures | Chromium installé à part (≈ 170 Mo) seulement s'il n'y en a aucun |
| ffmpeg | montage et encodage du film | facultatif : un ffmpeg intégré vient avec les paquets Python |
| potrace | tracé du logo | facultatif : une version Python vient avec les paquets Python |
| Connecteur **Higgsfield** + crédits | images photoréalistes et film | jusqu'à la validation 1 on s'en passe ; ensuite, sans lui : mode « génération manuelle » (`higgsfield.md` § 6) |

## 2. Le principe : le moins intrusif possible

- **On vérifie sans rien dire** : `bash ~/.claude/skills/3d-premium-website/scripts/installer_outils.sh --verifier`
  (chemin par défaut du skill ; s'il est installé ailleurs, utiliser son dossier réel)
  (code 0 = tout est là). Tout est là : aucun message, on passe au questionnaire.
- **Il manque quelque chose** : **une seule question**, courte, posée avec `AskUserQuestion` juste avant le
  formulaire 1, jamais un paragraphe technique :
  - header `Outils` ; question : « Pour fabriquer ton site, il me faut deux outils gratuits (Node et Python). Je les
    installe dans un dossier à part, sans rien toucher d'autre sur ton ordinateur ? » ;
  - **Oui, vas-y (recommandé)** — « Environ 1 minute, aucun mot de passe. Pour les enlever un jour, il suffit de
    supprimer le dossier .3d-premium-website de ton dossier personnel. » ;
  - **Non, fais les calculs dans le cloud** — « Mode de secours Higgsfield : un peu plus lent ; vérifie ensuite ton
    journal de crédits. »
- **Sur « oui »** : lancer `bash ~/.claude/skills/3d-premium-website/scripts/installer_outils.sh` **en arrière-plan**
  et enchaîner aussitôt sur le formulaire 1 : l'installation se fait pendant que la personne répond. Une seule commande,
  donc au plus une demande d'autorisation de Claude Code. Ne pas commenter l'installation, sauf si elle échoue.
- **Ensuite**, au début de chaque commande qui utilise Node ou Python :
  `[ -f ~/.3d-premium-website/env.sh ] && . ~/.3d-premium-website/env.sh` (le fichier ajoute les outils au PATH de la
  commande seulement).
- **Si l'installation échoue** (pas de réseau, système exotique) : le dire en une phrase et proposer soit le mode de
  secours (§ 4), soit l'installation classique du § 3 bis.

## 3. Ce que fait l'installateur (`scripts/installer_outils.sh`)
- Garde ce qui est déjà installé et assez récent ; sinon télécharge, depuis les sites officiels et avec vérification
  d'empreinte : **Node.js 22** (nodejs.org, ≈ 45 Mo), **uv** puis **Python 3.12** autonome (≈ 50 Mo), et **Chromium**
  seulement si aucun navigateur n'est trouvé.
- Tout va dans `~/.3d-premium-website/` : aucun profil de terminal, aucun PATH système, aucun logiciel existant
  n'est modifié ; aucun droit administrateur. Avec les paquets du premier projet, compter 300 à 450 Mo.
- Options : `--verifier` (ne télécharge rien), `--forcer` (installe à part même si l'ordinateur a déjà les outils),
  `--navigateur` (télécharge Chromium quand même).
- Testé sur macOS (Apple Silicon) et Linux (x86_64) : environ 15 secondes, puis projet monté et rendu 3D réussi avec
  ces outils. Windows (Git Bash) : prévu, pas encore essayé.

## 3 bis. Installation classique (si la personne préfère ses propres outils)

### macOS
`brew install node python` (Homebrew : `brew -v` ; son installation demande le mot de passe, la personne la lance
elle-même), ou les installeurs officiels de nodejs.org et python.org.

### Windows 10 et 11
```bash
winget install -e --id OpenJS.NodeJS.LTS
winget install -e --id Python.Python.3.12
```
Puis rouvrir le terminal. Python s'appelle souvent `python` ou `py`, et l'environnement du projet est
`.venv\Scripts\python`.

### Linux (Debian, Ubuntu)
```bash
sudo apt install -y python3 python3-venv
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash - && sudo apt install -y nodejs
```
(`sudo` : la personne lance ces commandes elle-même.)

## 4. Mode de secours sans installation : l'ordinateur cloud de Higgsfield

Si l'utilisateur ne peut pas installer Node ou Python, les outils peuvent tourner dans le bac à sable Linux de
Higgsfield (`sandbox_exec`), où Node 22, Python 3.12, ffmpeg et Chromium sont déjà installés. Testé avec le rendu 3D du
logo (4 angles et leurs masques en 3 secondes) et avec la maquette d'un produit inventé (21 vues : design, guides des
images clés, finitions, en 51 secondes, sol réfléchissant compris). Coût : aucun crédit n'a été débité sur le compte de test (formule Ultra,
aucune ligne dans le journal des transactions), mais Higgsfield n'affiche pas de prix pour cet outil et ne dit pas
qu'il est gratuit. Il peut dépendre de la formule ou de limites d'usage : le dire à l'utilisateur et vérifier son
journal des transactions après le premier essai.
Recette :
1. **Envoyer les fichiers** : zipper ce qu'il faut (outils, `work/`, contours du logo), `media_upload` (nom en `.zip`),
   `curl -X PUT … --data-binary @fichier.zip '<upload_url>'` depuis l'ordinateur, `media_confirm` (type `file`), puis
   dans le bac à sable `curl -fsSL -o f.zip '<url>' && unzip -q f.zip`. Ne jamais coller un fichier en base64 dans une
   commande : c'est refusé.
2. **Installer** dans le bac à sable : `npm install` dans `tools/` (≈ 12 s) ; pour Python, un environnement à part et
   **sans la variable `PYTHONPATH`** du bac à sable (sinon pip échoue sur `/root`) :
   `export HOME=/home/user; unset PYTHONPATH; python3 -m venv ~/venv && ~/venv/bin/pip install -q -r tools/requirements.txt`
   (≈ 16 s).
3. **Lancer** : Chrome = `/ms-playwright/chromium-*/chrome-linux64/chrome` (variable `CHROME`), rendu WebGL logiciel
   (`--use-angle=swiftshader --enable-unsafe-swiftshader`, sinon les images sortent noires), serveur
   `python3 -m http.server` lancé et arrêté dans la même commande. Une commande dure 2 minutes au plus (15 minutes en
   tâche de fond) ; les fichiers restent 24 heures.
4. **Regarder et rapatrier** : `image_paths` de `sandbox_exec` pour voir une planche ; pour récupérer les résultats,
   `media_upload`, zip et `curl --upload-file` dans la même commande du bac à sable, `media_confirm`, puis
   téléchargement de l'URL sur l'ordinateur.
Limites : pas de carte graphique (le test des clignotements reste à faire sur l'ordinateur de l'utilisateur), et il
faut quand même un moyen d'ouvrir le site sur son ordinateur (un serveur local, ou une mise en ligne qu'il aura
demandée). C'est un secours pour les étapes de calcul, pas le mode normal.

## 5. Ce qui reste propre au poste de l'utilisateur
- Le test « carte graphique et écran haute densité » (clignotements au retour en arrière) se fait sur sa machine, avec
  son Chrome (`pieges-techniques.md` § 3) : c'est là que les défauts apparaissent.
- Les commandes de ce skill sont écrites pour un terminal de type bash (macOS, Linux, et Git Bash que Claude Code
  utilise sous Windows).
