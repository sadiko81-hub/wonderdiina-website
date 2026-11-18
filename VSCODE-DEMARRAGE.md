# Démarrer dans VS Code — Wonderdiina v2

> Réponse courte : on ne copie-colle **pas** l'ancien HTML. On ouvre le **dossier**,
> on reprend le **contenu** (textes, prix, produits, photos) dans les sources,
> et on régénère. Sinon la refonte est perdue.

---

## 1. Pourquoi ne pas coller l'ancien HTML

| Si tu colles l'ancien HTML… | Conséquence |
|---|---|
| `index.html` ancien | retour de la vidéo de 12,7 Mo, du logo de 3,5 Mo, du `<audio>` qui pointe vers un fichier absent |
| `shop.html` ancien | retour du lien vers `categories/mugs.png` (404) et de l'ancien panier |
| `contact.html` ancien | retour du formulaire sans honeypot et de la redirection vers `sadiko81-hub.github.io` |
| `style.css` ancien | retour des `!important`, des `.product-card` redéfinis 4 fois, des contrastes à 2,1:1 |
| `script.js` ancien | retour du lien `paypal.me` modifiable et du clic sur image qui ajoute au panier |
| `checkout.html` ancien | retour d'un tunnel sans adresse, sans téléphone, sans référence de commande |

Et surtout : les pages `.html` sont **générées**. Si tu les modifies à la main, le prochain
`python3 build.py` écrase ton travail. Une seule source de vérité à la fois.

---

## 2. Le bon réflexe : ouvrir le dossier, pas un fichier

Dans VS Code :

1. **Fichier → Ouvrir le dossier…** (`Ctrl+K Ctrl+O`) → choisis `wonderdiina-v2`
2. Tu dois voir l'arborescence : `src/`, `data/`, `assets/`, `build.py`, `index.html`, `en/`…
3. Ouvre le terminal intégré : **Affichage → Terminal** (`Ctrl+ù` sur clavier AZERTY)
4. Vérifie que tout fonctionne avant de toucher à quoi que ce soit :

```bash
python3 build.py          # doit afficher « ✓ Site généré » et le poids total
```

> Sur Windows, remplace `python3` par `python`, et `magick` par `magick` (ImageMagick).

---

## 3. Ce qu'il faut reprendre de ton ancienne version

Pas le HTML : le **contenu**. Voici où il va maintenant.

| Ce que tu as dans l'ancien site | Où le mettre dans la v2 |
|---|---|
| Les prix | `data/catalog.json` → champ `price` (nombre nu : `90`, pas `"90 MAD"`) |
| Les noms de produits | `data/catalog.json` → `fr.name` et `en.name` |
| Les descriptions | `data/catalog.json` → `fr.desc` et `en.desc` |
| Les produits à fourchette (« 50 – 100 MAD ») | `"priceFrom": true` + le prix de départ dans `price` |
| Les textes d'accueil, la FAQ, le pied de page | `build.py` → bloc `TEXTS` |
| L'histoire de la grand-mère (page About) | déjà intégralement reprise (FR + EN) |
| Les CGV / retours / confidentialité | déjà reprises et complétées → `build.py` → bloc `LEGAL` |
| Ton e-mail, ton numéro WhatsApp | `build.py` (`EMAIL`, `WHATSAPP`) **et** `src/app.js` (`CONFIG`) |
| Les photos | `assets/images/…` en WebP, même nom de fichier + version `-700` |
| Les pages catégories | déjà générées : une par catégorie du catalogue |
| Une page spécifique que tu veux garder | ajoute-la comme modèle dans `build.py` (fonction `build_*`) — sinon elle sera perdue |

---

## 4. Les extensions VS Code utiles (5 minutes)

| Extension | À quoi ça sert ici |
|---|---|
| **Live Server** (Ritwick Dey) | clic droit sur `index.html` → « Open with Live Server » : le site s'ouvre sur `http://127.0.0.1:5500` avec les liens et le panier fonctionnels |
| **Prettier** | formate automatiquement HTML/CSS/JS (`Maj+Alt+F`) |
| **Error Lens** | affiche les erreurs JSON directement sur la ligne (utile dans `catalog.json`) |

> ⚠️ Ne pas double-cliquer sur `index.html` pour l'ouvrir dans le navigateur : en `file://`,
> Chrome bloque `localStorage` et **le panier ne fonctionne pas**. Utilise Live Server.

Vérification du JSON en une commande (attrape une virgule en trop) :

```bash
python3 -c "import json;json.load(open('data/catalog.json'));print('JSON valide')"
```

---

## 5. La boucle de travail

```
1. Modifier   →  data/catalog.json   ou   build.py   ou   src/style.css / src/app.js
2. Régénérer  →  python3 build.py
3. Regarder   →  Live Server (F5 / rafraîchir)
4. Aperçu     →  python3 make-preview.py   (si tu veux le fichier autonome à jour)
5. Tester     →  node test/smoke.js       (facultatif, vérifie le panier)
```

**Rechercher / remplacer dans tout le projet** : `Ctrl+Shift+H`.
Exemple concret : remplacer `hello@wonderdiina.com` par ta vraie adresse dans tous les fichiers d'un coup.

**Attention** : ce remplacement touche aussi les 33 `.html` générés — c'est sans danger,
mais il sera écrasé au prochain build. La source reste `build.py` et `src/app.js`.

---

## 6. Deux façons de travailler — choisis-en une

### Option A — sources + génération (recommandée)

- Tu ne touches jamais aux `.html`.
- Tu modifies `catalog.json`, `build.py`, `src/`.
- Tu lances `python3 build.py` → les 33 pages se mettent à jour, FR et EN, avec le sitemap.
- **Avantage** : une seule correction = appliquée partout, dans les deux langues.
- **Inconvénient** : il faut lancer une commande après chaque modification.

### Option B — édition directe du HTML (si tu préfères le visuel)

- Tu modifies les `.html` à la main dans VS Code.
- **Tu n'utilises plus `build.py`** (sinon il écrase tout) : renomme-le en `build.py.désactivé`.
- **Inconvénient** : chaque correction doit être faite **deux fois** (FR dans `/`, EN dans `/en/`),
  et le catalogue n'a plus d'effet.
- Acceptable pour : changer une phrase, un titre. À éviter pour : un prix, un produit, un texte répété.

> Mon conseil : Option A. C'est exactement la raison pour laquelle l'ancien site est devenu
> difficile à maintenir — il n'y avait pas de source unique.

---

## 7. Publier depuis VS Code (Git)

```bash
git status                          # voir ce qui a changé
git checkout -b refonte-v2          # travailler sur une branche
git add .
git commit -m "Refonte v2 : design system, performance, tunnel de commande, FR/EN"
git push origin refonte-v2
```

Puis sur GitHub : ouvrir une Pull Request, relire, merger dans la branche servie par
GitHub Pages (`main` ou `gh-pages`). L'onglet **Source Control** de VS Code fait la même
chose en cliquant, si tu préfères l'interface.

Garde toujours une branche `sauvegarde-avant-v2` : c'est ton retour arrière en un clic.

---

## 8. Les 6 vérifications avant de publier

- [ ] `python3 build.py` se termine sans erreur
- [ ] `apercu.html` s'ouvre et s'affiche correctement
- [ ] Live Server : accueil → boutique → catégorie → « Personnaliser » → panier → commande
- [ ] Le récapitulatif de commande affiche la référence `WD-…` et le bon total
- [ ] Le bouton EN affiche bien les pages traduites
- [ ] Le formulaire de contact envoie réellement un e-mail (test avec ta propre adresse)
