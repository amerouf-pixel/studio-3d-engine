# Variante : départ d'un véhicule vu du dessus

Le gabarit produit finit par défaut sur des **pièces tournantes** qui démarrent, puis une montée vers la caméra. Pour un
véhicule (voiture, utilitaire, moto, bateau…), on remplace ce départ par un **départ** vu du dessus, toujours piloté
par le défilement :

1. le véhicule détouré (dernière image du film, nez vers le haut) **accélère vers le haut** et sort du cadre
   (déplacement en `r³` : démarrage doux, puis il file) ;
2. un **flou de vitesse vertical** (filtre SVG `feGaussianBlur` avec un écart-type `0 N` : flou dans l'axe du
   mouvement seulement) grandit avec la vitesse ;
3. une **traînée des feux arrière** (dégradé rouge flouté, en mode `screen`) s'allonge derrière lui ;
4. des **reflets du sol** (4 filets verticaux pointillés) filent vers le bas, de plus en plus vite, pour donner la
   sensation de vitesse ; ils apparaissent au démarrage et s'éteignent quand le véhicule est sorti.

Tout dépend d'une seule valeur, la progression `w` de la transition après la pause sur les chiffres (même horloge
`Se` que le reste de la fin du film) : on peut remonter, tout se rejoue à l'envers, rien ne saute.

## 1. HTML (`index.html`)

Dans `.scene`, **remplacer** le bloc `#net` (calques avec et sans pièces tournantes, disques, 16 `.piece`) par :

```html
<!-- départ : reflets du sol qui filent vers le bas pendant que le véhicule accélère vers le haut -->
<div class="piste" id="piste" aria-hidden="true"><i></i><i></i><i></i><i></i></div>

<!-- vue du dessus détourée : reste seule quand le studio s'efface, puis part vers le haut -->
<div class="plateau plateau--net" id="net" aria-hidden="true">
  <div class="depart" id="depart">
    <div class="trainee" aria-hidden="true"><i id="trainee"></i></div>
    <img class="net__a" id="netA" src="assets/img/vehicule-dessus.webp" alt="" loading="lazy">
  </div>
</div>
```

Après `</footer>` et **avant les balises `<script>`** (site.js lit `#flouV` au chargement : placé après les scripts,
il serait introuvable et la page planterait), le filtre de flou vertical :

```html
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <filter id="flouVitesse" x="-5%" y="-40%" width="110%" height="180%">
    <feGaussianBlur id="flouV" stdDeviation="0 0"/>
  </filter>
</svg>
```

`vehicule-dessus.webp` = calque détouré de la **dernière image du film** :
- avec une maquette 3D du véhicule : `scripts/produit_calque_fin_masque.py` (masque exact recalé) ;
- sans maquette (véhicule photographié ou généré) : `scripts/objet_calque_fin.py`, à partir d'un détourage propre de
  l'image clé d'arrivée (`objet_nettoie.py`, `objet_bouche.py`, `objet_sol.py` pour retirer le reflet du sol).

## 2. CSS (`assets/css/site.css`)

Retirer les règles `.disque`, `.disque::after` et `.depart img.piece`, puis ajouter :

```css
/* reflets du sol : 4 filets pointillés, fixes dans l'écran ; site.js les fait défiler vers le bas */
.piste { position: absolute; inset: 0; z-index: 2; pointer-events: none; opacity: 0; visibility: hidden; }
.piste i { position: absolute; top: -70%; bottom: -10%; width: 2px; filter: blur(1.5px);
  background: repeating-linear-gradient(180deg, transparent 0 140px, rgba(255, 255, 255, 0) 140px,
    rgba(255, 255, 255, .55) 190px, rgba(255, 255, 255, 0) 330px, transparent 330px 520px); }
.piste i:nth-child(1) { left: 26%; } .piste i:nth-child(2) { left: 37%; opacity: .6; }
.piste i:nth-child(3) { left: 63%; opacity: .6; } .piste i:nth-child(4) { left: 74%; }

/* traînée des feux arrière : part de l'arrière du véhicule (bas de la vue du dessus), s'allonge avec la vitesse */
.trainee { position: absolute; inset: 0; pointer-events: none; }
.trainee i { position: absolute; left: 46%; width: 8%; top: 93.2%; height: 0; border-radius: 3px; filter: blur(5px);
  mix-blend-mode: screen; visibility: hidden;
  background: linear-gradient(180deg, rgba(255, 80, 70, .9) 0, rgba(255, 59, 59, .22) 14%, rgba(255, 59, 59, .07) 48%, rgba(255, 59, 59, 0) 100%); }

@media (max-width: 734px) {
  .piste i:nth-child(1) { left: 12%; } .piste i:nth-child(4) { left: 88%; }
}
```

À mesurer sur votre calque : `top` de la traînée = position des feux arrière (en % de la hauteur du calque),
`left` et `width` = centre et largeur entre les deux feux. Autre véhicule, autre lumière : sillage blanc pour un
bateau, lueur orangée pour une tuyère… seule la couleur du dégradé change. Les 4 filets de `.piste`
doivent tomber **à côté** du véhicule, jamais dessus.

## 3. JavaScript (`assets/js/site.js`)

### Éléments
Remplacer la ligne qui récupère `netB`, `disques` et `pieces` :

```js
const mot = $('#mot'), net = $('#net'), depart = $('#depart'), netA = $('#netA');
const piste = $('#piste'), pisteI = $$('#piste i'), trainee = $('#trainee'), flouV = document.getElementById('flouV');
```

Supprimer aussi `SENS`, `TRAIN`, `NC`, `ang`, `piecesOk` (ils ne servent qu'aux pièces tournantes). Garder `vis()` : chaque
élément animé n'a son calque graphique que lorsqu'il est visible.

### Dans `trans(se, p, now, dt)`
Remplacer tout ce qui va de `// pièces tournantes : tours par seconde` jusqu'à `depart.style.opacity = …` (rotation
des pièces, disques, le produit qui se soulève, flotte et monte vers la caméra) par :

```js
    vis(netA, x);                                         // un seul calque : le véhicule entier
    // recul pendant que les chiffres arrivent (inchangé)
    const k = outCubic(range(u, 0.85, 1.65));
    const sc = z * (1 - 0.36 * k);
    net.style.transform = `translate(-50%,-50%) scale(${sc.toFixed(4)})`;
    // départ : r = 0 → 1 pendant que le véhicule sort du cadre (à caler : il doit être sorti avant le passage
    // vers la première photo, déclenché à Se - SB > 1.32)
    const r = reduce ? 0 : range(w, 0.25, 1.15);
    const dy = 150 * r * r * r;                           // vh à l'écran : démarrage doux, puis il file
    const vit = 3 * r * r;                                // vitesse relative, 0 → 3
    depart.style.transform = r > 0 ? `translateY(${(-dy / sc).toFixed(3)}vh)` : '';   // /sc : #depart est dans #net, déjà mis à l'échelle
    depart.style.filter = vit > 0.02 ? 'url(#flouVitesse)' : '';
    flouV.setAttribute('stdDeviation', `0 ${(vit * 9).toFixed(2)}`);                 // flou vertical seulement
    vis(trainee, Math.min(0.85, vit * 1.1));
    trainee.style.height = `${(Math.min(1, vit) * 60 + vit * 25).toFixed(1)}%`;
    vis(piste, sstep(range(w, 0.2, 0.55)) * (1 - sstep(range(w, 0.95, 1.15))));
    const def = 900 * r * r * r * 3.2;                    // px parcourus par les reflets du sol
    pisteI.forEach((el, n) => { el.style.transform = `translateY(${((def * (1 + n * 0.15)) % 520).toFixed(1)}px)`; });
    depart.style.opacity = (1 - sstep(passe)).toFixed(3);
```

`520` = période du motif de `.piste i` (dernière valeur du `repeating-linear-gradient`) : les deux doivent rester
égales, sinon les reflets sautent.

### Mot géant et chiffres
Le départ par défaut « souffle » les lettres et les chiffres vers l'extérieur. Pour un véhicule, un simple fondu au démarrage
est plus juste :
- lettres : remplacer `const b = 0.25 + ad * 0.2, o = sstep(range(w, b, b + 0.42));` par
  `const o = sstep(range(w, 0.1, 0.45));` et, dans le `transform` des lettres, retirer le décalage horizontal
  (`Math.sign(dn) * o * …` → `0`) ;
- chiffres : remplacer `const o = sstep(range(w, 0.32 + n * 0.03, 0.72 + n * 0.03))` par
  `const o = sstep(range(w, 0.25, 0.75))` et mettre `dx = dy = 0` (supprimer `DIR`).

### Réglages
- Durée du départ : les bornes de `range(w, 0.25, 1.15)`. `w` va de 0 (fin de la pause) à `SEND - SB` (1,8).
- Distance : `150` (vh) ; il faut que le véhicule soit entièrement sorti par le haut quand `r = 1`.
- Force du flou : `vit * 9` ; longueur de la traînée : `60` et `25` (en % de la hauteur du calque).
- Mobile : `zoomAt()` grossit déjà la vue du dessus sur écran portrait ; vérifier que la traînée reste derrière le
  véhicule à 390 × 844.

## 4. Tests
`scripts/produit_test_fin.mjs` marche tel quel pour les sauts de `Se`, les « deux véhicules » et la section
suivante qui monte trop tôt : les éléments absents de cette variante (`.piece`, `.disque`, `#netB`) comptent pour 0,
le contrôle « sans pièces ni disques » (produit qui part sans ses pièces tournantes) ne se déclenche donc pas. Regarder le départ image par image avec
`produit_video_fin.mjs`, et compter les calques avec `produit_calques.mjs` (le flou SVG coûte plus cher qu'un flou
CSS : vérifier sur écran haute densité avec carte graphique).
