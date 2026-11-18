/* Test de fumée du tunnel d'achat — node test/smoke.js (depuis wonderdiina-v2/)
   Vérifie : ajout direct, personnalisation, quantités, totaux, récapitulatif de commande. */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('/home/user/node_modules/jsdom');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const js = fs.readFileSync(path.join(root, 'app.js'), 'utf8');

const store = {};
const dom = new JSDOM(html, {
  url: 'https://wonderdiina.com/index.html',
  runScripts: 'outside-only',
  pretendToBeVisual: true,
  beforeParse(window) {
    window.localStorage.__proto__.getItem = (k) => (k in store ? store[k] : null);
    window.localStorage.__proto__.setItem = (k, v) => { store[k] = String(v); };
    window.localStorage.__proto__.removeItem = (k) => { delete store[k]; };
    window.scrollTo = () => {};
    window.HTMLElement.prototype.scrollIntoView = () => {};
    window.open = () => ({});
  },
});

const { window } = dom;
const doc = window.document;

// --- init de l'app ---
window.eval(js);
// les libellés d'erreur sont gérés par l'app ; on déclenche DOMContentLoaded
doc.dispatchEvent(new window.Event('DOMContentLoaded'));

function report(label, actual, expected) {
  const ok = JSON.stringify(actual) === JSON.stringify(expected);
  console.log(`${ok ? '✓' : '✗'} ${label}` + (ok ? '' : `\n    attendu ${JSON.stringify(expected)}\n    obtenu  ${JSON.stringify(actual)}`));
  if (!ok) process.exitCode = 1;
}

const countEl = () => doc.querySelector('.cart-count').textContent;
const totalEl = () => doc.querySelector('#cart-total').textContent;

// 1. Panier vide au départ
report('panier vide : compteur = 0', countEl(), '0');
report('petit panier : bouton désactivé', doc.querySelector('#to-checkout').getAttribute('aria-disabled'), 'true');

// 2. Ajout direct (produit non personnalisable), choisi explicitement
const directBtn = doc.querySelector('[data-add][data-sku="keychain-boho"]');
report('le bouton du produit simple existe', !!directBtn, true);
directBtn.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
report('après ajout direct : compteur = 1', countEl(), '1');
report('total mis à jour', totalEl(), '35,00 MAD');
report('une ligne dans le panier', JSON.parse(store['wd_cart_v1']).length, 1);

// 3. Ajout via la modale de personnalisation
const persoBtn = doc.querySelector('[data-add][data-perso="1"]');
persoBtn.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
report('la modale s’ouvre', doc.querySelector('#perso-backdrop').getAttribute('data-open'), 'true');
report('la modale reprend le produit', doc.querySelector('#perso-name').textContent, persoBtn.dataset.name);

// 3a. Validation : texte vide → message d'erreur, aucun ajout
doc.querySelector('#perso-form').dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
report('texte vide refusé', doc.querySelector('#perso-error').textContent.length > 0, true);
report('panier inchangé après refus', countEl(), '1');

// 3b. Texte valide → ajout
doc.querySelector('#perso-text').value = 'Salma';
doc.querySelector('#perso-note').value = 'mug blanc';
doc.querySelector('#perso-qty').value = '2';
doc.querySelector('#perso-form').dispatchEvent(new window.Event('submit', { bubbles: true, cancelable: true }));
report('modale refermée après ajout', doc.querySelector('#perso-backdrop').getAttribute('data-open'), 'false');
report('compteur = 3 (1 + 2)', countEl(), '3');
report('personnalisation enregistrée', (store['wd_cart_v1'] || '').includes('Salma'), true);
report('total = 35 + 2 × 90 = 215', totalEl(), '215,00 MAD');

// 4. Augmentation de quantité du mug (ligne personnalisée) depuis le tiroir
function clickQtyOf(sku, delta) {
  const lines = JSON.parse(store['wd_cart_v1']);
  const idx = lines.findIndex((l) => l.sku === sku);
  const btn = doc.querySelector(`#cart-drawer [data-qty="${delta}"][data-idx="${idx}"]`);
  btn.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
}
clickQtyOf('mug-custom', 1);
report('compteur après +1 sur le mug', countEl(), '4');
report('le mug passe à 3 exemplaires', JSON.parse(store['wd_cart_v1']).find((l) => l.sku === 'mug-custom').qty, 3);

// 5. Suppression du porte-clés (ligne 0)
const keychainIdx = JSON.parse(store['wd_cart_v1']).findIndex((l) => l.sku === 'keychain-boho');
doc.querySelector(`#cart-drawer [data-remove="${keychainIdx}"]`).dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
report('compteur après suppression du porte-clés', countEl(), '3');
report('total après suppression = 3 × 90', totalEl(), '270,00 MAD');

// 6. Le panier survit à un rechargement (localStorage)
const dom2 = new JSDOM(html, {
  url: 'https://wonderdiina.com/index.html', runScripts: 'outside-only', pretendToBeVisual: true,
  beforeParse(w) {
    w.localStorage.__proto__.getItem = (k) => (k in store ? store[k] : null);
    w.localStorage.__proto__.setItem = (k, v) => { store[k] = String(v); };
    w.HTMLElement.prototype.scrollIntoView = () => {};
    w.open = () => ({});
  },
});
dom2.window.eval(js);
dom2.window.document.dispatchEvent(new dom2.window.Event('DOMContentLoaded'));
report('panier persistant après rechargement', dom2.window.document.querySelector('.cart-count').textContent, '3');
report('personnalisation toujours là', dom2.window.document.querySelector('#cart-lines').textContent.includes('Salma'), true);

// 7. Page de commande : le récapitulatif et le total suivent le panier
const checkoutHtml = fs.readFileSync(path.join(root, 'checkout.html'), 'utf8');
const dom3 = new JSDOM(checkoutHtml, {
  url: 'https://wonderdiina.com/checkout.html', runScripts: 'outside-only', pretendToBeVisual: true,
  beforeParse(w) {
    w.localStorage.__proto__.getItem = (k) => (k in store ? store[k] : null);
    w.localStorage.__proto__.setItem = (k, v) => { store[k] = String(v); };
    w.HTMLElement.prototype.scrollIntoView = () => {};
    w.open = () => ({});
  },
});
dom3.window.eval(js);
dom3.window.document.dispatchEvent(new dom3.window.Event('DOMContentLoaded'));
const d3 = dom3.window.document;
report('récapitulatif alimenté', d3.querySelector('#order-lines').textContent.includes('Salma'), true);
report('sous-total = 3 × 90', d3.querySelector('#order-subtotal').textContent, '270,00 MAD');
report('livraison 35 MAD', d3.querySelector('#order-shipping').textContent, '35,00 MAD');
report('total avec port', d3.querySelector('#order-total').textContent, '305,00 MAD');

// 7b. Changement de mode de livraison → remise en main propre = port offert
const codRadio = d3.querySelector('input[name="delivery"][value="cod"]');
codRadio.checked = true;
codRadio.dispatchEvent(new dom3.window.Event('change', { bubbles: true }));
report('port offert en main propre', d3.querySelector('#order-shipping').textContent, '0,00 MAD');

// 8. Envoi de la commande → message WhatsApp complet + référence
const form = d3.querySelector('#order-form');
form.elements.name.value = 'Salma B.';
form.elements.phone.value = '0612345678';
form.elements.email.value = 'salma@example.com';
form.elements.city.value = 'Agadir';
form.elements.address.value = 'Rue de la Plage 12';
form.dispatchEvent(new dom3.window.Event('submit', { bubbles: true, cancelable: true }));
report('récapitulatif affiché', d3.querySelector('#order-recap').hidden, false);
report('référence générée', /^WD-\d{6}-[A-Z0-9]{4}$/.test(d3.querySelector('#recap-ref').textContent), true);
const msg = decodeURIComponent(d3.querySelector('#recap-wa').href.split('text=')[1] || '');
report('message contient la personnalisation', msg.includes('Salma'), true);
report('message contient l’adresse', msg.includes('Rue de la Plage 12'), true);
report('message contient le sous-total', msg.includes('270,00 MAD'), true);
report('message contient le mode de livraison', msg.includes('main propre'), true);
report('panier vidé après commande', store['wd_cart_v1'], '[]');
report('dernière commande sauvegardée', (store['wd_last_order'] || '').includes('WD-'), true);

console.log('\n' + (process.exitCode ? 'ÉCHECS DÉTECTÉS' : 'Tous les tests passent.'));
