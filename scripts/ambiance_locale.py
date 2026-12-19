# Dompte une ambiance couleur générée (parcours marque) : la recoloration GPT sort souvent un ciel entier trop saturé
# (« coucher de soleil » générique). Ce script garde la couleur forte seulement dans la lueur basse derrière le sommet,
# laisse le haut du ciel peu saturé et la roche presque neutre, et peut décaler légèrement la teinte. 0 crédit.
# Usage : python -I tools/ambiance_locale.py entree.png sortie.png [sat_haut=0.2] [sat_horizon=0.95] [teinte=0]
#   Réglage de référence pour « Dernière lumière » (or #e8b649) : 0.2 0.95 3. Ensuite : finalise.py … --ambiance.
import sys, numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
s_top = float(sys.argv[3]) if len(sys.argv) > 3 else 0.2
s_hor = float(sys.argv[4]) if len(sys.argv) > 4 else 0.95
dh = float(sys.argv[5]) if len(sys.argv) > 5 else 0
bgr = cv2.imread(src, cv2.IMREAD_COLOR)
hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV_FULL).astype(np.float32)   # H 0-255
H, W = hsv.shape[:2]
y = np.linspace(0, 1, H)[:, None]
# rampe verticale : haut du ciel s_top → horizon (0,68) s_hor → roche 0,55
ramp = np.where(y < 0.68, s_top + (s_hor - s_top) * np.clip((y - 0.15) / 0.53, 0, 1) ** 1.6,
                s_hor + (0.55 - s_hor) * np.clip((y - 0.68) / 0.12, 0, 1))
v = hsv[..., 2] / 255
ramp = ramp * (0.6 + 0.4 * np.clip(v / 0.35, 0, 1))        # ombres moins saturées
hsv[..., 1] = np.clip(hsv[..., 1] * ramp, 0, 255)
hsv[..., 0] = (hsv[..., 0] + dh * 256 / 360) % 256
o = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR_FULL)
cv2.imwrite(out, o)
print('ok', out, 'moyenne RGB', o.reshape(-1, 3)[:, ::-1].mean(0).round(1))
