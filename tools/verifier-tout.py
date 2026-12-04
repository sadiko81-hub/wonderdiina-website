#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verifier-tout.py — contrôle de santé du site avant publication.

    python3 tools/verifier-tout.py

Vérifie 10 points et affiche un verdict clair :
   ✓ tout est bon  →  tu peux publier
   ✗ un point rouge →  la ligne indique quoi corriger
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok = []
bad = []
warn = []


def rel(p):
    return os.path.relpath(p, ROOT)


# 1 — Python
if sys.version_info >= (3, 8):
    ok.append(f"Python {sys.version_info.major}.{sys.version_info.minor}")
else:
    bad.append("Python trop ancien (3.8 minimum requis)")

# 2 — catalogue
cat_path = os.path.join(ROOT, "data", "catalog.json")
try:
    catalog = json.load(open(cat_path, encoding="utf-8"))
    n_prod = len(catalog["products"])
    n_cat = len(catalog["categories"])
    missing = []
    for p in catalog["products"]:
        for k in ("sku", "cat", "price", "img", "fr", "en"):
            if k not in p:
                missing.append(f"{p.get('sku', '?')} : champ « {k} » absent")
    if missing:
        bad.append("catalogue incomplet → " + " ; ".join(missing[:3]))
    else:
        ok.append(f"catalogue valide — {n_prod} produits, {n_cat} catégories")
    if len(catalog.get("featured", [])) not in (3, 4, 6):
        warn.append(f"produits en vedette : {len(catalog.get('featured', []))} "
                    "(4 donne une rangée propre sur ordinateur)")
except Exception as e:
    bad.append(f"catalogue illisible ({e})")

# 3 — pages générées
IGNORE = {"apercu.html", "GUIDE-MODIFICATIONS.html", "GUIDE-MAC-DEBUTANT.html",
          "INSTALLATION-SIMPLE.html", "CLOUDFLARE-PAS-A-PAS.html", "LIRE-MOI-D-ABORD.html",
          "AJOUTER-UN-PRODUIT.html"}
pages_fr = sorted(f for f in os.listdir(ROOT) if f.endswith(".html") and f not in IGNORE)
pages_en = sorted(os.listdir(os.path.join(ROOT, "en"))) if os.path.isdir(os.path.join(ROOT, "en")) else []
if len(pages_fr) >= 16 and len(pages_en) >= 16:
    ok.append(f"{len(pages_fr)} pages FR + {len(pages_en)} pages EN")
else:
    bad.append(f"pages manquantes (FR: {len(pages_fr)}, EN: {len(pages_en)}) — lance build.py")

# 4 — liens et images
broken = []
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in ("node_modules", ".git", "__pycache__")]
    for f in files:
        if not f.endswith(".html") or f in IGNORE:
            continue
        path = os.path.join(base, f)
        txt = open(path, encoding="utf-8", errors="ignore").read()
        for r in re.findall(r'(?:href|src)="([^"]+)"', txt):
            if r.startswith(("http", "mailto:", "#", "data:")):
                continue
            target = r.split("#")[0].split("?")[0]
            if not target:
                continue
            if not os.path.exists(os.path.normpath(os.path.join(base, target))):
                broken.append(f"{rel(path)} → {r}")
if broken:
    bad.append(f"{len(set(broken))} lien(s)/image(s) manquant(s) : " + " ; ".join(sorted(set(broken))[:3]))
else:
    ok.append("aucun lien mort, aucune image manquante")

# 5 — logo
settings_path = os.path.join(ROOT, "settings.json")
if os.path.exists(settings_path):
    s = json.load(open(settings_path, encoding="utf-8"))
    logo = s.get("logo")
    if logo and os.path.exists(os.path.join(ROOT, logo)):
        size = os.path.getsize(os.path.join(ROOT, logo)) / 1024
        if size > 200:
            warn.append(f"logo lourd ({size:.0f} Ko) : viser moins de 50 Ko")
        else:
            ok.append(f"logo en place ({logo}, {size:.0f} Ko)")
    else:
        bad.append(f"logo introuvable : {logo} — relance tools/set-logo.py")
else:
    warn.append("aucun logo personnalisé (signet provisoire) — voir tools/set-logo.py")

if os.path.exists(os.path.join(ROOT, "favicon.png")):
    ok.append("favicon personnalisé")
else:
    warn.append("favicon provisoire (aucun favicon.png)")

# 6 — poids des images
big = []
for base, dirs, files in os.walk(os.path.join(ROOT, "assets", "images")):
    for f in files:
        p = os.path.join(base, f)
        kb = os.path.getsize(p) / 1024
        if kb > 300 and f.endswith((".webp", ".jpg", ".png")):
            big.append(f"{rel(p)} ({kb:.0f} Ko)")
if big:
    warn.append(f"{len(big)} image(s) lourde(s) : " + ", ".join(big[:3]))
else:
    ok.append("toutes les images sont légères (< 300 Ko)")

# 7 — coordonnées
build = open(os.path.join(ROOT, "build.py"), encoding="utf-8").read()
email = re.search(r'^EMAIL\s*=\s*"([^"]+)"', build, re.M)
phone = re.search(r'^WHATSAPP\s*=\s*"([^"]+)"', build, re.M)
email = email.group(1) if email else "?"
phone = phone.group(1) if phone else "?"
if "hello@wonderdiina.com" in email:
    warn.append(f"e-mail encore provisoire ({email}) — tools/changer-coordonnees.py --email …")
else:
    ok.append(f"e-mail : {email}")
ok.append(f"WhatsApp : {phone}")

# 8 — fichiers de l'ancien site encore présents
legacy = []
for f in ("script.js", "lang.json", "assets/video/hero-video.mp4", "assets/music/calm.mp3",
          "assets/images/logo.png"):
    if os.path.exists(os.path.join(ROOT, f)):
        legacy.append(f)
if legacy:
    warn.append("anciens fichiers encore présents (à supprimer du dépôt) : " + ", ".join(legacy[:4]))

# 9 — mentions légales
prose = open(os.path.join(ROOT, "terms.html"), encoding="utf-8").read()
if re.search(r"\bICE\b\s*[:n°]", prose):
    ok.append("mentions légales : ICE présent")
else:
    warn.append("mentions légales : ajouter le numéro ICE, le RC et l'adresse complète (obligatoire au Maroc)")

# 10 — fichiers techniques
TECH = ("robots.txt", "sitemap.xml", "_headers", "og-image.jpg", "CNAME")
tech = [f for f in TECH if os.path.exists(os.path.join(ROOT, f))]
if len(tech) == len(TECH):
    cname = open(os.path.join(ROOT, "CNAME"), encoding="utf-8").read().strip()
    ok.append("robots.txt, sitemap.xml, _headers, og-image.jpg et CNAME (" + cname + ") présents")
else:
    manque = [f for f in TECH if f not in tech]
    bad.append("fichiers techniques manquants : " + ", ".join(manque))
    if "CNAME" in manque:
        bad.append("CNAME absent : wonderdiina.com renverra une erreur 404")

# ------------------------------------------------------------------ affichage
print("\n" + "=" * 62)
print("  CONTRÔLE DU SITE — Wonderdiina")
print("=" * 62 + "\n")
for line in ok:
    print("  ✓ " + line)
for line in warn:
    print("  ⚠ " + line)
for line in bad:
    print("  ✗ " + line)
print()

if bad:
    print("VERDICT : à corriger avant de publier.")
    print("  Corrige les lignes ✗ ci-dessus, puis relance : python3 tools/verifier-tout.py")
    sys.exit(1)
elif warn:
    print("VERDICT : le site fonctionne. Les ⚠ sont des améliorations, pas des blocages.")
    print("  Tu peux publier, puis traiter les ⚠ tranquillement.")
else:
    print("VERDICT : tout est bon. Tu peux publier.")
print()
