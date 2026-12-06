#!/usr/bin/env python3
"""
Change le prix d'un produit dans le catalogue Wonderdiina, sans risque.

Voir tous les produits et leurs prix :
    python3 tools/changer-prix.py --liste

Changer un prix :
    python3 tools/changer-prix.py --sku verre-hagia --price 80

Changer plusieurs prix d'un coup :
    python3 tools/changer-prix.py --sku verre-hagia --price 80 --sku verre-palestine --price 80

Ce que le script fait :
  1. trouve le produit (ou les produits) par son sku
  2. vérifie que le prix est un nombre entier positif
  3. affiche « avant → après » pour chaque produit
  4. sauvegarde l'ancien catalogue (data/catalog.json.bak)
  5. écrit le nouveau prix
  6. reconstruit le site avec build.py
"""

import argparse
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = os.path.join(ROOT, "data", "catalog.json")


def die(msg):
    print("✗ " + msg)
    sys.exit(1)


def load():
    with open(CATALOG, encoding="utf-8") as f:
        return json.load(f)


def prix_actuel(p):
    if "price" in p:
        return f"{p['price']} MAD"
    if "priceFrom" in p:
        return f"dès {p['priceFrom']} MAD"
    return "—"


def liste(data):
    print("=" * 70)
    print("  CATALOGUE — Wonderdiina")
    print("=" * 70)
    par_cat = {}
    for p in data["products"]:
        par_cat.setdefault(p["cat"], []).append(p)
    for cat in data["categories"]:
        slug = cat["slug"]
        if slug not in par_cat:
            continue
        print(f"\n  ── {cat['fr']['name']} ({len(par_cat[slug])}) ──")
        for p in par_cat[slug]:
            print(f"    {p['sku']:24s} {prix_actuel(p):>14s}   {p['fr']['name']}")
    print(f"\n  Total : {len(data['products'])} produits")
    print("\n  Pour changer un prix : python3 tools/changer-prix.py --sku NOM --price 80")


def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--liste", action="store_true", help="afficher tous les produits et leurs prix")
    ap.add_argument("--sku", action="append", default=[], help="identifiant du produit (répétable)")
    ap.add_argument("--price", action="append", default=[], help="nouveau prix en MAD (répétable)")
    ap.add_argument("--dry-run", action="store_true", dest="dry", help="afficher sans écrire")
    args = ap.parse_args()

    data = load()

    if args.liste or (not args.sku and not args.price):
        liste(data)
        return

    if len(args.sku) != len(args.price):
        die("il faut autant de --sku que de --price\n"
            "  exemple : --sku verre-hagia --price 80")

    # contrôle : tout doit exister et être valide AVANT d'écrire quoi que ce soit
    changements = []
    for sku, raw in zip(args.sku, args.price):
        try:
            nouveau = int(raw)
        except ValueError:
            die(f"« {raw} » n'est pas un prix valide (chiffres seulement, pas de MAD, pas de virgule)")
        if nouveau <= 0:
            die(f"le prix doit être supérieur à 0 (reçu : {nouveau})")
        trouve = [p for p in data["products"] if p["sku"] == sku]
        if not trouve:
            die(f"aucun produit avec le sku « {sku} »\n"
                "  pour voir les skus : python3 tools/changer-prix.py --liste")
        changements.append((trouve[0], nouveau))

    print("=" * 70)
    print("  CHANGEMENT DE PRIX — Wonderdiina")
    print("=" * 70)
    for p, nouveau in changements:
        if "price" in p:
            ancien = f"{p['price']} MAD"
        else:
            ancien = f"dès {p['priceFrom']} MAD"
        print(f"  {p['sku']:22s} {p['fr']['name'][:34]:36s} {ancien:>12s} → {nouveau} MAD")
    print()

    if args.dry:
        print("  (mode --dry-run : rien n'a été écrit)")
        return

    shutil.copy2(CATALOG, CATALOG + ".bak")
    for p, nouveau in changements:
        # on conserve la forme d'origine : price ou priceFrom
        if "price" in p:
            p["price"] = nouveau
        else:
            p["priceFrom"] = nouveau
    with open(CATALOG, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"  ✓ catalogue mis à jour (sauvegarde : data/catalog.json.bak)")

    print("\n  → reconstruction du site…")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "build.py")],
                       cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-1200:])
        print(r.stderr[-1200:])
        die("build.py a échoué — restaure avec : cp data/catalog.json.bak data/catalog.json")
    for line in r.stdout.strip().splitlines()[-2:]:
        print("    " + line)

    print("\n" + "=" * 70)
    print("  PRIX MIS À JOUR ✓")
    print("=" * 70)
    print("  1. vérifie :  python3 tools/verifier-tout.py")
    print("  2. GitHub Desktop : Commit to main  puis  Push origin")
    print("  3. Cloudflare : Purge Everything")


if __name__ == "__main__":
    main()
