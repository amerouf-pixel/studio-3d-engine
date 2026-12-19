"""Branche objet/scène — carte « défilement → temps » calée sur le MOUVEMENT RÉEL du film (aucune pause, jamais d'arrêt).
But : « éviter les pauses entre chaque plan qui enlèvent le côté smooth ». Les paliers (temps qui n'avance plus
pendant une légende) et les départs/arrêts amortis à chaque raccord sont à proscrire.
Principe : on mesure l'écart moyen entre images successives, on le borne (plancher = les passages presque immobiles défilent
vite mais pas instantanément ; plafond = les grands mouvements défilent lentement), on lisse (gaussienne sigma 7 images)
pour que la vitesse change en douceur, et U[i] = part du défilement atteinte à l'image i.
usage : python -I tools/objet_carte_temps.py film_maitre.mp4 sortie.json [plage_bonus:facteur ...]
  ex. « 0-116:2.4 » : la révélation (lumière qui monte, peu de pixels qui bougent) garde le temps d'être vue.
sortie : sortie.json = le tableau U (une valeur par image du film).
Gabarit produit : tools/produit_film_data.py montage.json sortie.json assets/js/film-data.js l'écrit dans window.FILM."""
import sys, json, cv2, numpy as np
src, dst = sys.argv[1], sys.argv[2]
bonus = [a.split(':') for a in sys.argv[3:]]
cap = cv2.VideoCapture(src); g = []
while True:
    ok, f = cap.read()
    if not ok: break
    g.append(cv2.GaussianBlur(cv2.cvtColor(cv2.resize(f, (480, 270)), cv2.COLOR_BGR2GRAY).astype(np.float32), (3, 3), 0))
m = np.array([0.0] + [float(np.mean(np.abs(g[i] - g[i - 1]))) for i in range(1, len(g))])
med = float(np.median(m[1:]))
w = np.clip(m, 0.4 * med, 2.2 * med); w[0] = w[1]
for r, k in bonus:
    a, b = map(int, r.split('-')); w[a:b + 1] *= float(k)
ker = np.exp(-0.5 * (np.arange(-21, 22) / 7.0) ** 2); ker /= ker.sum()
ws = np.convolve(np.pad(w, 21, mode='edge'), ker, mode='same')[21:-21]
U = np.concatenate([[0], np.cumsum(ws[1:])]); U /= U[-1]
json.dump([round(float(x), 5) for x in U], open(dst, 'w', encoding='utf-8'), separators=(',', ':'))
print('images', len(U), 'médiane du mouvement', round(med, 3))
# contrôle : vitesse perçue (mouvement par unité de défilement) ; un pic isolé à un raccord = saut visible
r = m / np.maximum(ws, 1e-6)
pics = [i for i in range(2, len(r) - 2) if r[i] > 2.2 * np.median(r[i - 2:i + 3])]
print('pics de vitesse perçue (images) :', pics[:20] or 'aucun')
