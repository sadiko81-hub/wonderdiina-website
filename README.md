# Wonderdiina — version 2 (refonte)

Site statique reconstruit : design system unique, pages bilingues FR/EN,
images optimisées, tunnel de commande réellement utilisable, accessibilité et SEO de base.

---

## 1. Ouvrir l'aperçu

| Fichier | À quoi ça sert |
|---|---|
| **`apercu.html`** | La page d'accueil en **un seul fichier** (CSS, polices, JS et images embarqués). S'ouvre partout, même sans serveur. Le panier et la personnalisation y fonctionnent. |
| `index.html` + le reste | Le **vrai site** multi-fichiers, à déployer. |
| `../captures/` | Captures de contrôle (desktop, mobile, panier, modale, commande, version EN). |

Pour voir le vrai site en local (les liens relatifs et les pages fonctionnent) :

```bash
cd wonderdiina-v2
python3 -m http.server 8000
# puis http://localhost:8000/index.html
```

---

## 2. Ce qui change par rapport à l'ancien site

| Sujet | Avant | Après |
|---|---|---|
| Poids de la page d'accueil | ≈ 18 Mo | **≈ 790 Ko** (dont images sous la ligne de flottaison) |
| Vidéo d'accueil | 12,7 Mo en autoplay, même en mobile | **supprimée** → image optimisée de 100 Ko |
| Logo | PNG de 3,56 Mo | **SVG de 1,4 Ko** |
| Images | 17 fichiers > 1 Mo, aucun `lazy` | WebP ≤ 120 Ko, variantes 1400/700 px, `lazy` + `width`/`height` |
| Polices | 5 graisses Google Fonts bloquantes | **Cormorant auto-hébergée** (2 fichiers `woff2`, `font-display:swap`, `preload`) + polices système |
| CSS | 12,8 Ko, `!important`, `.product-card` redéfini 4 fois | **un fichier de tokens**, un seul composant carte |
| Navigation | 2 systèmes différents selon les pages | **un seul en-tête**, identique sur les 34 pages |
| Panier | présent sur 8 pages, absent des 5 autres | **présent partout** (tiroir partagé) |
| Personnalisation | inexistante | **modale obligatoire** sur chaque pièce personnalisable, recopiée dans le récapitulatif |
| Commande | lien `paypal.me` au montant modifiable, sans coordonnées | **tunnel complet** : coordonnées, livraison, paiement, référence `WD-…`, récapitulatif WhatsApp + e-mail de secours |
| Langues | sélecteur EN/FR/AR à moitié traduit | **deux sites complets**, `/` en français, `/en/` en anglais, `hreflang` corrects |
| SEO | pas d'Open Graph, pas de JSON-LD, `sitemap` avec URL morte | OG + Twitter Card, JSON-LD `Organization` / `WebSite` / `Product` / `CollectionPage` / `BreadcrumbList`, `sitemap.xml` bilingue, `robots.txt` avec `Sitemap:` |
| Sécurité | aucun en-tête | `_headers` prêt (HSTS, CSP, nosniff, frame-ancestors…), formulaire avec honeypot |
| Accessibilité | contrastes < 3:1, pas de focus, panier non focalisable | contrastes ≥ 4,5:1, `:focus-visible`, dialogues avec piège de focus + Échap, `aria-*`, `prefers-reduced-motion` |
| Fichiers cassés | `calm.mp3`, `mugs.png`, `print.jpg`, favicon | **0 lien mort** (vérifié automatiquement, 1156 références) |

---

## 3. Structure

```
wonderdiina-v2/
├── apercu.html            ← démo autonome (ne pas déployer, ou alors sans lien)
├── index.html  shop.html  agenda.html  mugs.html  tshirts.html
├── keychains.html  gifts.html  packages.html  about.html  contact.html
├── checkout.html  thank-you.html  404.html  terms.html  privacy.html  returns.html
├── en/                    ← le miroir anglais des 16 pages
├── style.css              ← généré depuis src/style.css
├── app.js                 ← généré depuis src/app.js
├── assets/
│   ├── images/…           ← WebP optimisées (1400 px + variantes -700)
│   ├── fonts/             ← Cormorant Garamond (woff2) + fonts.css
│   └── icons/             ← SVG sociaux
├── data/catalog.json      ← LE catalogue : produits, prix, textes par produit
├── src/style.css          ← design system (source)
├── src/app.js             ← panier + tunnel (source)
├── build.py               ← génère les 34 pages + sitemap + robots + logo
├── make-preview.py        ← régénère apercu.html
├── test/smoke.js          ← 30 tests du tunnel d'achat (jsdom)
├── robots.txt  sitemap.xml  _headers  logo.svg  favicon.svg  og-image.jpg
└── README.md
```

**Ne jamais éditer les `.html` à la main** : ils sont écrasés à chaque `python3 build.py`.
Modifier les sources (`data/catalog.json`, `build.py` pour les textes, `src/` pour le style et le comportement), puis :

```bash
python3 build.py && python3 make-preview.py
node test/smoke.js          # optionnel : nécessite jsdom
```

---

## 4. À personnaliser avant la mise en ligne (obligatoire)

1. **Adresse e-mail réelle** — actuellement `hello@wonderdiina.com`, à remplacer dans
   `build.py` (`EMAIL`) et dans `src/app.js` (`CONFIG.email`).
2. **Identifiant Formspree** — les formulaires pointent vers `https://formspree.io/f/xaqllqll`.
   Vérifier que ce formulaire est toujours actif, sinon en créer un nouveau.
3. **Prix « dès … »** — pour les produits à fourchette (ex. « dès 50 MAD »), `data-price`
   contient le prix de départ : le client doit préciser la variante dans le champ de
   personnalisation, et le montant est **revérifié par toi** avant confirmation.
4. **`og-image.jpg`** — générée automatiquement (texte simple). La remplacer par une photo
   de tes créations, 1200 × 630 px, < 200 Ko.
5. **Mentions légales** — ajouter dans `terms.html` / `returns.html` : raison sociale,
   **numéro ICE**, RC, adresse complète. Obligatoire pour vendre en ligne au Maroc.
6. **Frais de livraison** — `35 MAD` et `offerts dès 500 MAD` sont des valeurs de départ :
   ajuster dans `src/app.js` (`CONFIG.shipping`, `freeShippingThreshold`).
7. **Taux EUR indicatif** — `CONFIG.currencyRate` (0,092) sert seulement à l'affichage
   « ≈ … € » dans le panier. Ce n'est pas un prix contractuel.
8. **Photos produits** — idéalement un shooting homogène (même lumière, même fond) puis
   remplacer les fichiers dans `assets/images/` et relancer `python3 build.py`.

---

## 5. Le point sur le paiement (à lire avant de publier)

Cette version **supprime le lien `paypal.me`** (montant modifiable par l'acheteur, aucune
commande enregistrée). À la place :

- le client remplit un **tunnel complet** (nom, téléphone, ville, adresse, livraison, mode de paiement) ;
- une **référence de commande** `WD-AAAAMM-XXXX` est générée ;
- un **récapitulatif complet** (articles, personnalisations, frais, coordonnées) est préparé ;
- le client l'envoie en **un clic sur WhatsApp**, avec un **e-mail de secours** et une
  **impression** possible ; la commande est aussi stockée dans son navigateur ;
- **aucun paiement n'est encaissé par le site** : tu confirmes le montant et le mode de
  paiement avant expédition.

C'est honnête, sécurisé et adapté au marché marocain (WhatsApp + paiement local +
paiement à la livraison). Ce n'est **pas encore** un paiement automatique.

**Prochaine étape recommandée** (dans cet ordre) :

1. **Stripe Payment Links** (gratuit, 10 minutes) : créer un lien par produit ou par panier
   et le proposer dans le message de confirmation. Tu encaisses par carte, sans code.
2. **Shopify Basic** (~30 €/mois) quand le volume le justifie : tu récupères paiement
   automatique, gestion de stock, e-mails transactionnels, avis clients, analytics.
   Cette refonte sert alors de référence graphique (thème custom ou Dawn retravaillé).

Dans les deux cas : ne jamais calculer un montant critique uniquement dans le navigateur.

---

## 6. Mise en ligne sur GitHub Pages + Cloudflare

Le site est déjà servi par GitHub Pages derrière Cloudflare sur `wonderdiina.com`.

```bash
# 1. sauvegarde de l'existant (rollback possible à tout moment)
git checkout -b sauvegarde-avant-v2
git push origin sauvegarde-avant-v2

# 2. branche de travail
git checkout -b refonte-v2

# 3. copier les fichiers de wonderdiina-v2/ dans le dépôt (sans apercu.html, src/, test/)
#    puis :
git add .
git commit -m "Refonte v2 : design system, performance, tunnel de commande, FR/EN"
git push origin refonte-v2
```

Ensuite : ouvrir une Pull Request sur GitHub, relire, puis **merger dans la branche servie
par GitHub Pages** (`main` ou `gh-pages`). Les anciens fichiers non remplacés
(`assets/images/logo.png`, la vidéo, `calm.mp3`…) peuvent être supprimés une fois la
nouvelle version validée — garde-les dans la branche de sauvegarde.

**Cloudflare — en-têtes de sécurité** (GitHub Pages ne permet pas de les définir) :

> Rules → Transform Rules → Modify Response Header → *Set static* → ajouter une à une :

```
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Frame-Options: SAMEORIGIN
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: geolocation=(), microphone=(), camera=()
```

Pour la `Content-Security-Policy`, utiliser celle du fichier `_headers`, en commençant par
`Content-Security-Policy-Report-Only` afin de détecter ce qui casse avant de bloquer.

**Cloudflare — cache** (Caching → Cache Rules) :

- `wonderdiina.com/assets/*` → Edge TTL 1 an, Browser TTL 1 an ;
- `*.html` → cache 10 minutes maximum (le HTML doit rester frais).

Si tu migres un jour vers **Netlify** ou **Cloudflare Pages**, dépose simplement le fichier
`_headers` à la racine : il est déjà prêt et plus complet.

**Redirections à prévoir** (Cloudflare → Rules → Redirect Rules) :

| Ancienne URL | Nouvelle |
|---|---|
| `/products/bff-pack.html` | `/packages.html` |
| `/assets/music/calm.mp3`, `/assets/video/hero-video.mp4` | supprimés (aucune référence) |

---

## 7. Tests

```bash
node test/smoke.js
```

30 vérifications sur le tunnel : ajout direct, modale de personnalisation (validation du
texte vide), quantités, suppression, persistance du panier, sous-total / port / total,
mode de livraison, référence de commande, contenu du message WhatsApp, vidage du panier.
Nécessite `jsdom` (`npm install jsdom`) — installé uniquement pour les tests, pas pour le site.

Vérifications faites à la génération :

- **0 lien mort** sur 1156 références (`href`/`src`) dans les 34 pages ;
- **1 seul `<h1>`** par page, `title`, `description`, `canonical`, `hreflang` présents partout ;
- HTML bien formé (aucune balise non fermée) ;
- poids d'accueil ≈ 790 Ko, plus gros fichier ≈ 120 Ko.

---

## 8. Charte (pour rester cohérent plus tard)

| Élément | Valeur |
|---|---|
| Titres | Cormorant Garamond 600, `--font-display` |
| Texte | police système, 16 px, `line-height: 1.65` |
| Couleurs | crème `#fbf7f1` · sable `#f0e7da` · encre `#2a2521` · terracotta `#8a4d2b` · olive `#47543a` · pêche `#f2d9c3` |
| Espacements | 4 / 8 / 16 / 24 / 40 / 64 / 96 px (`--s1` … `--s7`) |
| Rayons | 8 / 14 / 22 px · boutons en pilule |
| Boutons | principal olive, secondaire blanc bordé, deux maximum par écran |
| Contrastes | texte ≥ 4,5:1, grands titres ≥ 3:1 (vérifié) |
| Photos | format 4:5, même lumière, même fond |
| Ton rédactionnel | première personne, phrases courtes, pas de superlatifs |

L'ancienne police manuscrite (Dancing Script) est volontairement retirée : elle rendait les
paragraphes pénibles à lire et donnait un air « prototype ». Si tu veux la garder, réserve-la
à un seul usage décoratif (une signature sur la page À propos), jamais au corps de texte.

---

## 9. Ce qui reste à faire ensuite

- [ ] Photos produits homogènes (le plus gros gain de qualité perçue)
- [ ] 20 à 30 avis clients avec photos, affichés sur les fiches
- [ ] Paiement automatique (Stripe Payment Links puis Shopify)
- [ ] Analytics respectueux (Plausible) + Search Console + 4 événements e-commerce
- [ ] Mentions légales complètes (ICE, RC, adresse)
- [ ] DNSSEC + SPF/DKIM/DMARC sur le domaine, 2FA sur tous les comptes
- [ ] Versions AR / Darija si la clientèle locale le demande (traduction humaine, pas automatique)
