# Plan de travail — de zéro à la mise en ligne, sans erreur

> À suivre **dans l'ordre**. Chaque étape a un **point de contrôle** (✅) : si le résultat
> n'est pas exactement celui indiqué, arrête-toi et regarde le tableau « Si ça ne marche pas »
> à la fin. Ne passe jamais à l'étape suivante avec un point de contrôle en échec.

---

## Les 3 règles qui évitent 90 % des erreurs

1. **Tu ne modifies jamais un `.html` à la main.** Ils sont générés. Tu modifies
   `data/catalog.json`, `build.py`, `src/style.css` ou `src/app.js`, puis tu lances `python3 build.py`.
2. **Une modification = un build.** Après chaque changement : `python3 build.py`, puis tu rafraîchis
   la page dans le navigateur avec `Ctrl+Shift+R` (force le rechargement, vide le cache).
3. **Tu travailles sur une branche Git, jamais directement sur `main`.** En cas de doute :
   `git checkout sauvegarde-avant-v2` et tout revient comme avant.

---

# PHASE 0 — Installer (10 minutes, une seule fois)

### 0.1 Python
1. Va sur <https://python.org/downloads>, installe la version 3.12 ou plus récente.
2. **Windows** : pendant l'installation, coche la case **« Add python.exe to PATH »** (tout en bas).
3. Installe aussi Pillow (nécessaire pour traiter les images et le logo) :
   ```bash
   pip install pillow
   ```

✅ **Contrôle** — dans le terminal :
```bash
python3 --version      # macOS / Linux  → Python 3.12.x
python --version       # Windows        → Python 3.12.x
```
Si tu vois « command not found » : redémarre l'ordinateur (le PATH n'est lu qu'au démarrage).

### 0.2 VS Code + dossier du projet
1. Installe VS Code, puis les extensions : **Live Server** (Ritwick Dey) et **Prettier**.
2. **Fichier → Ouvrir le dossier…** (`Ctrl+K Ctrl+O`) → choisis le dossier `wonderdiina-v2`.
   ⚠️ Ouvre bien le **dossier**, pas un fichier isolé.
3. Ouvre le terminal intégré : menu **Affichage → Terminal**.

✅ **Contrôle** — tu dois voir à gauche : `assets/`, `data/`, `src/`, `build.py`, `index.html`, `en/`…

### 0.3 Premier build de référence
```bash
python3 build.py
```

✅ **Contrôle** — la console affiche deux lignes vertes :
```
✓ Site généré : 37 entrées à la racine
✓ Poids total du dossier : 6.33 Mo
```
C'est ton état de départ sain. Si ça échoue ici, ne va pas plus loin : le tableau d'erreurs en bas traite ce cas.

---

# PHASE 1 — Ton logo (30 minutes)

## 1.1 Le problème à connaître
Ton fichier actuel `logo.png` (celui du site en ligne) fait **20 556 × 14 813 pixels** pour 3,56 Mo.
Personne n'a besoin de ça : un logo s'affiche à **38 px de haut**. Un fichier aussi grand :
- ne peut pas être converti automatiquement (il faut ~2,5 Go de mémoire) ;
- ralentit le site pour rien ;
- n'apporte aucune qualité supplémentaire à l'écran.

**Il te faut une version légère.** Trois façons, choisis celle qui te convient :

| Option | Comment | Résultat |
|---|---|---|
| **A. Ré-export** (le mieux) | Ouvre ton logo dans ton logiciel (Canva, Illustrator, Figma…) → exporte en **PNG à 800 px de large**, fond transparent. Si tu as le fichier **SVG**, c'est encore mieux. | fichier de 20 à 60 Ko |
| **B. Convertisseur en ligne** | Va sur <https://squoosh.app>, dépose ton `logo.png`, mets **800 px de large**, format **WebP**, qualité **90**, télécharge. | idem |
| **C. Tu me l'envoies** | Joins le fichier ici dans la conversation et je te renvoie une version propre (WebP + favicon + SVG si possible). | je m'en occupe |

## 1.2 Installer le logo sur le site
Une seule commande, depuis le dossier du projet :

```bash
python3 tools/set-logo.py chemin/vers/mon-logo-petit.png
```

Le script :
1. vérifie le fichier et refuse poliment s'il est déraisonnablement grand ;
2. rogne les marges vides autour du dessin ;
3. crée `assets/images/logo.webp` (128 px de haut), `logo@2x.webp`, et les favicons
   `favicon.png` + `apple-touch-icon.png` ;
4. enregistre ton choix dans `settings.json` ;
5. relance `build.py` et `make-preview.py` tout seul : les 33 pages sont mises à jour.

✅ **Contrôle** — la console affiche :
```
✓ Logo optimisé : 24 Ko → 3 Ko
✓ Réglage enregistré : logo = assets/images/logo.webp, nom affiché à côté = oui
✓ Site généré : 40 entrées à la racine
```

### Deux variantes utiles
```bash
# ton logo contient déjà le mot "Wonderdiina" → on retire le nom écrit à côté
python3 tools/set-logo.py mon-logo.png --hide-name

# tu veux revenir au signet provisoire
python3 tools/set-logo.py --reset
```

## 1.3 Vérifier à l'écran
1. Clic droit sur `index.html` → **Open with Live Server**.
2. Regarde l'en-tête en haut à gauche, l'onglet du navigateur (favicon), et le pied de page.

✅ **Contrôle** — ton logo apparaît net en haut à gauche ; le favicon est ton logo (pas l'icône par défaut) ;
dans le pied de page sombre, ton logo est posé sur une petite plaque claire pour rester lisible.

> Si le logo apparaît minuscule ou étiré : ton fichier d'origine a des marges énormes ou un ratio
> inhabituel. Renvoie-moi le fichier, je recadre proprement.

---

# PHASE 2 — Tes coordonnées (15 minutes)

Trois réglages à faire, dans **2 fichiers seulement**.

### 2.1 Ton e-mail
- `build.py` → ligne du haut : `EMAIL = "hello@wonderdiina.com"`
- `src/app.js` → bloc `CONFIG` : `email: 'hello@wonderdiina.com'`

### 2.2 Ton numéro WhatsApp
- `build.py` → `WHATSAPP = "212600499120"`
- `src/app.js` → `whatsapp: '212600499120'`

Format : indicatif pays + numéro, **sans** `+`, sans espaces, sans le 0 initial. Exemple : `212661234567`.

### 2.3 Tes frais de livraison
- `src/app.js` → `CONFIG.shipping` et `freeShippingThreshold` (actuellement 35 MAD, offerts dès 500 MAD)
- `build.py` → bloc `TEXTS → shipping_lines` pour les libellés affichés sur la page de commande

Puis :
```bash
python3 build.py
```

✅ **Contrôle** — ouvre `checkout.html` avec Live Server : les montants affichés dans le récapitulatif
correspondent à tes nouveaux réglages. Clique sur « WhatsApp » en bas à droite : ton numéro apparaît dans l'URL.

---

# PHASE 3 — Ton catalogue : prix, noms, descriptions (1 à 2 heures)

Tout est dans **`data/catalog.json`**. C'est le seul fichier que tu modifieras régulièrement.

### 3.1 Repérer un produit
Cherche `"sku": "mug-custom"` (`Ctrl+F`). Tu verras :

```json
{
  "sku": "mug-custom",
  "cat": "mugs",
  "price": 90,
  "img": "/assets/images/mugs/mug-custom.webp",
  "perso": true,
  "persoMax": 20,
  "fr": { "name": "Mug personnalisé", "desc": "Mug 330 ml avec prénom…" },
  "en": { "name": "Custom mug",       "desc": "330 ml mug with a name…" }
}
```

### 3.2 Modifier un prix
Change **seulement** le nombre, sans guillemets ni « MAD » :

```json
"price": 95,
```

Pour un produit à fourchette (« dès 50 MAD »), ajoute `"priceFrom": true` :

```json
"price": 50,
"priceFrom": true,
```

### 3.3 Modifier un nom ou une description
Écris entre guillemets, dans **les deux langues** (`fr` et `en`). Si tu ne veux pas traduire
tout de suite, recopie le français dans `en` : mieux vaut une page anglaise imparfaite qu'une page vide.

```json
"fr": { "name": "Mug céramique personnalisé", "desc": "Mug 330 ml fait main, prénom gravé au choix." },
"en": { "name": "Personalised ceramic mug",   "desc": "330 ml handmade mug, name engraved to order." }
```

### 3.4 Ajouter ou supprimer un produit
- **Ajouter** : copie un bloc complet (de `{` à `},`) et change au minimum `sku` (unique, sans espace),
  `price`, `img`, `fr` et `en`.
- **Supprimer** : supprime le bloc entier, y compris la virgule qui le sépare du suivant.
- **Ajouter à la page d'accueil** : ajoute son `sku` dans la liste `"featured"` (4 produits, pas plus).

### 3.5 Vérifier que le JSON est valide (indispensable)
```bash
python3 -c "import json;json.load(open('data/catalog.json'));print('JSON valide')"
```

✅ **Contrôle** — `JSON valide` s'affiche. Puis :
```bash
python3 build.py
```
→ doit afficher `✓ Site généré`. Ouvre la boutique avec Live Server : tes nouveaux prix apparaissent
sur la page catégorie **et** dans le panier.

> L'erreur n°1 en JSON : **une virgule en trop** après le dernier produit d'une liste, ou une
> **virgule manquante** entre deux produits. La console te donne le numéro de ligne exact.

---

# PHASE 4 — Tes photos (2 à 3 heures, le plus gros gain de qualité)

### 4.1 Les règles
- Format **portrait 4:5** (par exemple 1200 × 1500 px) pour toutes les photos produits.
- Même lumière, même fond pour toute la série : c'est ce qui fait « marque pro ».
- Poids final : **moins de 150 Ko** par image.

### 4.2 Préparer une photo
Avec ImageMagick (logiciel distinct de Python — vérifie avec `magick -version`), ou en ligne.

**En ligne (le plus simple)** : <https://squoosh.app> → dépose la photo → **Resize 1200 px** →
**WebP qualité 80** → télécharge.

**En ligne de commande**, si ImageMagick est installé (`magick -version` pour vérifier) :
```bash
# version grande (1200 px) et version vignette (700 px)
magick ma-photo.jpg -resize "1200x1500^" -gravity center -extent 1200x1500 -strip -quality 82 assets/images/mugs/mug-custom.webp
magick ma-photo.jpg -resize "700x875^"   -gravity center -extent 700x875   -strip -quality 80 assets/images/mugs/mug-custom-700.webp
```

### 4.3 Remplacer la photo d'un produit
Le nom du fichier ne change pas : tu écrases simplement l'ancien.
Cherche le champ `img` du produit dans `catalog.json` pour connaître le chemin exact :

```json
"img": "/assets/images/mugs/mug-custom.webp"
```
→ tu remplaces `assets/images/mugs/mug-custom.webp` **et** `assets/images/mugs/mug-custom-700.webp`.

✅ **Contrôle** — après `python3 build.py`, la nouvelle photo apparaît dans la catégorie,
sur la page d'accueil si le produit est en vedette, et dans le panier.

### 4.4 L'image de partage (réseaux sociaux)
Remplace `og-image.jpg` (à la racine du projet) par une photo de tes créations :
**1200 × 630 px**, moins de 200 Ko, même nom de fichier.

✅ **Contrôle** — envoie-toi le lien du site sur WhatsApp : l'aperçu doit afficher l'image et le titre.

---

# PHASE 5 — Mentions légales (30 minutes, obligation légale au Maroc)

Dans `build.py`, cherche le bloc `LEGAL = {`. Dans la partie « terms » (CGV), ajoute :

- raison sociale exacte ;
- **numéro ICE** (identifiant commun de l'entreprise) ;
- numéro RC (registre de commerce) ;
- adresse complète de l'atelier ;
- téléphone et e-mail de contact.

Puis `python3 build.py`.

✅ **Contrôle** — ouvre `terms.html` : tes informations apparaissent, dans la version FR **et** EN
(`en/terms.html`).

---

# PHASE 6 — Les tests avant publication (30 minutes)

À faire **sur ton téléphone**, en 4G, pas seulement sur l'ordinateur.

| # | Test | Résultat attendu |
|---|---|---|
| 1 | Accueil → Boutique → Mugs | les 3 mugs s'affichent, photos nettes |
| 2 | « Personnaliser » sur un mug | une fenêtre s'ouvre, le champ texte est actif |
| 3 | Valider sans écrire de texte | message d'erreur, rien n'est ajouté |
| 4 | Écrire « Salma » → Ajouter | le panier s'ouvre, « Salma » apparaît sous le produit |
| 5 | Changer la quantité avec + / − | le total se met à jour |
| 6 | « Finaliser la commande » → remplir le formulaire | le récapitulatif s'affiche avec une référence `WD-…` |
| 7 | Cliquer « Ouvrir WhatsApp » | WhatsApp s'ouvre avec le message complet (articles, personnalisation, adresse, total) |
| 8 | Bouton **EN** | les pages passent en anglais, y compris les produits |
| 9 | Formulaire de contact (avec ta vraie adresse) | tu reçois l'e-mail |
| 10 | Recharger la page après avoir rempli le panier | le panier est toujours là |

Test automatique (facultatif, si Node.js est installé) :
```bash
npm install jsdom
node test/smoke.js
```

✅ **Contrôle** — `Tous les tests passent.`

---

# PHASE 7 — Publier (30 minutes)

### 7.1 Sécuriser l'existant
Sur GitHub, dans ton dépôt `wonderdiina-website` :
**Branches → New branch → `sauvegarde-avant-v2`**. C'est ton bouton « annuler ».

### 7.2 Envoyer la nouvelle version
**Sans terminal** (le plus simple) :
1. Sur la page du dépôt : **Add file → Upload files**.
2. Glisse **tout le contenu** du dossier `wonderdiina-v2` (pas le dossier lui-même : son contenu).
3. Message de commit : `Refonte v2 : design system, performance, tunnel de commande, FR/EN`.
4. **Commit changes** → les fichiers existants sont remplacés, les nouveaux ajoutés.

**Avec le terminal** :
```bash
git checkout -b refonte-v2
git add .
git commit -m "Refonte v2 : design system, performance, tunnel de commande, FR/EN"
git push origin refonte-v2
```
Puis sur GitHub : **Pull Request** → relire → **Merge**.

### 7.3 Nettoyer les anciens fichiers
Une fois la nouvelle version vérifiée, supprime du dépôt : `assets/video/hero-video.mp4` (12,7 Mo),
`assets/music/`, l'ancien `logo.png` géant, `script.js`, l'ancien `style.css`.
Ils restent dans ta branche de sauvegarde.

### 7.4 Attendre et purger le cache
1. Attends 1 à 2 minutes (GitHub reconstruit).
2. Cloudflare → **Caching → Configuration → Purge Everything**.

✅ **Contrôle** — en navigation privée, `wonderdiina.com` affiche le nouveau design, ton logo,
et le parcours d'achat fonctionne.

### 7.5 En-têtes de sécurité (une seule fois)
Cloudflare → **Rules → Transform Rules → Modify Response Header → Create rule** →
« Set static », une ligne par en-tête (valeurs dans le fichier `_headers`) :
`Strict-Transport-Security`, `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`.

### 7.6 Redirection
Cloudflare → **Rules → Redirect Rules** : `/products/bff-pack.html` → `/packages.html`.

---

# PHASE 8 — Après la mise en ligne (1 heure, puis 15 min par mois)

1. **Search Console** : <https://search.google.com/search-console> → ajouter le domaine →
   valider → **Sitemaps** → soumettre `sitemap.xml`.
2. **Mesure d'audience** : Plausible (≈ 9 €/mois, sans cookies) ou Google Analytics 4 (gratuit).
   À insérer dans `build.py`, fonction `head()`, juste avant `</head>`.
3. **2FA** sur GitHub, Cloudflare, PayPal, Instagram.
4. **E-mail du domaine** : ajouter SPF, DKIM et DMARC chez ton hébergeur DNS. Sans ça, n'importe qui
   peut envoyer des e-mails en ton nom.
5. **Sauvegarde mensuelle** : `Code → Download ZIP` du dépôt, rangé sur ton ordinateur.

---

# Si ça ne marche pas — les 10 erreurs les plus fréquentes

| Message / symptôme | Cause | Solution |
|---|---|---|
| `python3: command not found` | Python absent ou PATH non chargé | réinstalle en cochant « Add to PATH », redémarre l'ordinateur |
| `python: can't open file 'build.py'` | tu n'es pas dans le bon dossier | dans le terminal : `cd chemin/vers/wonderdiina-v2` puis relance |
| `json.decoder.JSONDecodeError: Expecting ',' delimiter: line 412` | virgule manquante ou en trop dans `catalog.json` | va à la ligne 412, compare avec le produit voisin |
| `ModuleNotFoundError: No module named 'PIL'` | Pillow absent | `pip install pillow` |
| Le panier ne s'ouvre pas / « 0 » ne bouge pas | page ouverte en `file://` | utilise **Live Server** (jamais de double-clic sur un `.html`) |
| Mes modifications ont disparu | tu as édité un `.html` puis lancé `build.py` | modifie la source (`catalog.json`, `build.py`, `src/`), pas le `.html` |
| Les images ne s'affichent pas après publication | casse des majuscules/minuscules | les noms de fichiers doivent être **exactement** identiques (Linux distingue `Mug.webp` et `mug.webp`) |
| Le site en ligne montre l'ancienne version | cache Cloudflare | Purge Everything, puis `Ctrl+Shift+R` |
| Le logo est énorme ou minuscule | marges ou ratio du fichier d'origine | renvoie-moi le fichier, je le recadre |
| `npm : command not found` (pour les tests) | Node.js non installé | facultatif : ignore le test automatique, fais la Phase 6 à la main |

---

# Journal de progression (à cocher)

- [ ] Phase 0 — Python, VS Code, premier `build.py` réussi
- [ ] Phase 1 — logo installé et vérifié (en-tête + favicon + pied de page)
- [ ] Phase 2 — e-mail, WhatsApp, frais de port
- [ ] Phase 3 — catalogue à jour, `JSON valide`
- [ ] Phase 4 — photos produits + image de partage
- [ ] Phase 5 — mentions légales (ICE, RC, adresse)
- [ ] Phase 6 — les 10 tests passés sur téléphone
- [ ] Phase 7 — publié, cache purgé, en-têtes en place
- [ ] Phase 8 — Search Console + analytics + 2FA + DMARC

---

## Ce qu'il ne faut jamais faire

1. Coller l'ancien `index.html`, `style.css` ou `script.js` par-dessus la v2 (ça annule la refonte).
2. Modifier un `.html` généré puis lancer `build.py` (ton travail est écrasé).
3. Publier sans avoir testé une commande complète sur téléphone.
4. Mettre une clé d'API ou un mot de passe dans un fichier du dépôt (il est public).
5. Supprimer la branche `sauvegarde-avant-v2` avant d'être certain du résultat.
