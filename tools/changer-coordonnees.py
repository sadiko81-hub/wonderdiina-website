#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
changer-coordonnees.py — change ton e-mail et ton numéro WhatsApp PARTOUT,
d'un seul coup, sans risque d'oublier un fichier.

    python3 tools/changer-coordonnees.py --email contact@wonderdiina.com
    python3 tools/changer-coordonnees.py --whatsapp 212661234567
    python3 tools/changer-coordonnees.py --email a@b.com --whatsapp 212661234567

Ce que le script fait :
  1. affiche les valeurs actuelles et te demande confirmation ;
  2. met à jour les SOURCES (build.py, src/app.js) — pour que les prochains builds soient corrects ;
  3. met à jour les 33 pages déjà générées (FR + EN) ;
  4. régénère le site proprement (build.py) ;
  5. vérifie qu'il ne reste AUCUNE ancienne valeur.

Le numéro doit être au format international, sans + ni espaces : 212661234567
"""

import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES_SRC = [
    os.path.join(ROOT, "build.py"),
    os.path.join(ROOT, "src", "app.js"),
]


def collect_html():
    out = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in ("node_modules", ".git", "__pycache__")]
        for f in files:
            if f.endswith(".html"):
                out.append(os.path.join(base, f))
    return out


def current_values():
    build = open(os.path.join(ROOT, "build.py"), encoding="utf-8").read()
    email = re.search(r'^EMAIL\s*=\s*"([^"]+)"', build, re.M)
    phone = re.search(r'^WHATSAPP\s*=\s*"([^"]+)"', build, re.M)
    return (email.group(1) if email else "?"), (phone.group(1) if phone else "?")


def replace_everywhere(old, new):
    files = [f for f in FILES_SRC if os.path.exists(f)] + collect_html()
    touched = 0
    total = 0
    for path in files:
        try:
            txt = open(path, encoding="utf-8").read()
        except Exception:
            continue
        n = txt.count(old)
        if n:
            open(path, "w", encoding="utf-8").write(txt.replace(old, new))
            touched += 1
            total += n
    return touched, total


def main():
    args = sys.argv[1:]
    if not args or "--help" in args or "-h" in args:
        print(__doc__)
        sys.exit(0)

    email = phone = None
    for i, a in enumerate(args):
        if a == "--email" and i + 1 < len(args):
            email = args[i + 1].strip()
        if a == "--whatsapp" and i + 1 < len(args):
            phone = args[i + 1].strip()

    cur_email, cur_phone = current_values()
    print("\nValeurs actuellement dans le site :")
    print(f"   e-mail    : {cur_email}")
    print(f"   WhatsApp  : {cur_phone}\n")

    if email and not re.match(r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$", email):
        print(f"✗ E-mail invalide : {email}")
        sys.exit(1)
    if phone and not re.match(r"^\d{9,15}$", phone):
        print("✗ Numéro invalide. Format attendu : indicatif pays + numéro, sans + ni espaces.")
        print("  Exemple : 212661234567  (Maroc = 212, puis le numéro sans le 0 initial)")
        sys.exit(1)

    if not email and not phone:
        print("Rien à changer. Exemple :")
        print("   python3 tools/changer-coordonnees.py --email contact@wonderdiina.com")
        sys.exit(0)

    rep = input("Confirmer ces changements ? (o/n) ").strip().lower()
    if rep not in ("o", "oui", "y", "yes"):
        print("Annulé, rien n'a été modifié.")
        sys.exit(0)

    if email and email != cur_email:
        t, n = replace_everywhere(cur_email, email)
        print(f"✓ E-mail : {cur_email} → {email}  ({n} remplacements dans {t} fichiers)")

    if phone and phone != cur_phone:
        t, n = replace_everywhere(cur_phone, phone)
        print(f"✓ WhatsApp : {cur_phone} → {phone}  ({n} remplacements dans {t} fichiers)")

    print("\n→ Régénération du site…")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "build.py")],
                       cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-1200:], r.stderr[-1200:])
        print("✗ Le build a échoué. Rien n'est cassé : relance simplement build.py à la main.")
        sys.exit(1)

    # vérification finale : plus aucune ancienne valeur
    # (on ne contrôle QUE les valeurs qui ont réellement changé)
    changed_email = email if (email and email != cur_email) else None
    changed_phone = phone if (phone and phone != cur_phone) else None
    leftover_details = []
    for path in collect_html():
        txt = open(path, encoding="utf-8").read()
        if changed_email and cur_email in txt:
            leftover_details.append(os.path.relpath(path, ROOT) + " (ancien e-mail)")
        if changed_phone and cur_phone in txt:
            leftover_details.append(os.path.relpath(path, ROOT) + " (ancien numéro)")
    leftovers = len(leftover_details)
    if leftovers:
        print(f"⚠️ {leftovers} fichier(s) contiennent encore une ancienne valeur :")
        for d in leftover_details[:5]:
            print("   -", d)
        print("   → relance : python3 build.py")
    else:
        print("✓ Vérification : aucune ancienne valeur ne reste dans les pages.")

    print("\nTerminé. Ouvre index.html avec Live Server pour contrôler :")
    print(f"   e-mail affiché : {email or cur_email}")
    print(f"   lien WhatsApp  : https://wa.me/{phone or cur_phone}")


if __name__ == "__main__":
    main()
