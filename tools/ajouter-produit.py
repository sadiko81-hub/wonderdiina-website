#!/usr/bin/env python3
"""
Ajoute un produit au catalogue Wonderdiina, en une seule commande.

Exemple :
    python3 tools/ajouter-produit.py \
        --photo ~/Desktop/mon-pack.jpg \
        --sku pack-ramadan \
        --cat packages \
        --price 180 \
        --nom-fr "Coffret Ramadan" \
        --nom-en "Ramadan gift set" \
        --desc-fr "Un mug, un carnet et un marque-page, dans une boîte cadeau." \
        --desc-en "A mug, a notebook and a bookmark in a gift box."

Ce que le script fait :
  1. vérifie que le SKU n'existe pas déjà et que la catégorie existe
  2. crée 2 versions de l'image : <sku>.webp (1000 px) et <sku>-700.webp (700 px)
  3. ajoute la fiche produit dans data/catalog.json (FR + EN)
  4. lance build.py pour reconstruire les 32 pages
  5. affiche un résumé + le poids des images

Options utiles :
  --price-from 90     pour un produit « à partir de 90 MAD » (au lieu de --price)
  --perso-max 24      nombre max de caractères de personnalisation (0 = non personnalisable)
  --featured          place le produit en vedette sur la page d'accueil
  --dry-run           montre ce qui serait fait, sans rien écrire
"""

import argparse
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = os.path.join(ROOT, "data", "catalog.json")
IMG_DIR = os.path.join(ROOT, "assets", "images")
MAX_KO = 300


def die(msg):
    print("✗ " + msg)
    sys.exit(1)


def load_catalog():
    with open(CATALOG, encoding="utf-8") as f:
        return json.load(f)


def make_images(photo, out_dir, sku):
    """Crée <sku>.webp (1000 px) et <sku>-700.webp (700 px)."""
    try:
        from PIL import Image
    except ImportError:
        die("Pillow manquant : lance  pip3 install Pillow")
    if not os.path.exists(photo):
        die(f"photo introuvable : {photo}")

    os.makedirs(out_dir, exist_ok=True)
    big = os.path.join(out_dir, f"{sku}.webp")
    small = os.path.join(out_dir, f"{sku}-700.webp")

    im = Image.open(photo).convert("RGB")

    # grand format : 1000 px sur le plus grand côté
    a = im.copy()
    a.thumbnail((1000, 1000), Image.LANCZOS)
    q = 82
    while True:
        a.save(big, "WEBP", quality=q, method=6)
        if os.path.getsize(big) / 1024 <= MAX_KO or q <= 45:
            break
        q -= 6

    # vignette : 700 px de large
    b = im.copy()
    b.thumbnail((700, 1000), Image.LANCZOS)
    q = 82
    while True:
        b.save(small, "WEBP", quality=q, method=6)
        if os.path.getsize(small) / 1024 <= MAX_KO or q <= 45:
            break
        q -= 6

    return big, small


def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--photo", required=True, help="chemin de la photo d'origine")
    ap.add_argument("--sku", required=True, help="identifiant court, sans espace ni accent (ex : pack-ramadan)")
    ap.add_argument("--cat", required=True, help="catégorie : agenda, mugs, tshirts, keychains, gifts, packages")
    ap.add_argument("--price", type=int, default=None, help="prix en MAD")
    ap.add_argument("--price-from", type=int, default=None, dest="price_from", help="« à partir de » en MAD")
    ap.add_argument("--nom-fr", required=True)
    ap.add_argument("--nom-en", required=True)
    ap.add_argument("--desc-fr", required=True)
    ap.add_argument("--desc-en", required=True)
    ap.add_argument("--perso-max", type=int, default=24, dest="perso_max",
                    help="caractères de personnalisation (0 = non personnalisable)")
    ap.add_argument("--featured", action="store_true", help="mettre en vedette sur l'accueil")
    ap.add_argument("--dry-run", action="store_true", dest="dry")
    args = ap.parse_args()

    if not args.sku.replace("-", "").isalnum() or args.sku != args.sku.lower():
        die("le sku doit être en minuscules, sans espace ni accent (tirets autorisés)")
    if args.price is None and args.price_from is None:
        die("il faut --price (prix fixe) ou --price-from (à partir de)")

    data = load_catalog()
    slugs = [c["slug"] for c in data["categories"]]
    if args.cat not in slugs:
        die(f"catégorie inconnue : {args.cat}\n  catégories valides : {', '.join(slugs)}")
    if any(p["sku"] == args.sku for p in data["products"]):
        die(f"un produit avec le sku « {args.sku} » existe déjà")

    rel_dir = os.path.join("assets", "images", args.cat)
    img_rel = f"/assets/images/{args.cat}/{args.sku}.webp"

    prod = {"sku": args.sku, "cat": args.cat}
    if args.price is not None:
        prod["price"] = args.price
    else:
        prod["priceFrom"] = args.price_from
    prod["img"] = img_rel
    prod["perso"] = args.perso_max > 0
    if args.perso_max > 0:
        prod["persoMax"] = args.perso_max
    prod["fr"] = {"name": args.nom_fr, "desc": args.desc_fr}
    prod["en"] = {"name": args.nom_en, "desc": args.desc_en}

    print("=" * 62)
    print("  AJOUT D'UN PRODUIT — Wonderdiina")
    print("=" * 62)
    print(f"  sku        : {args.sku}")
    print(f"  catégorie  : {args.cat}")
    prix = f"{args.price} MAD" if args.price is not None else f"à partir de {args.price_from} MAD"
    print(f"  prix       : {prix}")
    print(f"  nom        : {args.nom_fr}  /  {args.nom_en}")
    print(f"  image      : {img_rel}")
    print(f"  perso      : {'oui, ' + str(args.perso_max) + ' car.' if prod['perso'] else 'non'}")
    print(f"  vedette    : {'oui' if args.featured else 'non'}")
    print()

    if args.dry:
        print("(mode --dry-run : rien n'a été écrit)")
        return

    big, small = make_images(args.photo, os.path.join(ROOT, rel_dir), args.sku)
    print(f"  ✓ image créée : {os.path.relpath(big, ROOT)}  ({os.path.getsize(big)/1024:.0f} Ko)")
    print(f"  ✓ vignette    : {os.path.relpath(small, ROOT)}  ({os.path.getsize(small)/1024:.0f} Ko)")

    data["products"].append(prod)
    if args.featured and args.sku not in data.get("featured", []):
        data.setdefault("featured", []).append(args.sku)

    shutil.copy2(CATALOG, CATALOG + ".bak")
    with open(CATALOG, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"  ✓ fiche ajoutée dans data/catalog.json  (sauvegarde : data/catalog.json.bak)")
    print(f"    catalogue : {len(data['products'])} produits")

    print("\n  → reconstruction du site…")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "build.py")],
                       cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-1500:])
        print(r.stderr[-1500:])
        die("build.py a échoué — restaure avec : cp data/catalog.json.bak data/catalog.json")
    for line in r.stdout.strip().splitlines()[-3:]:
        print("    " + line)

    print("\n" + "=" * 62)
    print("  PRODUIT AJOUTÉ ✓")
    print("=" * 62)
    print("  Vérifie maintenant avec :  python3 tools/verifier-tout.py")
    print("  Puis ouvre le site (Live Server) et regarde la page de la catégorie.")


if __name__ == "__main__":
    main()
