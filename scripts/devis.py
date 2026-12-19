#!/usr/bin/env python3
"""Devis des crédits d'un projet : grille de prix (prix.json) × plan de fabrication (work/plan-devis.json).

À quoi il sert : chiffrer, avant la validation 2 (et dès la validation 1 pour une estimation), chaque poste du projet
avec une seule grille de prix, pour que le coût annoncé soit toujours le même calcul.

Usage (depuis la racine du projet) :
    python3 tools/devis.py [work/plan-devis.json] [--prix tools/prix.json] [--md]

Entrées :
    - la grille `prix.json` (par défaut celle qui est à côté de ce script) : prix d'une image par modèle et résolution,
      prix d'une prise vidéo par modèle et durée ;
    - le plan (par défaut `work/plan-devis.json`) :
        {"titre": "…",
         "images": [{"modele": "nano_banana_3", "resolution": "4k", "nombre": 2, "note": "image maîtresse, 2 essais"}, …],
         "videos": [{"nom": "P2 B → C2", "duree": 6, "prises": 2, "note": "travelling avant"}, …]}
      `nombre` vaut 1 s'il manque ; `prises` vaut 2 s'il manque (règle par défaut des plans en mouvement) ;
      `modele` d'une vidéo vaut `kling4_0` s'il manque.
Sortie : un tableau par poste (images, puis plans du film), les sous-totaux et le total ; si un plan a plus d'une
prise, le total de la formule essentielle (1 prise par plan) en plus. `--md` : les mêmes tableaux en Markdown, à
coller dans le message de la validation 2.
Exemples de plans : `exemple-devis-marque.json`, `exemple-devis-produit.json`.
Python 3.9+, bibliothèque standard seulement.
"""
import argparse
import json
import sys
from decimal import Decimal
from pathlib import Path

ICI = Path(__file__).resolve().parent


def lire_json(chemin, quoi):
    try:
        with open(chemin, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        sys.exit(f"Erreur : {quoi} introuvable ({chemin}).")
    except json.JSONDecodeError as e:
        sys.exit(f"Erreur : {quoi} n'est pas un JSON valide ({chemin}, ligne {e.lineno}) : {e.msg}.")


def cles(d):
    return ", ".join(k for k in d if not k.startswith("_"))


def prix_unitaire(grille, famille, modele, cle):
    modeles = grille.get(famille, {})
    if modele not in modeles:
        sys.exit(f"Erreur : modèle « {modele} » absent de prix.json ({famille}). Connus : {cles(modeles)}.")
    tarifs = modeles[modele]
    if cle not in tarifs or cle.startswith("_"):
        quoi = "résolution" if famille == "images" else "durée (s)"
        sys.exit(f"Erreur : {quoi} « {cle} » sans prix pour {modele}. Prix connus : {cles(tarifs)}.")
    return Decimal(str(tarifs[cle]))


def entier(v, nom, minimum):
    try:
        n = int(v)
    except (TypeError, ValueError):
        sys.exit(f"Erreur : « {nom} » doit être un nombre entier (reçu : {v!r}).")
    if n < minimum or n != float(v):
        sys.exit(f"Erreur : « {nom} » doit être un entier ≥ {minimum} (reçu : {v!r}).")
    return n


def fr(x):
    """Nombre au format français : 30 ; 3,25 ; 262,50."""
    x = Decimal(x)
    if x == x.to_integral_value():
        return str(int(x))
    return f"{x:.2f}".replace(".", ",")


def tableau(entetes, lignes, md, droite):
    if md:
        sep = ["---:" if i in droite else "---" for i in range(len(entetes))]
        out = ["| " + " | ".join(entetes) + " |", "| " + " | ".join(sep) + " |"]
        out += ["| " + " | ".join(l) + " |" for l in lignes]
        return "\n".join(out)
    larg = [max(len(str(r[i])) for r in [entetes] + lignes) for i in range(len(entetes))]
    def ligne(r):
        return "  ".join(str(c).rjust(larg[i]) if i in droite else str(c).ljust(larg[i]) for i, c in enumerate(r)).rstrip()
    return "\n".join([ligne(entetes), ligne(["-" * w for w in larg])] + [ligne(r) for r in lignes])


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="Devis des crédits d'un projet (grille prix.json × plan de fabrication).")
    ap.add_argument("plan", nargs="?", default="work/plan-devis.json", help="plan JSON (défaut : work/plan-devis.json)")
    ap.add_argument("--prix", default=str(ICI / "prix.json"), help="grille de prix (défaut : prix.json à côté du script)")
    ap.add_argument("--md", action="store_true", help="tableaux en Markdown")
    a = ap.parse_args()

    grille = lire_json(a.prix, "la grille de prix")
    plan = lire_json(a.plan, "le plan")
    images, videos = plan.get("images", []), plan.get("videos", [])
    if not images and not videos:
        sys.exit("Erreur : le plan ne contient ni « images » ni « videos ».")

    titre = plan.get("titre", Path(a.plan).stem)
    print(f"## {titre}" if a.md else titre)
    print()

    total_images = Decimal(0)
    if images:
        lignes = []
        for i, im in enumerate(images, 1):
            mod = im.get("modele")
            res = str(im.get("resolution", "")).lower()
            n = entier(im.get("nombre", 1), f"images[{i}].nombre", 0)
            pu = prix_unitaire(grille, "images", mod, res)
            st = pu * n
            total_images += st
            lignes.append([im.get("note", f"image {i}"), mod, res, str(n), fr(pu), fr(st)])
        print(tableau(["Images", "Modèle", "Réglage", "Nombre", "Prix", "Crédits"], lignes, a.md, {3, 4, 5}))
        print()
        print(f"Sous-total images : {fr(total_images)} crédits")
        print()

    total_film, total_film_1 = Decimal(0), Decimal(0)
    plusieurs = False
    if videos:
        lignes = []
        for i, v in enumerate(videos, 1):
            mod = v.get("modele", "kling4_0")
            d = entier(v.get("duree"), f"videos[{i}].duree", 1)
            k = entier(v.get("prises", 2), f"videos[{i}].prises", 1)
            plusieurs = plusieurs or k > 1
            pu = prix_unitaire(grille, "videos", mod, str(d))
            st = pu * k
            total_film += st
            total_film_1 += pu
            nom = v.get("nom", f"plan {i}")
            if v.get("note"):
                nom = f"{nom} ({v['note']})"
            lignes.append([nom, mod, f"{d} s", str(k), fr(pu), fr(st)])
        print(tableau(["Plans du film", "Modèle", "Durée", "Prises", "Prix", "Crédits"], lignes, a.md, {3, 4, 5}))
        print()
        print(f"Sous-total film : {fr(total_film)} crédits")
        print()

    total = total_images + total_film
    print(f"**TOTAL : {fr(total)} crédits**" if a.md else f"TOTAL : {fr(total)} crédits")
    if plusieurs:
        ess = total_images + total_film_1
        print(f"Formule essentielle (1 prise par plan) : {fr(ess)} crédits — risque : un plan raté coûte une prise de plus.")
    print()
    print(f"Grille {Path(a.prix).name} vérifiée le {grille.get('verifie_le', '?')} ; confirmer le prix exact avec "
          "l'estimateur avant la validation 2 (jamais générer depuis un devis).")


if __name__ == "__main__":
    main()
