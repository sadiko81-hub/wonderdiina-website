#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wonderdiina — générateur de site statique.

    python3 build.py

Produit à la racine de ce dossier :
  index.html, shop.html, agenda.html, mugs.html, tshirts.html, keychains.html,
  gifts.html, packages.html, about.html, contact.html, checkout.html,
  thank-you.html, 404.html, terms.html, privacy.html, returns.html
  + le miroir anglais dans /en/
  + robots.txt, sitemap.xml, logo.svg, favicon.svg, og-image.jpg, _headers

Modifier le catalogue → data/catalog.json
Modifier les textes   → bloc TEXTS ci-dessous
Ne jamais éditer les .html générés à la main : ils seront écrasés.
"""

import json
import os
import shutil
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://wonderdiina.com"
WHATSAPP = "212600499120"   # format international, sans + ni espaces
EMAIL = "wonderdiina@gmail.com"
INSTAGRAM = "https://instagram.com/wonderdiina4"
FACEBOOK = "https://facebook.com/wonderdiina4"
TODAY = date.today().isoformat()

CAT = json.load(open(os.path.join(ROOT, "data", "catalog.json"), encoding="utf-8"))

# Réglages optionnels écrits par tools/set-logo.py (logo, nom affiché ou non)
SETTINGS = {}
_settings_path = os.path.join(ROOT, "settings.json")
if os.path.exists(_settings_path):
    try:
        SETTINGS = json.load(open(_settings_path, encoding="utf-8"))
    except Exception:
        SETTINGS = {}
LOGO_FILE = SETTINGS.get("logo")                      # ex. "assets/images/logo.webp"
SHOW_BRAND_NAME = SETTINGS.get("show_brand_name", True)
LOGO_HEIGHT = int(SETTINGS.get("logo_height", 38))


def brand_mark(lang, footer=False):
    """Logo de l'en-tête / du pied de page : image fournie par la boutique, ou signet par défaut."""
    if LOGO_FILE:
        name_hidden = not SHOW_BRAND_NAME
        cls = "brand-logo brand-logo--footer" if footer else "brand-logo"
        alt = "Wonderdiina" if name_hidden else ""
        h = 30 if footer else LOGO_HEIGHT
        return (f'<img class="{cls}" src="{L(lang, LOGO_FILE)}" alt="{alt}" '
                f'height="{h}" style="height:{h}px;width:auto" decoding="async">')
    return LOGO_MARK
PRODUCTS = {p["sku"]: p for p in CAT["products"]}
CATEGORIES = {c["slug"]: c for c in CAT["categories"]}

# ----------------------------------------------------------------------------
# Textes (fr = langue principale à la racine, en = miroir dans /en/)
# ----------------------------------------------------------------------------
TEXTS = {
    "fr": {
        "lang": "fr", "lang_label": "FR", "other_lang": "en", "other_label": "EN",
        "brand_tag": "Créations bohèmes faites main",
        "announce": "Livraison offerte dès 500 MAD au Maroc · Fait main à Agadir",
        "nav": {"home": "Accueil", "shop": "Boutique", "about": "À propos", "contact": "Contact"},
        "skip": "Aller au contenu",
        "cart": "Panier", "open_cart": "Ouvrir le panier",
        "hero_title": "Des objets faits main,<br>pensés pour offrir.",
        "hero_text": "Agendas, mugs, coffrets et petites attentions personnalisées — façonnés à Agadir, expédiés au Maroc et partout dans le monde.",
        "hero_cta": "Découvrir la boutique", "hero_cta2": "Nous écrire sur WhatsApp",
        "trust": ["Fait main à Agadir", "Personnalisation gratuite", "Livraison Maroc 2 à 4 jours", "Paiement sécurisé"],
        "featured_kicker": "Sélection", "featured_title": "Les pièces les plus offertes",
        "featured_text": "Chaque pièce est réalisée à la commande. Choisissez un objet, ajoutez le texte à graver, on s’occupe du reste.",
        "featured_all": "Voir toute la boutique",
        "cats_kicker": "Boutique", "cats_title": "Trouver le cadeau juste",
        "cats_text": "Six familles de créations, toutes personnalisables avec un prénom, une date ou une photo.",
        "story_kicker": "Une petite histoire", "story_title": "« Quand tu crées avec paix, tu offres la paix. »",
        "story_quote": "C’est ce que me répétait ma grand-mère, qui créait tout de ses mains.",
        "story_body": "J’ai grandi en regardant ma grand-mère fabriquer de la beauté. Elle m’a appris que l’artisanat est une affaire d’intention : de la patience, de l’amour, et une petite prière dans chaque pièce. Wonderdiina, c’est la continuité de ses mains — des carnets, des mugs, des coffrets faits avec calme et soin, pour éclairer le quotidien de quelqu’un.",
        "story_cta": "Lire l’histoire complète",
        "how_kicker": "Comment ça marche", "how_title": "Commander un cadeau personnalisé, en trois étapes",
        "how": [
            ("Choisir la pièce", "Parcourez la boutique et ouvrez la fiche qui vous plaît. Le prix affiché est le prix final."),
            ("Écrire la personnalisation", "Prénom, date, petit mot ou photo : vous l’indiquez au moment de l’ajout au panier. Un aperçu vous est demandé avant validation."),
            ("Valider la commande", "Récapitulatif clair, frais de livraison affichés, confirmation par WhatsApp ou e-mail. Expédition sous 2 à 5 jours ouvrés.")
        ],
        "faq_kicker": "Questions fréquentes", "faq_title": "Ce qu’on nous demande le plus",
        "faq": [
            ("Quels sont les délais ?", "Fabrication en 2 à 5 jours ouvrés, puis livraison en 2 à 4 jours au Maroc et 5 à 10 jours à l’international. Pour une date précise, écrivez-nous sur WhatsApp avant de commander."),
            ("La personnalisation est-elle payante ?", "Non. Le texte ou le prénom sont inclus dans le prix. Seule la personnalisation photo sur certains produits (coques, t-shirts) peut ajouter un supplément, indiqué sur la fiche."),
            ("Puis-je retourner un article ?", "Les articles non personnalisés peuvent être retournés sous 7 jours. Les pièces personnalisées ne sont ni échangées ni remboursées, sauf défaut de fabrication — c’est pourquoi nous vous demandons de vérifier l’orthographe avant validation."),
            ("Livrez-vous à l’international ?", "Oui, partout dans le monde. Les frais sont calculés selon le poids et la destination : écrivez-nous, nous vous envoyons le montant exact avant paiement."),
            ("Comment payer ?", "Paiement à la confirmation (WhatsApp), virement bancaire, PayPal ou espèces à la livraison sur Agadir et sa région. Aucune donnée bancaire n’est stockée sur ce site.")
        ],
        "newsletter_title": "Une nouveauté par mois, pas plus",
        "newsletter_text": "Nouvelles créations, dates de livraison pour les fêtes, petites histoires d’atelier.",
        "newsletter_placeholder": "Votre e-mail", "newsletter_btn": "Je m’inscris",
        "footer_shop": "Boutique", "footer_help": "Aide", "footer_legal": "Informations",
        "footer_links_help": [("Contact", "/contact.html"), ("Livraison & retours", "/returns.html"), ("Questions fréquentes", "/index.html#faq")],
        "footer_rights": "Tous droits réservés.",
        "footer_note": "Site artisanal — pièces uniques, légères variations bienvenues.",
        "add": "Commander", "add_simple": "Ajouter au panier", "personalise": "Personnaliser",
        "from": "dès", "badge_perso": "Personnalisable",
        "empty_cart": "Votre panier est vide",
        "checkout": "Finaliser la commande", "continue": "Continuer mes achats",
        "cart_title": "Votre panier", "cart_total": "Total", "cart_shipping_note": "Frais de livraison ajoutés à l’étape suivante.",
        "close": "Fermer",
        "perso_title": "Personnaliser", "perso_text_label": "Texte à personnaliser",
        "perso_note_label": "Précisions (couleur, modèle, photo…)", "perso_note_placeholder": "Ex. : mug blanc, prénom en écriture cursive, photo envoyée par WhatsApp",
        "qty": "Quantité", "confirm": "Ajouter au panier",
        "contact_title": "Écrivez-nous",
        "contact_text": "Une question sur une pièce, une date de livraison, une commande spéciale ? Nous répondons du lundi au samedi, sous 24 h.",
        "form_name": "Nom", "form_email": "E-mail", "form_phone": "Téléphone (WhatsApp)", "form_message": "Votre message",
        "form_send": "Envoyer le message",
        "form_privacy": "Vos informations servent uniquement à répondre à votre message. Voir la",
        "wa_cta": "Discuter sur WhatsApp",
        "order_title": "Votre commande",
        "order_contact_legend": "Vos coordonnées",
        "order_delivery_legend": "Livraison",
        "order_payment_legend": "Mode de paiement",
        "order_notes": "Remarques (optionnel)",
        "order_submit": "Envoyer ma commande",
        "order_disclaimer": "Vous serez redirigé vers WhatsApp avec un récapitulatif complet à nous envoyer. Nous confirmons le montant, le délai et le mode de paiement avant toute expédition.",
        "order_ref_label": "Votre référence",
        "order_recap_text": "Conservez cette référence. Nous vous répondons sur WhatsApp avec la confirmation et les instructions de paiement.",
        "order_send_wa": "Ouvrir WhatsApp", "order_send_mail": "Envoyer par e-mail", "order_print": "Imprimer le récapitulatif",
        "field_required": "obligatoire",
        "404_title": "Cette page n’existe pas", "404_text": "Le lien est peut-être ancien. Voici par où continuer.",
        "back_home": "Retour à l’accueil",
        "view": "Voir", "all_cats": "Toutes les catégories",
        "shipping_lines": {
            "ma_std": ("Maroc — colis suivi", "2 à 4 jours ouvrés"),
            "intl": ("International", "5 à 10 jours ouvrés"),
            "cod": ("Remise en main propre (Agadir)", "sur rendez-vous")
        },
        "payment_lines": {
            "wa": ("Confirmation WhatsApp", "Nous vous envoyons le récapitulatif et les instructions de paiement."),
            "transfer": ("Virement bancaire", "Coordonnées envoyées après confirmation de la commande."),
            "paypal": ("PayPal", "Lien de paiement envoyé par e-mail ou WhatsApp."),
            "cod": ("Espèces à la livraison", "Agadir et région uniquement, sur rendez-vous.")
        },
    },
    "en": {
        "lang": "en", "lang_label": "EN", "other_lang": "fr", "other_label": "FR",
        "brand_tag": "Handmade boho creations",
        "announce": "Free delivery in Morocco from 500 MAD · Handmade in Agadir",
        "nav": {"home": "Home", "shop": "Shop", "about": "About", "contact": "Contact"},
        "skip": "Skip to content",
        "cart": "Cart", "open_cart": "Open cart",
        "hero_title": "Handmade pieces,<br>made to be given.",
        "hero_text": "Planners, mugs, gift sets and small personalised attentions — crafted in Agadir, shipped across Morocco and worldwide.",
        "hero_cta": "Browse the shop", "hero_cta2": "Message us on WhatsApp",
        "trust": ["Handmade in Agadir", "Free personalisation", "Morocco delivery 2–4 days", "Secure checkout"],
        "featured_kicker": "Selection", "featured_title": "The pieces most often gifted",
        "featured_text": "Every piece is made to order. Pick an object, add the text to engrave, we handle the rest.",
        "featured_all": "See the whole shop",
        "cats_kicker": "Shop", "cats_title": "Find the right gift",
        "cats_text": "Six families of creations, all personalisable with a name, a date or a photo.",
        "story_kicker": "A little story", "story_title": "“When you create with peace, you offer peace.”",
        "story_quote": "That is what my grandmother kept telling me, she who made everything with her hands.",
        "story_body": "I grew up watching my grandmother make beauty. She taught me that craft is a matter of intention: patience, love, and a little prayer inside every piece. Wonderdiina is the continuation of her hands — notebooks, mugs and gift sets made with calm and care, to brighten someone’s everyday life.",
        "story_cta": "Read the full story",
        "how_kicker": "How it works", "how_title": "Order a personalised gift in three steps",
        "how": [
            ("Pick the piece", "Browse the shop and open the piece you like. The price you see is the final price."),
            ("Write the personalisation", "Name, date, short message or photo: you add it when adding to cart. We ask you to check it before confirming."),
            ("Confirm the order", "Clear summary, shipping costs shown, confirmation by WhatsApp or email. Dispatched within 2–5 working days.")
        ],
        "faq_kicker": "FAQ", "faq_title": "What people ask us most",
        "faq": [
            ("What are the lead times?", "Production takes 2–5 working days, then delivery within 2–4 days in Morocco and 5–10 days internationally. For a specific date, message us on WhatsApp before ordering."),
            ("Is personalisation extra?", "No. Text or name is included in the price. Only photo personalisation on some products (phone cases, T-shirts) may add a small supplement, shown on the product page."),
            ("Can I return an item?", "Non-personalised items can be returned within 7 days. Personalised pieces are neither exchanged nor refunded unless faulty — that is why we ask you to check the spelling before confirming."),
            ("Do you ship internationally?", "Yes, worldwide. Shipping is calculated by weight and destination: message us and we send the exact amount before payment."),
            ("How do I pay?", "Payment on confirmation (WhatsApp), bank transfer, PayPal, or cash on delivery in Agadir and the region. No card details are stored on this site.")
        ],
        "newsletter_title": "One new creation a month, no more",
        "newsletter_text": "New pieces, holiday delivery dates, small workshop stories.",
        "newsletter_placeholder": "Your email", "newsletter_btn": "Subscribe",
        "footer_shop": "Shop", "footer_help": "Help", "footer_legal": "Information",
        "footer_links_help": [("Contact", "/contact.html"), ("Shipping & returns", "/returns.html"), ("FAQ", "/index.html#faq")],
        "footer_rights": "All rights reserved.",
        "footer_note": "Artisanal site — one-of-a-kind pieces, slight variations welcome.",
        "add": "Order", "add_simple": "Add to cart", "personalise": "Personalise",
        "from": "from", "badge_perso": "Personalisable",
        "empty_cart": "Your cart is empty",
        "checkout": "Complete the order", "continue": "Continue shopping",
        "cart_title": "Your cart", "cart_total": "Total", "cart_shipping_note": "Shipping costs are added at the next step.",
        "close": "Close",
        "perso_title": "Personalise", "perso_text_label": "Text to personalise",
        "perso_note_label": "Details (colour, model, photo…)", "perso_note_placeholder": "E.g. white mug, name in script, photo sent via WhatsApp",
        "qty": "Quantity", "confirm": "Add to cart",
        "contact_title": "Write to us",
        "contact_text": "A question about a piece, a delivery date, a special order? We answer Monday to Saturday, within 24 hours.",
        "form_name": "Name", "form_email": "Email", "form_phone": "Phone (WhatsApp)", "form_message": "Your message",
        "form_send": "Send message",
        "form_privacy": "Your details are only used to answer your message. See the",
        "wa_cta": "Chat on WhatsApp",
        "order_title": "Your order",
        "order_contact_legend": "Your details",
        "order_delivery_legend": "Delivery",
        "order_payment_legend": "Payment method",
        "order_notes": "Notes (optional)",
        "order_submit": "Send my order",
        "order_disclaimer": "You will be redirected to WhatsApp with a complete summary to send us. We confirm the amount, lead time and payment method before shipping.",
        "order_ref_label": "Your reference",
        "order_recap_text": "Keep this reference. We reply on WhatsApp with confirmation and payment instructions.",
        "order_send_wa": "Open WhatsApp", "order_send_mail": "Send by email", "order_print": "Print the summary",
        "field_required": "required",
        "404_title": "This page does not exist", "404_text": "The link may be old. Here is where to go next.",
        "back_home": "Back to home",
        "view": "View", "all_cats": "All categories",
        "shipping_lines": {
            "ma_std": ("Morocco — tracked parcel", "2–4 working days"),
            "intl": ("International", "5–10 working days"),
            "cod": ("Hand delivery (Agadir)", "by appointment")
        },
        "payment_lines": {
            "wa": ("WhatsApp confirmation", "We send you the summary and payment instructions."),
            "transfer": ("Bank transfer", "Details sent after order confirmation."),
            "paypal": ("PayPal", "Payment link sent by email or WhatsApp."),
            "cod": ("Cash on delivery", "Agadir and region only, by appointment.")
        },
    },
}

LEGAL = {
    "terms": {
        "fr": ("Conditions générales de vente", "terms", [
            ("Objet", ["Les présentes conditions régissent les ventes réalisées sur wonderdiina.com. Toute commande implique leur acceptation sans réserve."]),
            ("Nos produits", ["Toutes les pièces sont fabriquées ou imprimées à la main à Agadir. De légères variations de couleur, de texture ou de placement d’impression sont inhérentes au travail artisanal et ne constituent pas un défaut."]),
            ("Prix et commande", ["Les prix sont affichés en dirhams marocains (MAD), toutes taxes comprises, hors frais de livraison. La commande est confirmée après validation du récapitulatif et réception du paiement (ou de l’accord de paiement à la livraison)."]),
            ("Personnalisation", ["Le client est responsable du texte, de l’orthographe et des visuels fournis. Une fois la fabrication lancée, aucune modification n’est possible. Les pièces personnalisées ne peuvent être ni échangées ni remboursées, sauf défaut de fabrication."]),
            ("Livraison", ["Fabrication en 2 à 5 jours ouvrés. Livraison en 2 à 4 jours au Maroc, 5 à 10 jours à l’international. Les retards douaniers ne sont pas de notre responsabilité."]),
            ("Propriété intellectuelle", ["Les visuels, textes et motifs du site sont la propriété de Wonderdiina et ne peuvent être réutilisés sans autorisation écrite."]),
        ]),
        "en": ("Terms of sale", "terms", [
            ("Scope", ["These terms govern sales made on wonderdiina.com. Any order implies their unconditional acceptance."]),
            ("Our products", ["All pieces are made or printed by hand in Agadir. Slight variations in colour, texture or print placement are inherent to artisanal work and are not defects."]),
            ("Prices and orders", ["Prices are shown in Moroccan dirham (MAD), all taxes included, excluding shipping. An order is confirmed once the summary is validated and payment received (or cash-on-delivery agreed)."]),
            ("Personalisation", ["The customer is responsible for the text, spelling and artwork provided. Once production has started, no changes are possible. Personalised pieces cannot be exchanged or refunded unless faulty."]),
            ("Delivery", ["Production in 2–5 working days. Delivery in 2–4 days in Morocco, 5–10 days internationally. Customs delays are outside our responsibility."]),
            ("Intellectual property", ["Visuals, texts and patterns on this site belong to Wonderdiina and may not be reused without written permission."]),
        ]),
    },
    "privacy": {
        "fr": ("Politique de confidentialité", "privacy", [
            ("Données collectées", ["Nous collectons uniquement les données nécessaires au traitement d’une commande : nom, adresse, téléphone, e-mail et détails de personnalisation. Aucune donnée bancaire n’est stockée sur ce site."]),
            ("Utilisation", ["Ces données servent à fabriquer, expédier et suivre votre commande, et à répondre à vos messages. Nous ne vendons ni ne partageons vos données avec des tiers, hors prestataires nécessaires à la livraison et au paiement."]),
            ("Conservation", ["Les données de commande sont conservées 3 ans pour des raisons comptables et de garantie, puis supprimées."]),
            ("Vos droits", ["Conformément à la loi marocaine 09-08, vous pouvez demander l’accès, la rectification ou la suppression de vos données en écrivant à " + EMAIL + "."]),
            ("Cookies", ["Le site n’utilise que le stockage local nécessaire au panier et à la langue choisie. Aucun cookie publicitaire n’est déposé. Si une mesure d’audience est ajoutée, un bandeau de consentement sera mis en place avant son activation."]),
        ]),
        "en": ("Privacy policy", "privacy", [
            ("Data collected", ["We only collect the data required to process an order: name, address, phone, email and personalisation details. No card details are stored on this site."]),
            ("Use", ["This data is used to make, ship and track your order and to answer your messages. We never sell or share your data with third parties, except providers required for delivery and payment."]),
            ("Retention", ["Order data is kept for 3 years for accounting and warranty purposes, then deleted."]),
            ("Your rights", ["Under Moroccan law 09-08, you may request access, correction or deletion of your data by writing to " + EMAIL + "."]),
            ("Cookies", ["This site only uses local storage required for the cart and the chosen language. No advertising cookies are set. If analytics are added, a consent banner will be implemented before activation."]),
        ]),
    },
    "returns": {
        "fr": ("Livraison & retours", "returns", [
            ("Délais", ["Fabrication : 2 à 5 jours ouvrés. Maroc : 2 à 4 jours ouvrés. International : 5 à 10 jours ouvrés. Pour une date précise (anniversaire, mariage), écrivez-nous avant de commander."]),
            ("Frais de livraison", ["Maroc : 35 MAD, offerts à partir de 500 MAD d’achat. International : calculés selon le poids et la destination, montant exact communiqué avant paiement."]),
            ("Retours", ["Les articles non personnalisés peuvent être retournés sous 7 jours après réception, non utilisés et dans leur emballage. Les frais de retour sont à la charge du client, sauf erreur de notre part."]),
            ("Pièces personnalisées", ["Les pièces personnalisées ne sont ni reprises ni échangées, sauf défaut de fabrication ou erreur de notre part. Nous vous demandons de vérifier le texte et l’orthographe avant validation : la gravure est définitive."]),
            ("Article endommagé", ["Envoyez une photo à " + EMAIL + " ou sur WhatsApp dans les 48 h suivant la réception. Nous remplaçons ou remboursons après vérification, sans frais de retour."]),
        ]),
        "en": ("Shipping & returns", "returns", [
            ("Lead times", ["Production: 2–5 working days. Morocco: 2–4 working days. International: 5–10 working days. For a specific date (birthday, wedding), message us before ordering."]),
            ("Shipping costs", ["Morocco: 35 MAD, free from 500 MAD. International: calculated by weight and destination, exact amount confirmed before payment."]),
            ("Returns", ["Non-personalised items can be returned within 7 days of receipt, unused and in their packaging. Return shipping is at the customer’s expense unless the error is ours."]),
            ("Personalised pieces", ["Personalised pieces are neither returned nor exchanged, unless faulty or due to our error. Please check the text and spelling before confirming: engraving is permanent."]),
            ("Damaged item", ["Send a photo to " + EMAIL + " or on WhatsApp within 48 hours of receipt. We replace or refund after verification, with no return shipping cost."]),
        ]),
    },
}

# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def L(lang, path):
    """Lien RELATIF localisé : fonctionne en racine de domaine comme dans un sous-dossier
    GitHub Pages (/wonderdiina-website/) et dans l'aperçu local."""
    path = path.lstrip("/")
    return ("../" + path) if lang == "en" else path


def A(path):
    """URL absolue (canonical, JSON-LD, sitemap)."""
    return SITE + "/" + path.lstrip("/")


def other_url(path, lang):
    """URL de la même page dans l'autre langue."""
    bare = path[3:] if path.startswith("/en") else path
    return ("/en" + bare) if lang == "fr" else bare


def money(v, lang):
    if lang == "en":
        return f"{v:.2f} MAD"
    return f"{v:.2f}".replace(".", ",") + " MAD"


def price_html(p, lang):
    t = TEXTS[lang]
    amount = money(p["price"], lang)
    if p.get("priceFrom"):
        return f'<span class="price">{t["from"]} {amount}</span>'
    return f'<span class="price">{amount}</span>'


def icon(name):
    paths = {
        "cart": '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4H6z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/>',
        "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
        "close": '<path d="M18 6 6 18M6 6l12 12"/>',
        "check": '<path d="M20 6 9 17l-5-5"/>',
        "truck": '<path d="M3 7h11v9H3z"/><path d="M14 10h4l3 3v3h-7z"/><circle cx="7" cy="18" r="1.6"/><circle cx="17" cy="18" r="1.6"/>',
        "sparkle": '<path d="M12 3v6M12 15v6M3 12h6M15 12h6"/><circle cx="12" cy="12" r="2.2"/>',
        "pin": '<path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/>',
        "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.6-7 9-4-1.4-7-4.5-7-9V6l7-3z"/><path d="M9 12l2 2 4-4"/>',
        "whatsapp": '<path d="M20.5 3.5A11 11 0 0 0 3.6 17.3L2 22l4.8-1.5A11 11 0 1 0 20.5 3.5z"/><path d="M8.5 8.2c.3-.6.6-.7 1-.7h.6c.2 0 .5 0 .7.5l.8 1.9c.1.3 0 .5-.1.7l-.5.6c-.2.2-.2.4-.1.6.4.8 1.4 1.8 2.2 2.2.2.1.5.1.6-.1l.6-.6c.2-.2.4-.2.7-.1l1.9.8c.4.2.5.4.5.7v.6c0 .4-.1.7-.7 1a3 3 0 0 1-1.7.5c-1.9 0-3.8-1-5.2-2.4-1.4-1.4-2.4-3.3-2.4-5.2 0-.6.2-1.2.5-1.7z"/>',
        "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1"/>',
        "facebook": '<path d="M15 3h-2.5A4.5 4.5 0 0 0 8 7.5V10H5v4h3v7h4v-7h3l1-4h-4V7.5c0-.6.4-1 1-1H15V3z"/>',
    }
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>')


LOGO_MARK = """<svg viewBox="0 0 48 48" role="img" aria-hidden="true" focusable="false">
  <circle cx="24" cy="24" r="23" fill="#f2d9c3"/>
  <path d="M13 38V23a11 11 0 0 1 22 0v15z" fill="#47543a"/>
  <path d="M18 38V23.5a6 6 0 0 1 12 0V38z" fill="#f2d9c3"/>
  <path d="M24 25c0-3 2-5 5-5-1 3-2.5 4.5-5 5zm0 0c0-3-2-5-5-5 1 3 2.5 4.5 5 5z" fill="#8a4d2b"/>
  <circle cx="24" cy="34" r="1.6" fill="#8a4d2b"/>
</svg>"""


def favicon_tags(lang):
    """Si la boutique a fourni un favicon.png, on l'utilise seul
    (plus le SVG provisoire, pour ne référencer aucun fichier absent)."""
    if os.path.exists(os.path.join(ROOT, "favicon.png")):
        tags = ['  <link rel="icon" href="' + L(lang, "/favicon.png") + '" sizes="any">']
        if os.path.exists(os.path.join(ROOT, "apple-touch-icon.png")):
            tags.append('  <link rel="apple-touch-icon" href="' + L(lang, "/apple-touch-icon.png") + '">')
        return "\n".join(tags)
    tags = ['  <link rel="icon" href="' + L(lang, "/favicon.svg") + '" type="image/svg+xml">',
            '  <link rel="apple-touch-icon" href="' + L(lang, "/favicon.svg") + '">']
    return "\n".join(tags)


def head(lang, page_key, title, desc, path, extra_ld=None):
    t = TEXTS[lang]
    # path est relatif (ex. mugs.html ou ../mugs.html), pas une URL absolue.
    filename = path.removeprefix("../").lstrip("/")
    url_fr = A(filename)
    url_en = A("en/" + filename)
    canonical = url_fr if lang == "fr" else url_en
    ld_product = ""
    if extra_ld:
        ld_product = f'\n  <script type="application/ld+json">{json.dumps(extra_ld, ensure_ascii=False)}</script>'

    org = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Wonderdiina",
        "url": SITE + "/",
        "logo": SITE + "/" + (LOGO_FILE.lstrip("/") if LOGO_FILE else "logo.svg"),
        "email": EMAIL,
        "description": "Créations bohèmes faites main à Agadir : agendas, mugs, coffrets et cadeaux personnalisés. Livraison Maroc et international.",
        "address": {"@type": "PostalAddress", "addressLocality": "Agadir", "addressCountry": "MA"},
        "sameAs": [INSTAGRAM, FACEBOOK],
    }
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="fr" href="{url_fr}">
  <link rel="alternate" hreflang="en" href="{url_en}">
  <link rel="alternate" hreflang="x-default" href="{url_fr}">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Wonderdiina">
  <meta property="og:locale" content="{'fr_MA' if lang == 'fr' else 'en_US'}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE}/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">

  <meta name="theme-color" content="#fbf7f1">
{favicon_tags(lang)}
  <link rel="preload" href="{L(lang, "/assets/fonts/cormorant-400-latin.woff2")}" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{L(lang, "/style.css")}">
  <script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>{ld_product}
</head>"""
    

def header(lang, active):
    t = TEXTS[lang]
    nav = t["nav"]
    def item(key, href):
        cur = ' aria-current="page"' if active == key else ""
        return f'<a href="{href}"{cur}>{nav[key]}</a>'
    return f"""<a class="skip-link" href="#main">{t['skip']}</a>
<div class="announce">{t['announce']}</div>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{L(lang, '/index.html')}" aria-label="Wonderdiina">
      {brand_mark(lang)}
      {('<span class="brand-name">Wonderdiina</span>' if SHOW_BRAND_NAME else '')}
    </a>
    <nav class="main-nav" aria-label="Navigation principale">
      {item('home', L(lang, '/index.html'))}
      {item('shop', L(lang, '/shop.html'))}
      {item('about', L(lang, '/about.html'))}
      {item('contact', L(lang, '/contact.html'))}
    </nav>
    <div class="header-actions">
      <a class="icon-btn" href="{L(lang, other_url(active_path(active), lang))}" aria-label="{t['other_label']}" style="width:auto;padding:0 12px;border-radius:99px;font-size:13px;font-weight:600;text-decoration:none">{t['other_label']}</a>
      <button class="icon-btn" id="open-cart" type="button" aria-label="{t['open_cart']}" style="position:relative">
        {icon('cart')}
        <span class="cart-count" hidden>0</span>
      </button>
      <button class="icon-btn menu-toggle" id="menu-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="mobile-nav">
        {icon('menu')}
      </button>
    </div>
  </div>
  <div class="mobile-nav wrap" id="mobile-nav" data-open="false">
    <ul>
      <li><a href="{L(lang, '/index.html')}">{nav['home']}</a></li>
      <li><a href="{L(lang, '/shop.html')}">{nav['shop']}</a></li>
      <li><a href="{L(lang, '/about.html')}">{nav['about']}</a></li>
      <li><a href="{L(lang, '/contact.html')}">{nav['contact']}</a></li>
    </ul>
  </div>
</header>"""


ACTIVE_PATHS = {
    "home": "/index.html", "shop": "/shop.html", "about": "/about.html",
    "contact": "/contact.html", "checkout": "/checkout.html",
}


def active_path(key):
    return ACTIVE_PATHS.get(key, "/index.html")


def overlays(lang):
    t = TEXTS[lang]
    return f"""
<div class="drawer-backdrop" id="cart-backdrop" data-open="false"></div>
<aside class="drawer" id="cart-drawer" data-open="false" role="dialog" aria-modal="true" aria-labelledby="cart-title">
  <div class="drawer-head">
    <h2 id="cart-title">{t['cart_title']}</h2>
    <button class="icon-btn" type="button" data-close-cart aria-label="{t['close']}">{icon('close')}</button>
  </div>
  <div class="drawer-body" id="cart-lines"></div>
  <div class="drawer-foot">
    <div class="row"><span>{t['cart_total']}</span><span id="cart-total">0,00 MAD</span></div>
    <div class="row"><span class="text-sm" id="cart-total-eur"></span></div>
    <p class="note" id="cart-shipping"></p>
    <a class="btn btn--primary btn--block" id="to-checkout" href="{L(lang, '/checkout.html')}" aria-disabled="true">{t['checkout']}</a>
  </div>
</aside>

<div class="modal-backdrop" id="perso-backdrop" data-open="false">
  <div class="modal" id="perso-modal" role="dialog" aria-modal="true" aria-labelledby="perso-name">
    <div class="modal-head">
      <img id="perso-img" src="" alt="" width="72" height="90">
      <div>
        <h2 id="perso-name"></h2>
        <p class="price" id="perso-price" style="margin:4px 0 0"></p>
      </div>
      <button class="icon-btn" type="button" data-close-perso aria-label="{t['close']}" style="margin-left:auto">{icon('close')}</button>
    </div>
    <form id="perso-form" novalidate>
      <div class="modal-body">
        <div class="field">
          <label for="perso-text" id="perso-label">{t['perso_text_label']}</label>
          <input type="text" id="perso-text" name="perso" maxlength="24" required aria-describedby="perso-hint perso-error">
          <p class="hint" id="perso-hint"></p>
          <p class="field-error" id="perso-error" role="alert"></p>
        </div>
        <div class="field">
          <label for="perso-note">{t['perso_note_label']}</label>
          <textarea id="perso-note" name="note" rows="2" placeholder="{t['perso_note_placeholder']}"></textarea>
        </div>
        <div class="field">
          <label for="perso-qty">{t['qty']}</label>
          <select id="perso-qty" name="qty"><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option></select>
        </div>
        <input type="hidden" id="perso-sku" name="sku">
      </div>
      <div class="modal-foot">
        <button class="btn btn--primary btn--block" type="submit">{t['confirm']}</button>
        <p class="hint" style="margin:0;text-align:center">Livraison calculée à l’étape suivante.</p>
      </div>
    </form>
  </div>
</div>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<a class="wa-float" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">
  {icon('whatsapp')}<span>WhatsApp</span>
</a>
<script src="{L(lang, "/app.js")}" defer></script>"""


def footer(lang):
    t = TEXTS[lang]
    cats = "".join(
        f'<li><a href="{L(lang, "/" + c["slug"] + ".html")}">{c[lang]["name"]}</a></li>'
        for c in CAT["categories"]
    )
    help_links = "".join(f'<li><a href="{L(lang, h)}">{label}</a></li>' for label, h in t["footer_links_help"])
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="{L(lang, '/index.html')}">{brand_mark(lang, footer=True)}{('<span class="brand-name">Wonderdiina</span>' if SHOW_BRAND_NAME else '')}</a>
        <p>{t['brand_tag']} — Agadir, Maroc. {t['footer_note']}</p>
        <div class="socials" style="margin-top:16px">
          <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{icon('instagram')}</a>
          <a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook">{icon('facebook')}</a>
          <a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="WhatsApp">{icon('whatsapp')}</a>
        </div>
      </div>
      <div class="footer-col"><h3>{t['footer_shop']}</h3><ul>{cats}</ul></div>
      <div class="footer-col"><h3>{t['footer_help']}</h3><ul>{help_links}</ul></div>
      <div class="footer-col"><h3>{t['footer_legal']}</h3><ul>
        <li><a href="{L(lang, '/terms.html')}">{'CGV' if lang == 'fr' else 'Terms'}</a></li>
        <li><a href="{L(lang, '/returns.html')}">{'Livraison & retours' if lang == 'fr' else 'Shipping & returns'}</a></li>
        <li><a href="{L(lang, '/privacy.html')}">{'Confidentialité' if lang == 'fr' else 'Privacy'}</a></li>
        <li><a href="{L(lang, '/contact.html')}">{t['nav']['contact']}</a></li>
      </ul></div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Wonderdiina. {t['footer_rights']}</span>
      <span>Agadir, Maroc · {EMAIL}</span>
    </div>
  </div>
</footer>"""


def page(lang, key, title, desc, path, body, extra_ld=None):
    return (head(lang, key, title, desc, path, extra_ld) + "\n<body>\n"
            + header(lang, key) + "\n<main id=\"main\">\n" + body + "\n</main>\n"
            + footer(lang) + overlays(lang) + "\n</body>\n</html>\n")


def product_card(p, lang, t):
    c = p[lang]
    badge = f'<span class="badge badge--perso">{t["badge_perso"]}</span>' if p.get("perso") else ""
    label = t["personalise"] if p.get("perso") else t["add_simple"]
    return f"""<article class="card">
  <div class="card-media">
    <img src="{L(lang, p['img'].replace('.webp', '-700.webp'))}" width="700" height="875" alt="{c['name']} — {c['desc'].split('.')[0]}" loading="lazy" decoding="async">
    {badge}
  </div>
  <div class="card-body">
    <h3>{c['name']}</h3>
    <p>{c['desc']}</p>
    <div class="card-foot">
      {price_html(p, lang)}
      <button class="btn btn--primary btn--sm" type="button"
        data-add data-sku="{p['sku']}" data-name="{c['name']}" data-price="{p['price']}"
        data-img="{L(lang, p['img'].replace('.webp', '-700.webp'))}" data-perso="{'1' if p.get('perso') else '0'}"
        data-perso-label="{t['perso_text_label']}" data-perso-max="{p.get('persoMax', 24)}">{label}</button>
    </div>
  </div>
</article>"""


def trust_band(lang):
    t = TEXTS[lang]
    icons = ["sparkle", "sparkle", "truck", "shield"]
    items = "".join(f"<li>{icon(icons[i])}<span>{label}</span></li>" for i, label in enumerate(t["trust"]))
    return f'<div class="trust"><div class="wrap"><ul>{items}</ul></div></div>'


def faq_block(lang):
    t = TEXTS[lang]
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    return f"""<section class="section section--sand" id="faq">
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">{t['faq_kicker']}</span><h2>{t['faq_title']}</h2></div>
    <div class="faq">{items}</div>
  </div>
</section>"""


# ----------------------------------------------------------------------------
# Pages
# ----------------------------------------------------------------------------
def build_home(lang):
    t = TEXTS[lang]
    featured = [PRODUCTS[s] for s in CAT["featured"]]
    cards = "".join(product_card(p, lang, t) for p in featured)
    cats = "".join(
        f"""<a class="cat-card" href="{L(lang, '/' + c['slug'] + '.html')}">
      <img src="{L(lang, c['img'].replace('.webp', '-700.webp'))}" width="700" height="481" alt="" loading="lazy" decoding="async">
      <div class="cat-card-body"><h3>{c[lang]['name']}</h3><p>{c[lang]['tagline']}</p></div>
    </a>""" for c in CAT["categories"]
    )
    how = "".join(
        f'<li><h3>{h[0]}</h3><p>{h[1]}</p></li>' for h in t["how"]
    )
    title = ("Wonderdiina — Cadeaux personnalisés faits main à Agadir, Maroc"
             if lang == "fr" else
             "Wonderdiina — Handmade personalised gifts from Agadir, Morocco")
    desc = ("Agendas, mugs, coffrets et cadeaux personnalisés faits main à Agadir. Livraison au Maroc en 2 à 4 jours et partout dans le monde. Personnalisation gratuite."
            if lang == "fr" else
            "Handmade planners, mugs, gift sets and personalised gifts from Agadir. Delivery in Morocco in 2–4 days and worldwide. Free personalisation.")
    path = L(lang, "/index.html")

    ld = {
        "@context": "https://schema.org", "@type": "WebSite", "name": "Wonderdiina",
        "url": SITE + "/", "inLanguage": ["fr", "en"],
        "potentialAction": {
            "@type": "SearchAction",
            "target": A("/shop.html") + "?q={search_term_string}",
            "query-input": "required name=search_term_string",
        },
    }

    body = f"""
<section class="hero">
  <div class="hero-media">
    <img src="{L(lang, "/assets/images/hero.webp")}" width="1024" height="1024" alt="" fetchpriority="high" decoding="async">
  </div>
  <div class="wrap hero-inner">
    <span class="eyebrow" style="color:#f2d9c3">{t['brand_tag']}</span>
    <h1>{t['hero_title']}</h1>
    <p class="hero-sub">{t['hero_text']}</p>
    <div class="hero-actions">
      <a class="btn btn--primary" href="{L(lang, '/shop.html')}">{t['hero_cta']}</a>
      <a class="btn btn--ghost" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{t['hero_cta2']}</a>
    </div>
  </div>
</section>

{trust_band(lang)}

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">{t['featured_kicker']}</span>
      <h2>{t['featured_title']}</h2>
      <p>{t['featured_text']}</p>
    </div>
    <div class="product-grid">{cards}</div>
    <p style="margin-top:32px"><a class="btn btn--ghost" href="{L(lang, '/shop.html')}">{t['featured_all']}</a></p>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">{t['cats_kicker']}</span><h2>{t['cats_title']}</h2><p>{t['cats_text']}</p></div>
    <div class="cat-grid">{cats}</div>
  </div>
</section>

<section class="section">
  <div class="wrap story">
    <div>
      <span class="eyebrow">{t['story_kicker']}</span>
      <h2>{t['story_title']}</h2>
      <blockquote>{t['story_quote']}</blockquote>
      <p>{t['story_body']}</p>
      <a class="btn btn--ghost" href="{L(lang, '/about.html')}">{t['story_cta']}</a>
    </div>
    <img src="{L(lang, "/assets/images/workspace.webp")}" width="1024" height="1024" alt="{'L’atelier de Dina à Agadir' if lang == 'fr' else 'Dina’s workshop in Agadir'}" loading="lazy" decoding="async">
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">{t['how_kicker']}</span><h2>{t['how_title']}</h2></div>
    <ol style="display:grid;gap:24px;padding:0;list-style:none;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{how}</ol>
  </div>
</section>

{faq_block(lang)}

<section class="section">
  <div class="wrap" style="max-width:620px;text-align:center">
    <h2>{t['newsletter_title']}</h2>
    <p>{t['newsletter_text']}</p>
    <form class="form" action="https://formspree.io/f/xaqllqll" method="POST" style="grid-template-columns:1fr auto;display:grid;gap:8px;max-width:460px;margin:24px auto 0">
      <input type="hidden" name="_subject" value="Newsletter Wonderdiina">
      <input type="text" name="_gotcha" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label class="visually-hidden" for="nl-email">E-mail</label>
      <input type="email" id="nl-email" name="email" required placeholder="{t['newsletter_placeholder']}">
      <button class="btn btn--primary" type="submit">{t['newsletter_btn']}</button>
    </form>
    <p class="text-sm" style="margin-top:12px">{t['form_privacy']} <a href="{L(lang, '/privacy.html')}">{'politique de confidentialité' if lang == 'fr' else 'privacy policy'}</a>.</p>
  </div>
</section>
"""
    return page(lang, "home", title, desc, path, body, ld)


def build_shop(lang):
    t = TEXTS[lang]
    cats = "".join(
        f"""<a class="cat-card" href="{L(lang, '/' + c['slug'] + '.html')}">
      <img src="{L(lang, c['img'].replace('.webp', '-700.webp'))}" width="700" height="481" alt="" loading="lazy" decoding="async">
      <div class="cat-card-body"><h3>{c[lang]['name']}</h3><p>{c[lang]['tagline']}</p></div>
    </a>""" for c in CAT["categories"]
    )
    title = ("Boutique — cadeaux personnalisés faits main | Wonderdiina" if lang == "fr"
             else "Shop — handmade personalised gifts | Wonderdiina")
    desc = ("Toutes les créations Wonderdiina : agendas, mugs, textile, porte-clés, cadeaux et coffrets. Personnalisation gratuite, livraison Maroc et international." if lang == "fr"
            else "All Wonderdiina creations: planners, mugs, apparel, keychains, gifts and sets. Free personalisation, Morocco and worldwide delivery.")
    body = f"""
<div class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Fil d’Ariane"><ol><li><a href="{L(lang, '/index.html')}">{t['nav']['home']}</a></li><li>{t['nav']['shop']}</li></ol></nav>
    <h1>{'La boutique' if lang == 'fr' else 'The shop'}</h1>
    <p>{t['cats_text']}</p>
  </div>
</div>
<section class="section">
  <div class="wrap">
    <div class="cat-grid">{cats}</div>
  </div>
</section>
{trust_band(lang)}
{faq_block(lang)}
"""
    return page(lang, "shop", title, desc, L(lang, "/shop.html"), body)


def build_category(lang, slug):
    t = TEXTS[lang]
    c = CATEGORIES[slug]
    items = [p for p in CAT["products"] if p["cat"] == slug]
    cards = "".join(product_card(p, lang, t) for p in items)
    title = f"{c[lang]['name']} — {c[lang]['tagline']} | Wonderdiina"
    desc = c[lang]["intro"][:158]
    ld = {
        "@context": "https://schema.org", "@type": "CollectionPage",
        "name": c[lang]["name"], "description": c[lang]["intro"],
        "url": A("/" + slug + ".html"),
        "mainEntity": {
            "@type": "ItemList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": p[lang]["name"],
                 "url": A("/" + slug + ".html") + "#" + p["sku"]}
                for i, p in enumerate(items)
            ],
        },
    }
    body = f"""
<div class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Fil d’Ariane"><ol>
      <li><a href="{L(lang, '/index.html')}">{t['nav']['home']}</a></li>
      <li><a href="{L(lang, '/shop.html')}">{t['nav']['shop']}</a></li>
      <li>{c[lang]['name']}</li>
    </ol></nav>
    <h1>{c[lang]['name']}</h1>
    <p>{c[lang]['intro']}</p>
  </div>
</div>
<section class="section">
  <div class="wrap">
    <div class="product-grid">{cards}</div>
    <p style="margin-top:32px"><a class="btn btn--ghost" href="{L(lang, '/shop.html')}">← {t['all_cats']}</a></p>
  </div>
</section>
{trust_band(lang)}
"""
    return page(lang, "shop", title, desc, L(lang, "/" + slug + ".html"), body, ld)


def build_about(lang):
    t = TEXTS[lang]
    title = ("À propos — l’histoire de Wonderdiina, atelier à Agadir" if lang == "fr"
             else "About — the Wonderdiina story, a workshop in Agadir")
    desc = ("L’histoire de Wonderdiina : des créations bohèmes faites main à Agadir, dans la continuité du geste d’une grand-mère." if lang == "fr"
            else "The Wonderdiina story: boho creations handmade in Agadir, carrying on a grandmother’s craft.")
    if lang == "fr":
        story = """
      <p>J’ai grandi en regardant ma grand-mère créer de la beauté avec ses mains. Ce n’était pas seulement une femme qui fabriquait des objets — c’était une âme douce qui croyait que chaque création porte l’énergie de celle qui la réalise.</p>
      <p>Elle m’a appris que l’artisanat est spirituel : l’intention, la patience, l’amour, et une petite prière dans chaque pièce. Elle me disait :</p>
      <blockquote>« Quand tu crées avec paix, tu offres la paix. Quand tu crées avec joie, tu répands la joie. »</blockquote>
      <p>Aujourd’hui, tout ce que je crée porte son esprit. Wonderdiina est la continuité de ses mains, de son calme, de sa gentillesse, et de la lumière qu’elle croyait que les petites choses peuvent apporter dans la vie des gens.</p>
      <p>Chaque commande est fabriquée à la main dans mon atelier à Agadir, une pièce à la fois. C’est plus lent qu’une usine, et c’est exactement le but.</p>"""
        values = [
            ("Fait main, vraiment", "Chaque pièce est fabriquée ou imprimée à la main. Les petites différences de teinte ou de motif ne sont pas des défauts : c’est la signature du fait main."),
            ("Personnalisation incluse", "Un prénom, une date, un mot : c’est inclus dans le prix, jamais en supplément caché."),
            ("Des matières choisies", "Papier ivoire, céramique émaillée, coton épais. On préfère des objets qui durent à des objets qui se jettent."),
            ("Une personne au bout du fil", "Vous écrivez, c’est moi qui réponds. Pas de formulaire sans suite, pas de robot."),
        ]
        close = "Une question avant de commander ? Le plus simple reste WhatsApp — je réponds du lundi au samedi, sous 24 h."
    else:
        story = """
      <p>I grew up watching my grandmother create beauty with her hands. She was not just a woman who made things — she was a gentle soul who believed every creation carries the energy of the person making it.</p>
      <p>She taught me that craft is spiritual: intention, patience, love, and a little prayer inside every piece. She used to say:</p>
      <blockquote>“When you create with peace, you offer peace. When you create with joy, you spread joy.”</blockquote>
      <p>Everything I make today carries her spirit. Wonderdiina is the continuation of her hands, her calm, her kindness, and the light she believed small things can bring into people’s lives.</p>
      <p>Every order is handmade in my workshop in Agadir, one piece at a time. It is slower than a factory — that is exactly the point.</p>"""
        values = [
            ("Genuinely handmade", "Every piece is made or printed by hand. Small differences in shade or pattern are not defects: they are the signature of handmade work."),
            ("Personalisation included", "A name, a date, a short message: included in the price, never a hidden extra."),
            ("Materials we choose", "Ivory paper, glazed ceramic, heavy cotton. We prefer objects that last over objects that get thrown away."),
            ("A person at the other end", "You write, I answer. No unanswered forms, no bots."),
        ]
        close = "A question before ordering? WhatsApp is simplest — I answer Monday to Saturday, within 24 hours."
    vals = "".join(f"<div><h3>{v[0]}</h3><p>{v[1]}</p></div>" for v in values)
    body = f"""
<div class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Fil d’Ariane"><ol>
      <li><a href="{L(lang, '/index.html')}">{t['nav']['home']}</a></li><li>{t['nav']['about']}</li>
    </ol></nav>
    <h1>{'L’histoire de Wonderdiina' if lang == 'fr' else 'The Wonderdiina story'}</h1>
    <p>{'Un atelier à Agadir, une grand-mère, et beaucoup de patience.' if lang == 'fr' else 'A workshop in Agadir, a grandmother, and a lot of patience.'}</p>
  </div>
</div>
<section class="section">
  <div class="wrap story">
    <div class="prose">{story}</div>
    <img src="{L(lang, "/assets/images/about-photo.webp")}" width="1200" height="1400" alt="{'Dina dans son atelier' if lang == 'fr' else 'Dina in her workshop'}" loading="lazy" decoding="async">
  </div>
</section>
<section class="section section--sand">
  <div class="wrap">
    <div class="section-head"><h2>{'Ce qui ne change pas' if lang == 'fr' else 'What never changes'}</h2></div>
    <div style="display:grid;gap:32px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))">{vals}</div>
  </div>
</section>
<section class="section">
  <div class="wrap" style="max-width:620px;text-align:center">
    <p>{close}</p>
    <a class="btn btn--primary" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{t['wa_cta']}</a>
  </div>
</section>
"""
    return page(lang, "about", title, desc, L(lang, "/about.html"), body)


def build_contact(lang):
    t = TEXTS[lang]
    title = ("Contact — Wonderdiina, atelier à Agadir" if lang == "fr"
             else "Contact — Wonderdiina workshop in Agadir")
    desc = ("Une question sur une commande, une date de livraison ou un cadeau personnalisé ? Écrivez-nous : réponse sous 24 h, WhatsApp ou e-mail." if lang == "fr"
            else "A question about an order, a delivery date or a personalised gift? Write to us: reply within 24 hours, WhatsApp or email.")
    body = f"""
<div class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Fil d’Ariane"><ol>
      <li><a href="{L(lang, '/index.html')}">{t['nav']['home']}</a></li><li>{t['nav']['contact']}</li>
    </ol></nav>
    <h1>{t['contact_title']}</h1>
    <p>{t['contact_text']}</p>
  </div>
</div>
<section class="section">
  <div class="wrap" style="display:grid;gap:40px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
    <form class="form" id="contact-form" action="https://formspree.io/f/xaqllqll" method="POST">
      <input type="hidden" name="_subject" value="Nouveau message — wonderdiina.com">
      <input type="hidden" name="_next" value="{SITE}{L(lang, '/thank-you.html')}">
      <div class="hp"><label for="gotcha">Ne pas remplir</label><input type="text" id="gotcha" name="_gotcha" tabindex="-1" autocomplete="off"></div>
      <div class="field">
        <label for="c-name">{t['form_name']} <span class="text-sm">({t['field_required']})</span></label>
        <input type="text" id="c-name" name="name" required autocomplete="name">
      </div>
      <div class="field">
        <label for="c-email">{t['form_email']} <span class="text-sm">({t['field_required']})</span></label>
        <input type="email" id="c-email" name="email" required autocomplete="email">
      </div>
      <div class="field">
        <label for="c-phone">{t['form_phone']}</label>
        <input type="tel" id="c-phone" name="phone" autocomplete="tel" placeholder="+212 …">
      </div>
      <div class="field">
        <label for="c-message">{t['form_message']} <span class="text-sm">({t['field_required']})</span></label>
        <textarea id="c-message" name="message" required></textarea>
      </div>
      <button class="btn btn--primary" type="submit">{t['form_send']}</button>
      <p class="text-sm">{t['form_privacy']} <a href="{L(lang, '/privacy.html')}">{'politique de confidentialité' if lang == 'fr' else 'privacy policy'}</a>.</p>
    </form>
    <aside style="display:grid;gap:16px;align-content:start">
      <div class="card" style="padding:24px">
        <h2 style="font-size:1.2rem;font-family:var(--font-body);font-weight:600">WhatsApp</h2>
        <p class="text-sm">{'Le plus rapide, avec photos à l’appui.' if lang == 'fr' else 'The fastest way, photos welcome.'}</p>
        <a class="btn btn--primary btn--block" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{t['wa_cta']}</a>
      </div>
      <div class="card" style="padding:24px">
        <h2 style="font-size:1.2rem;font-family:var(--font-body);font-weight:600">E-mail</h2>
        <p class="text-sm"><a href="mailto:{EMAIL}">{EMAIL}</a><br>{'Réponse sous 24 h, du lundi au samedi.' if lang == 'fr' else 'Reply within 24 hours, Monday to Saturday.'}</p>
        <h2 style="font-size:1.2rem;font-family:var(--font-body);font-weight:600;margin-top:20px">Atelier</h2>
        <p class="text-sm">Agadir, Souss-Massa, Maroc<br>{'Visite sur rendez-vous uniquement.' if lang == 'fr' else 'Visits by appointment only.'}</p>
        <h2 style="font-size:1.2rem;font-family:var(--font-body);font-weight:600;margin-top:20px">Instagram</h2>
        <p class="text-sm"><a href="{INSTAGRAM}" target="_blank" rel="noopener">@wonderdiina4</a></p>
      </div>
    </aside>
  </div>
</section>
"""
    return page(lang, "contact", title, desc, L(lang, "/contact.html"), body)


def build_checkout(lang):
    t = TEXTS[lang]
    title = ("Votre commande — Wonderdiina" if lang == "fr" else "Your order — Wonderdiina")
    desc = ("Récapitulatif, coordonnées et mode de paiement — confirmation par WhatsApp avant expédition." if lang == "fr"
            else "Summary, details and payment method — confirmed on WhatsApp before dispatch.")
    sl = t["shipping_lines"]
    pl = t["payment_lines"]
    body = f"""
<div class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Fil d’Ariane"><ol>
      <li><a href="{L(lang, '/index.html')}">{t['nav']['home']}</a></li>
      <li><a href="{L(lang, '/shop.html')}">{t['nav']['shop']}</a></li>
      <li>{t['order_title']}</li>
    </ol></nav>
    <h1>{t['order_title']}</h1>
    <p>{t['order_disclaimer']}</p>
  </div>
</div>
<section class="section">
  <div class="wrap" style="display:grid;gap:40px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));align-items:start">

    <form class="form" id="order-form">
      <fieldset>
        <legend>{t['order_contact_legend']}</legend>
        <div class="form-grid">
          <div class="field"><label for="o-name">{t['form_name']}</label><input type="text" id="o-name" name="name" required autocomplete="name"></div>
          <div class="field"><label for="o-phone">{t['form_phone']}</label><input type="tel" id="o-phone" name="phone" required autocomplete="tel" placeholder="+212 …"></div>
          <div class="field field--full"><label for="o-email">{t['form_email']}</label><input type="email" id="o-email" name="email" autocomplete="email"></div>
          <div class="field"><label for="o-city">{'Ville' if lang == 'fr' else 'City'}</label><input type="text" id="o-city" name="city" required autocomplete="address-level2"></div>
          <div class="field"><label for="o-address">{'Adresse' if lang == 'fr' else 'Address'}</label><input type="text" id="o-address" name="address" required autocomplete="street-address"></div>
        </div>
      </fieldset>

      <fieldset>
        <legend>{t['order_delivery_legend']}</legend>
        <div class="radio-list">
          <label class="radio"><input type="radio" name="delivery" value="ma_std" checked>
            <span><strong>{sl['ma_std'][0]} — 35 MAD</strong><span>{sl['ma_std'][1]}</span></span></label>
          <label class="radio"><input type="radio" name="delivery" value="cod">
            <span><strong>{sl['cod'][0]}</strong><span>{sl['cod'][1]}</span></span></label>
          <label class="radio"><input type="radio" name="delivery" value="intl">
            <span><strong>{sl['intl'][0]}</strong><span>{sl['intl'][1]}</span></span></label>
        </div>
      </fieldset>

      <fieldset>
        <legend>{t['order_payment_legend']}</legend>
        <div class="radio-list">
          <label class="radio"><input type="radio" name="payment" value="wa" checked>
            <span><strong>{pl['wa'][0]}</strong><span>{pl['wa'][1]}</span></span></label>
          <label class="radio"><input type="radio" name="payment" value="transfer">
            <span><strong>{pl['transfer'][0]}</strong><span>{pl['transfer'][1]}</span></span></label>
          <label class="radio"><input type="radio" name="payment" value="paypal">
            <span><strong>{pl['paypal'][0]}</strong><span>{pl['paypal'][1]}</span></span></label>
          <label class="radio"><input type="radio" name="payment" value="cod">
            <span><strong>{pl['cod'][0]}</strong><span>{pl['cod'][1]}</span></span></label>
        </div>
      </fieldset>

      <div class="field">
        <label for="o-notes">{t['order_notes']}</label>
        <textarea id="o-notes" name="notes" rows="3"></textarea>
      </div>

      <button class="btn btn--primary btn--block" id="order-submit" type="submit">{t['order_submit']}</button>
    </form>

    <aside style="display:grid;gap:16px">
      <div class="card" style="padding:20px">
        <h2 style="font-size:1.15rem;font-family:var(--font-body);font-weight:600;margin-bottom:12px">{'Récapitulatif' if lang == 'fr' else 'Summary'}</h2>
        <table class="table">
          <thead><tr><th>{'Article' if lang == 'fr' else 'Item'}</th><th class="num">{t['qty']}</th><th class="num">{'Total' if lang == 'fr' else 'Total'}</th></tr></thead>
          <tbody id="order-lines"></tbody>
          <tfoot>
            <tr><td colspan="2">{'Sous-total' if lang == 'fr' else 'Subtotal'}</td><td class="num" id="order-subtotal">0,00 MAD</td></tr>
            <tr><td colspan="2">{'Livraison' if lang == 'fr' else 'Shipping'}</td><td class="num" id="order-shipping">35,00 MAD</td></tr>
            <tr><td colspan="2"><strong>{t['cart_total']}</strong></td><td class="num"><strong id="order-total">0,00 MAD</strong></td></tr>
          </tfoot>
        </table>
        <p class="text-sm" style="margin-top:12px">{'Livraison offerte au Maroc dès 500 MAD.' if lang == 'fr' else 'Free delivery in Morocco from 500 MAD.'}</p>
      </div>
      <p class="text-sm"><a href="{L(lang, '/returns.html')}">{'Livraison & retours' if lang == 'fr' else 'Shipping & returns'}</a> · <a href="{L(lang, '/terms.html')}">{'CGV' if lang == 'fr' else 'Terms'}</a></p>
    </aside>
  </div>

  <div class="wrap" style="margin-top:32px">
    <div class="card" id="order-recap" hidden style="padding:28px;max-width:640px">
      <h2 style="font-size:1.3rem">{'Commande prête à être envoyée' if lang == 'fr' else 'Order ready to send'}</h2>
      <p>{t['order_ref_label']} : <strong id="recap-ref" tabindex="-1"></strong></p>
      <p>{t['order_recap_text']}</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:16px">
        <a class="btn btn--primary" id="recap-wa" href="#" target="_blank" rel="noopener">{t['order_send_wa']}</a>
        <a class="btn btn--ghost" id="recap-mail" href="#">{t['order_send_mail']}</a>
        <button class="btn btn--ghost" id="recap-print" type="button">{t['order_print']}</button>
      </div>
    </div>
  </div>
</section>
"""
    return page(lang, "checkout", title, desc, L(lang, "/checkout.html"), body)


def build_thankyou(lang):
    t = TEXTS[lang]
    title = ("Merci — Wonderdiina" if lang == "fr" else "Thank you — Wonderdiina")
    body = f"""
<section class="section">
  <div class="wrap center" style="max-width:620px">
    <span class="eyebrow">{'Message envoyé' if lang == 'fr' else 'Message sent'}</span>
    <h1>{'Merci, nous avons bien reçu votre message' if lang == 'fr' else 'Thank you, we received your message'}</h1>
    <p>{'Réponse sous 24 h du lundi au samedi. Pour une urgence, WhatsApp reste le plus rapide.' if lang == 'fr' else 'We reply within 24 hours, Monday to Saturday. For anything urgent, WhatsApp is fastest.'}</p>
    <a class="btn btn--primary" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{t['wa_cta']}</a>
    <a class="btn btn--ghost" href="{L(lang, '/index.html')}">{t['back_home']}</a>
  </div>
</section>
"""
    return page(lang, "home", title, title, L(lang, "/thank-you.html"), body)


def build_404(lang):
    t = TEXTS[lang]
    body = f"""
<section class="section">
  <div class="wrap center" style="max-width:560px">
    <span class="eyebrow">404</span>
    <h1>{t['404_title']}</h1>
    <p>{t['404_text']}</p>
    <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:20px">
      <a class="btn btn--primary" href="{L(lang, '/index.html')}">{t['back_home']}</a>
      <a class="btn btn--ghost" href="{L(lang, '/shop.html')}">{t['nav']['shop']}</a>
    </div>
  </div>
</section>
"""
    return page(lang, "home", t["404_title"], t["404_text"], L(lang, "/404.html"), body)


def build_legal(lang, key):
    title_txt, _, sections = LEGAL[key][lang]
    blurb = {
        "fr": {"terms": "Prix, commande, personnalisation, livraison et propriété intellectuelle.",
               "privacy": "Quelles données nous collectons, pourquoi, combien de temps, et vos droits.",
               "returns": "Délais, frais de port, conditions de retour et pièces personnalisées."},
        "en": {"terms": "Prices, orders, personalisation, delivery and intellectual property.",
               "privacy": "What data we collect, why, for how long, and your rights.",
               "returns": "Lead times, shipping costs, return conditions and personalised pieces."},
    }[lang][key]
    content = "".join(f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in sections)
    body = f"""
<div class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Fil d’Ariane"><ol>
      <li><a href="{L(lang, '/index.html')}">{t_nav(lang, 'home')}</a></li><li>{title_txt}</li>
    </ol></nav>
    <h1>{title_txt}</h1>
    <p>{blurb}</p>
  </div>
</div>
<section class="section">
  <div class="wrap">
    <div class="prose">
      <p class="updated">{'Dernière mise à jour' if lang == 'fr' else 'Last updated'} : {TODAY}</p>
      {content}
      <hr>
      <p>{'Une question ?' if lang == 'fr' else 'A question?'} <a href="{L(lang, '/contact.html')}">{t_nav(lang, 'contact')}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
  </div>
</section>
"""
    return page(lang, "home", f"{title_txt} | Wonderdiina", blurb, L(lang, f"/{key}.html"), body)


def t_nav(lang, key):
    return TEXTS[lang]["nav"][key]


# ----------------------------------------------------------------------------
# Fichiers annexes
# ----------------------------------------------------------------------------
def write_logo_svg():
    """Écrit le signet provisoire. Si la boutique a fourni son logo (settings.json)
    ou son favicon.png, on n'écrase rien."""
    if LOGO_FILE and os.path.exists(os.path.join(ROOT, LOGO_FILE.lstrip("/"))):
        return
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="Wonderdiina">
  <circle cx="60" cy="60" r="58" fill="#f2d9c3"/>
  <path d="M33 96V58a27 27 0 0 1 54 0v38z" fill="#47543a"/>
  <path d="M45 96V59a15 15 0 0 1 30 0v37z" fill="#f2d9c3"/>
  <path d="M60 62c0-7.5 5-12.5 12.5-12.5C70 57 66.5 60.7 60 62z" fill="#8a4d2b"/>
  <path d="M60 62c0-7.5-5-12.5-12.5-12.5C50 57 53.5 60.7 60 62z" fill="#8a4d2b"/>
  <circle cx="60" cy="84" r="4" fill="#8a4d2b"/>
</svg>
"""
    open(os.path.join(ROOT, "logo.svg"), "w", encoding="utf-8").write(svg)
    if not os.path.exists(os.path.join(ROOT, "favicon.png")):
        open(os.path.join(ROOT, "favicon.svg"), "w", encoding="utf-8").write(svg)


def write_og_image():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), "#fbf7f1")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill="#47543a")
    d.ellipse([W - 330, -110, W + 130, 350], fill="#f2d9c3")
    d.ellipse([120, 150, 240, 270], fill="#f2d9c3")
    d.arc([130, 165, 230, 265], 180, 360, fill="#47543a", width=16)
    fonts = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]
    def font(path, size):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            return ImageFont.load_default()
    d.text((120, 230), "Wonderdiina", font=font(fonts[1], 96), fill="#2a2521")
    d.text((122, 350), "Créations bohèmes faites main — Agadir, Maroc",
           font=font(fonts[0], 36), fill="#58504a")
    d.text((122, 410), "Cadeaux personnalisés · Livraison Maroc & international",
           font=font(fonts[0], 32), fill="#8a4d2b")
    d.line([122, 480, 520, 480], fill="#e6dbcd", width=3)
    d.text((122, 505), "wonderdiina.com", font=font(fonts[1], 34), fill="#47543a")
    img.save(os.path.join(ROOT, "og-image.jpg"), quality=86, optimize=True)


HEADERS = """# En-têtes HTTP — à utiliser sur Netlify / Cloudflare Pages (fichier "_headers").
# Sur GitHub Pages ces en-têtes ne peuvent pas être définis :
# passer par Cloudflare > Rules > Transform Rules > Modify Response Header.

/*
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=()
  Content-Security-Policy: default-src 'self'; img-src 'self' data:; style-src 'self'; font-src 'self'; script-src 'self'; frame-ancestors 'self'; base-uri 'self'; form-action 'self' https://formspree.io
"""


CNAME_DOMAIN = "wonderdiina.com"


def write_cname():
    """Fichier CNAME : indispensable pour que GitHub Pages serve le domaine
    personnalisé. Sans lui, wonderdiina.com renvoie une erreur 404."""
    open(os.path.join(ROOT, "CNAME"), "w", encoding="utf-8").write(CNAME_DOMAIN + "\n")


def write_robots():
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\nDisallow: /checkout.html\nDisallow: /en/checkout.html\n"
        "Disallow: /thank-you.html\nDisallow: /en/thank-you.html\n\n"
        f"Sitemap: {SITE}/sitemap.xml\n"
    )


def write_sitemap(pages):
    items = []
    for path_fr, priority in pages:
        en = "/en" + path_fr.replace("/index.html", "/index.html")
        items.append(f"""  <url>
    <loc>{SITE}{path_fr}</loc>
    <lastmod>{TODAY}</lastmod>
    <xhtml:link rel="alternate" hreflang="fr" href="{SITE}{path_fr}"/>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>
    <priority>{priority}</priority>
  </url>
  <url>
    <loc>{SITE}{en}</loc>
    <lastmod>{TODAY}</lastmod>
    <xhtml:link rel="alternate" hreflang="fr" href="{SITE}{path_fr}"/>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>
    <priority>{priority}</priority>
  </url>""")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
           '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(items) + "\n</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(xml)


# ----------------------------------------------------------------------------
# Assemblage
# ----------------------------------------------------------------------------
def write(lang, filename, html):
    folder = ROOT if lang == "fr" else os.path.join(ROOT, "en")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, filename), "w", encoding="utf-8") as f:
        f.write(html)


def main():
    CAT_SLUGS = [c["slug"] for c in CAT["categories"]]
    for lang in ("fr", "en"):
        write(lang, "index.html", build_home(lang))
        write(lang, "shop.html", build_shop(lang))
        for slug in CAT_SLUGS:
            write(lang, f"{slug}.html", build_category(lang, slug))
        write(lang, "about.html", build_about(lang))
        write(lang, "contact.html", build_contact(lang))
        write(lang, "checkout.html", build_checkout(lang))
        write(lang, "thank-you.html", build_thankyou(lang))
        write(lang, "404.html", build_404(lang))
        for key in ("terms", "privacy", "returns"):
            write(lang, f"{key}.html", build_legal(lang, key))

    # assets statiques : CSS + JS (les @font-face sont inlinés pour éviter une requête)
    css = open(os.path.join(ROOT, "src", "style.css"), encoding="utf-8").read()
    fonts = open(os.path.join(ROOT, "assets", "fonts", "fonts.css"), encoding="utf-8").read()
    fonts = fonts.replace("url(fonts/", "url(assets/fonts/")
    css = css.replace('@import url("fonts/fonts.css");', fonts)
    open(os.path.join(ROOT, "style.css"), "w", encoding="utf-8").write(css)
    shutil.copyfile(os.path.join(ROOT, "src", "app.js"), os.path.join(ROOT, "app.js"))

    write_logo_svg()
    write_og_image()
    write_cname()
    write_robots()
    open(os.path.join(ROOT, "_headers"), "w", encoding="utf-8").write(HEADERS)

    pages = [("/index.html", "1.0"), ("/shop.html", "0.9")]
    pages += [(f"/{s}.html", "0.8") for s in CAT_SLUGS]
    pages += [("/about.html", "0.6"), ("/contact.html", "0.7"),
              ("/returns.html", "0.4"), ("/terms.html", "0.3"), ("/privacy.html", "0.3")]
    write_sitemap(pages)

    print("✓ Site généré :", len(os.listdir(ROOT)), "entrées à la racine")
    total = 0
    for base, _, files in os.walk(ROOT):
        for f in files:
            total += os.path.getsize(os.path.join(base, f))
    print(f"✓ Poids total du dossier : {total/1048576:.2f} Mo")


if __name__ == "__main__":
    main()
