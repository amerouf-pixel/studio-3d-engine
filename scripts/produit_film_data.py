# Gabarit produit — écrit assets/js/film-data.js (window.FILM) à partir de la sortie du montage et de la carte de vitesse.
# Usage : python -I tools/produit_film_data.py montage.json carte.json assets/js/film-data.js
#   montage.json = JSON imprimé par objet_montage_fondu.py (debuts, fins) ; carte.json = sortie de objet_carte_temps.py.
# Sortie : le fichier .js. Les films doivent s'appeler assets/video/film.mp4 et film-mobile.mp4 (sinon changer ci-dessous).
import sys, json
mo, U = json.load(open(sys.argv[1], encoding='utf-8')), json.load(open(sys.argv[2], encoding='utf-8'))
d = {'fps': 24, 'U': U, 'debuts': mo['debuts'], 'fins': mo['fins'], 'bureau': 'assets/video/film.mp4', 'mobile': 'assets/video/film-mobile.mp4'}
open(sys.argv[3], 'w', encoding='utf-8').write('/* film monté (tools/objet_montage_fondu.py + objet_carte_temps.py) */\nwindow.FILM = ' + json.dumps(d, separators=(',', ':')) + ';\n')
print('ok', len(U), 'images')
