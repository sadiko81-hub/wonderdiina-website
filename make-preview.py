#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Crée apercu.html : la page d'accueil en UN SEUL fichier autonome
(CSS, polices, JS et images embarqués en base64).

Utilité : visualiser le design sans serveur web, y compris dans un aperçu
qui n'a pas accès au réseau. Le vrai site, lui, reste multi-fichiers.

    python3 make-preview.py
"""

import base64
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))

MIME = {".webp": "image/webp", ".woff2": "font/woff2", ".jpg": "image/jpeg",
        ".png": "image/png", ".svg": "image/svg+xml"}


def data_uri(rel_path):
    abs_path = os.path.join(ROOT, rel_path.lstrip("/"))
    if not os.path.exists(abs_path):
        return None
    ext = os.path.splitext(abs_path)[1].lower()
    mime = MIME.get(ext, "application/octet-stream")
    with open(abs_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def main():
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    css = open(os.path.join(ROOT, "style.css"), encoding="utf-8").read()
    js = open(os.path.join(ROOT, "app.js"), encoding="utf-8").read()

    # 1) polices en base64 dans le CSS
    def font_repl(m):
        uri = data_uri(m.group(1))
        return f'url("{uri}")' if uri else m.group(0)

    css = re.sub(r'url\("(assets/fonts/[^"]+)"\)', font_repl, css)

    # 2) styles + script en ligne
    html = re.sub(r'\s*<link rel="stylesheet"[^>]*>', "", html)
    html = html.replace('<link rel="preload" href="assets/fonts/cormorant-400-latin.woff2" as="font" type="font/woff2" crossorigin>', "")
    html = re.sub(r'\s*<script src="app\.js" defer></script>', "", html)
    html = html.replace("</head>", f"<style>\n{css}\n</style>\n</head>")
    html = html.replace("</body>", f"<script>\n{js}\n</script>\n</body>")

    # 3) images en base64
    def img_repl(m):
        attr, path = m.group(1), m.group(2)
        uri = data_uri(path)
        return f'{attr}="{uri}"' if uri else m.group(0)

    html = re.sub(r'(src|data-img)="((?:assets/)[^"]+)"', img_repl, html)

    # 4) liens internes neutralisés (démo d'une seule page)
    html = re.sub(r'href="(?!#|https?:|mailto:)([^"]*)"', 'href="#demo"', html)
    html = re.sub(r'href="#demo"([^>]*)>', r'href="#demo" onclick="return false"\1>', html)

    # 5) bandeau d'information en haut de l'aperçu
    banner = (
        '<div style="position:fixed;left:0;right:0;bottom:0;z-index:200;'
        'background:#2a2521;color:#f7efe4;font:13px/1.5 -apple-system,Segoe UI,Roboto,sans-serif;'
        'padding:10px 16px;text-align:center">'
        'Aperçu statique de la nouvelle version — les liens internes sont désactivés ici. '
        'Le panier et la personnalisation fonctionnent : essayez « Personnaliser » sur une fiche.'
        '</div>'
    )
    html = html.replace("</body>", banner + "\n</body>")

    html = html.replace("<title>", "<title>Aperçu — ", 1)

    out = os.path.join(ROOT, "apercu.html")
    open(out, "w", encoding="utf-8").write(html)
    print(f"✓ apercu.html écrit ({os.path.getsize(out)/1048576:.2f} Mo)")


if __name__ == "__main__":
    main()
