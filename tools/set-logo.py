#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
set-logo.py — installe TON logo sur le site Wonderdiina.

    python3 tools/set-logo.py chemin/vers/mon-logo.png
    python3 tools/set-logo.py mon-logo.png --hide-name     (logo déjà écrit avec le nom)
    python3 tools/set-logo.py --reset                      (revenir au signet provisoire)

Ce que fait le script :
  1. vérifie et analyse ton fichier (SVG, PNG, JPG, WebP) ;
  2. rogne les marges vides, redimensionne à une taille web raisonnable ;
  3. écrit assets/images/logo.webp (et logo@2x.webp), + favicon.png / favicon.svg ;
  4. enregistre le réglage dans settings.json ;
  5. relance build.py pour régénérer les 33 pages.

Aucun autre fichier n'est modifié à la main.
"""

import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SETTINGS_PATH = os.path.join(ROOT, "settings.json")
IMG_DIR = os.path.join(ROOT, "assets", "images")
ASSETS = os.path.join(ROOT, "assets")

MAX_PIXELS = 120_000_000      # au-delà : fichier déraisonnable pour le web
TARGET_H = 128                # hauteur du logo servi (affiché à 38-40 px, donc net en Retina)
TARGET_H_2X = 256


def fail(msg):
    print("\n✗ " + msg + "\n")
    sys.exit(1)


def human(nbytes):
    return f"{nbytes/1024:.0f} Ko" if nbytes < 1048576 else f"{nbytes/1048576:.2f} Mo"


def load_settings():
    if os.path.exists(SETTINGS_PATH):
        try:
            return json.load(open(SETTINGS_PATH, encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_settings(data):
    json.dump(data, open(SETTINGS_PATH, "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)


def rebuild():
    print("\n→ Régénération du site…")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "build.py")],
                       cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-1500:], r.stderr[-1500:])
        fail("build.py a échoué. Corrige l'erreur ci-dessus puis relance le script.")
    print(r.stdout.strip())
    if os.path.exists(os.path.join(ROOT, "make-preview.py")):
        subprocess.run([sys.executable, os.path.join(ROOT, "make-preview.py")],
                       cwd=ROOT, capture_output=True, text=True)
        print("→ apercu.html mis à jour aussi.")


# ---------------------------------------------------------------- SVG
def install_svg(path):
    txt = open(path, encoding="utf-8", errors="ignore").read()
    if "<svg" not in txt:
        fail("Ce fichier n'est pas un SVG valide (aucune balise <svg>).")
    os.makedirs(IMG_DIR, exist_ok=True)
    dst = os.path.join(IMG_DIR, "logo.svg")
    shutil.copyfile(path, dst)

    # favicon : le même SVG, avec width/height explicites si absents
    fav = txt
    if "viewBox" in fav and not re.search(r'<svg[^>]*\swidth=', fav):
        fav = re.sub(r"<svg", '<svg width="64" height="64"', fav, count=1)
    open(os.path.join(ROOT, "favicon.svg"), "w", encoding="utf-8").write(fav)

    if os.path.exists(os.path.join(ROOT, "favicon.png")):
        os.remove(os.path.join(ROOT, "favicon.png"))
    return "assets/images/logo.svg", os.path.getsize(dst)


# ---------------------------------------------------------------- raster
def install_raster(path):
    try:
        from PIL import Image
    except ImportError:
        fail("Pillow n'est pas installé. Lance :  pip install pillow")

    Image.MAX_IMAGE_PIXELS = None          # on gère nous-mêmes la limite
    try:
        im = Image.open(path)
        w, h = im.size
    except Exception as e:
        fail(f"Impossible d'ouvrir l'image ({e}).")

    if w * h > MAX_PIXELS:
        fail(
            f"Ton fichier fait {w} × {h} px ({w*h/1e6:.0f} millions de pixels).\n"
            "  C'est beaucoup trop pour un logo web : un logo s'affiche à 38 px de haut,\n"
            "  donc 400 px de haut suffisent (et pèsent moins de 20 Ko).\n\n"
            "  Solutions, au choix :\n"
            "   1. ré-exporte ton logo à 800 px de large maximum depuis ton logiciel ;\n"
            "   2. ou passe-le par https://squoosh.app (gratuit) : tu y mets 800 px de large, WebP qualité 90 ;\n"
            "   3. ou demande-moi de te fournir une version propre à partir du fichier d'origine.\n\n"
            "  Puis relance :  python3 tools/set-logo.py mon-logo-petit.png"
        )

    try:
        im = im.convert("RGBA")
    except MemoryError:
        fail("Mémoire insuffisante pour traiter ce fichier. Ré-exporte-le plus petit (800 px de large).")

    # 1) rogner les marges transparentes (ou blanches si l'image n'a pas d'alpha)
    alpha = im.split()[-1]
    bbox = alpha.getbbox()
    if not bbox:
        bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)

    # 2) redimensionner en conservant le ratio
    w, h = im.size
    def scale(target_h):
        return max(1, round(w * target_h / h))

    logo = im.resize((scale(TARGET_H), TARGET_H), Image.LANCZOS)
    logo2x = im.resize((scale(TARGET_H_2X), TARGET_H_2X), Image.LANCZOS)

    os.makedirs(IMG_DIR, exist_ok=True)
    dst = os.path.join(IMG_DIR, "logo.webp")
    dst2 = os.path.join(IMG_DIR, "logo@2x.webp")
    logo.save(dst, "WEBP", quality=92, method=6)
    logo2x.save(dst2, "WEBP", quality=90, method=6)

    # 3) favicon carré 180×180 (fond transparent conservé)
    side = max(logo.size)
    fav = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    fav.paste(logo, ((side - logo.size[0]) // 2, (side - logo.size[1]) // 2))
    fav = fav.resize((180, 180), Image.LANCZOS)
    fav_png = os.path.join(ROOT, "favicon.png")
    fav.save(fav_png, "PNG", optimize=True)
    fav.save(os.path.join(ROOT, "apple-touch-icon.png"), "PNG", optimize=True)

    if os.path.exists(os.path.join(ROOT, "favicon.svg")):
        os.remove(os.path.join(ROOT, "favicon.svg"))

    return "assets/images/logo.webp", os.path.getsize(dst)


# ---------------------------------------------------------------- main
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]

    if "--reset" in flags:
        if os.path.exists(SETTINGS_PATH):
            os.remove(SETTINGS_PATH)
        for f in ("favicon.png", "apple-touch-icon.png"):
            p = os.path.join(ROOT, f)
            if os.path.exists(p):
                os.remove(p)
        print("↺ Retour au signet provisoire.")
        rebuild()
        return

    if not args:
        print(__doc__)
        print("Exemple :  python3 tools/set-logo.py ~/Bureau/logo-wonderdiina.png")
        sys.exit(1)

    path = os.path.abspath(os.path.expanduser(args[0]))
    if not os.path.exists(path):
        fail(f"Fichier introuvable : {path}")

    ext = os.path.splitext(path)[1].lower()
    if ext not in (".svg", ".png", ".jpg", ".jpeg", ".webp"):
        fail("Format non pris en charge. Utilise un SVG, PNG, JPG ou WebP.")

    size_before = os.path.getsize(path)
    print(f"→ Fichier : {os.path.basename(path)} ({human(size_before)})")

    if ext == ".svg":
        logo_rel, size_after = install_svg(path)
        print(f"✓ SVG installé : logo conservé vectoriel (net à toutes les tailles)")
    else:
        logo_rel, size_after = install_raster(path)
        print(f"✓ Logo optimisé : {human(size_before)} → {human(size_after)}")

    settings = load_settings()
    settings["logo"] = logo_rel
    settings["show_brand_name"] = "--hide-name" not in flags
    settings["logo_height"] = int(settings.get("logo_height", 38))
    save_settings(settings)
    print(f"✓ Réglage enregistré : logo = {logo_rel}, "
          f"nom affiché à côté = {'non' if '--hide-name' in flags else 'oui'}")

    rebuild()
    print("\nTerminé. Ouvre index.html avec Live Server (ou apercu.html) pour vérifier.\n"
          "Pour changer d'avis :  python3 tools/set-logo.py --reset\n"
          "Pour masquer le nom à côté du logo :  python3 tools/set-logo.py mon-logo.png --hide-name")


if __name__ == "__main__":
    main()
