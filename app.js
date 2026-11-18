/* ============================================================
   Wonderdiina — app.js
   Panier, personnalisation, tunnel de commande, accessibilité.
   Aucune dépendance. Aucun prix calculé sans affichage du détail.
   ------------------------------------------------------------
   ⚠️  À lire dans le README : cette version envoie la commande
   par WhatsApp + e-mail de secours. Le montant affiché ici est
   une ESTIMATION destinée au client ; la commande doit être
   confirmée côté boutique (voir README, section « Paiement »).
   ============================================================ */

(function () {
  'use strict';

  /* ---------- Configuration boutique ---------- */
  var CONFIG = {
    whatsapp: '212600499120',          // numéro international, sans + ni espaces
    email: 'wonderdiina@gmail.com',
    currencyRate: 0.092,               // MAD → EUR, taux indicatif (affichage seulement)
    shipping: {
      ma_std: { mad: 35, label: 'Maroc — Colis suivi (2 à 4 jours)' },
      cod: { mad: 0, label: 'Remise en main propre (Agadir)' },
      intl: { mad: 0, label: 'International — devis au moment de la commande' }
    },
    freeShippingThreshold: 500
  };

  var STORE_KEY = 'wd_cart_v1';

  /* ---------- Utilitaires ---------- */
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function esc(str) {
    return String(str == null ? '' : str).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function money(mad) {
    return Number(mad).toFixed(2).replace('.', ',') + ' MAD';
  }
  function eur(mad) {
    return (Number(mad) * CONFIG.currencyRate).toFixed(2).replace('.', ',') + ' €';
  }
  function orderRef() {
    var d = new Date();
    var stamp = d.getFullYear().toString().slice(2) +
      String(d.getMonth() + 1).padStart(2, '0') +
      String(d.getDate()).padStart(2, '0');
    return 'WD-' + stamp + '-' + Math.random().toString(36).slice(2, 6).toUpperCase();
  }

  /* ---------- Panier ---------- */
  var cart = [];

  function loadCart() {
    try {
      var raw = localStorage.getItem(STORE_KEY);
      cart = raw ? JSON.parse(raw) : [];
      if (!Array.isArray(cart)) cart = [];
    } catch (e) {
      cart = [];
    }
  }
  function saveCart() {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(cart)); } catch (e) { /* mode privé */ }
    render();
  }
  function cartCount() {
    return cart.reduce(function (n, i) { return n + i.qty; }, 0);
  }
  function cartTotal() {
    return cart.reduce(function (n, i) { return n + i.price * i.qty; }, 0);
  }
  function findItem(sku, perso) {
    return cart.filter(function (i) { return i.sku === sku && (i.perso || '') === (perso || ''); })[0];
  }
  function addItem(item) {
    var existing = findItem(item.sku, item.perso);
    if (existing) existing.qty += item.qty || 1;
    else cart.push({
      sku: item.sku,
      name: item.name,
      price: Number(item.price),
      img: item.img,
      perso: item.perso || '',
      qty: item.qty || 1
    });
    saveCart();
  }
  function setQty(sku, perso, qty) {
    var it = findItem(sku, perso);
    if (!it) return;
    it.qty = Math.max(1, Math.min(20, Number(qty) || 1));
    saveCart();
  }
  function removeItem(sku, perso) {
    cart = cart.filter(function (i) { return !(i.sku === sku && (i.perso || '') === (perso || '')); });
    saveCart();
  }

  /* ---------- Rendu du panier ---------- */
  function render() {
    var count = cartCount();

    $$('.cart-count').forEach(function (el) {
      el.textContent = count;
      if (count === 0) el.setAttribute('hidden', '');
      else el.removeAttribute('hidden');
    });

    var list = $('#cart-lines');
    if (list) {
      if (!cart.length) {
        list.innerHTML =
          '<div class="empty-state">' +
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">' +
          '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4H6z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>' +
          '<p><strong>Votre panier est vide</strong></p>' +
          '<p class="text-sm">Découvrez les créations faites main dans la boutique.</p>' +
          '<a class="btn btn--primary btn--sm" href="/shop.html">Voir la boutique</a>' +
          '</div>';
      } else {
        list.innerHTML = cart.map(function (it, idx) {
          return '<article class="line-item">' +
            '<img src="' + esc(it.img) + '" width="64" height="80" alt="" loading="lazy">' +
            '<div>' +
              '<h3>' + esc(it.name) + '</h3>' +
              (it.perso ? '<span class="perso">« ' + esc(it.perso) + ' »</span>' : '') +
              '<div class="qty" role="group" aria-label="Quantité pour ' + esc(it.name) + '">' +
                '<button type="button" data-qty="-1" data-idx="' + idx + '" aria-label="Retirer un exemplaire">−</button>' +
                '<span aria-live="polite">' + it.qty + '</span>' +
                '<button type="button" data-qty="1" data-idx="' + idx + '" aria-label="Ajouter un exemplaire">+</button>' +
              '</div>' +
            '</div>' +
            '<div style="text-align:right">' +
              '<div class="price">' + money(it.price * it.qty) + '</div>' +
              '<button type="button" class="link-btn" data-remove="' + idx + '">Retirer</button>' +
            '</div>' +
          '</article>';
        }).join('');
      }
    }

    var totalEl = $('#cart-total');
    if (totalEl) totalEl.textContent = money(cartTotal());
    var eurEl = $('#cart-total-eur');
    if (eurEl) {
      eurEl.textContent = cart.length ? '≈ ' + eur(cartTotal()) : '';
    }
    var shipEl = $('#cart-shipping');
    if (shipEl) {
      var missing = CONFIG.freeShippingThreshold - cartTotal();
      shipEl.textContent = cart.length === 0 ? '' :
        missing > 0
          ? 'Livraison Maroc 35 MAD — offerte à partir de 500 MAD (encore ' + money(missing) + ')'
          : 'Livraison Maroc offerte 🎉';
    }
    var checkoutBtn = $('#to-checkout');
    if (checkoutBtn) {
      if (cart.length) checkoutBtn.removeAttribute('aria-disabled');
      else checkoutBtn.setAttribute('aria-disabled', 'true');
    }

    renderCheckoutSummary();
  }

  /* ---------- Ouverture / fermeture des panneaux ---------- */
  var lastFocus = null;

  function openPanel(el, backdrop) {
    if (!el) return;
    lastFocus = document.activeElement;
    el.setAttribute('data-open', 'true');
    if (backdrop) backdrop.setAttribute('data-open', 'true');
    document.body.style.overflow = 'hidden';
    var focusable = el.querySelector('button, [href], input, select, textarea');
    if (focusable) focusable.focus();
  }
  function closePanel(el, backdrop) {
    if (!el) return;
    el.setAttribute('data-open', 'false');
    if (backdrop) backdrop.setAttribute('data-open', 'false');
    document.body.style.overflow = '';
    if (lastFocus && typeof lastFocus.focus === 'function') lastFocus.focus();
  }

  function trapFocus(e, container) {
    if (e.key !== 'Tab' || !container) return;
    var items = $$('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])', container)
      .filter(function (el) { return !el.hasAttribute('disabled') && el.offsetParent !== null; });
    if (!items.length) return;
    var first = items[0], last = items[items.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }

  /* ---------- Toast ---------- */
  var toastTimer = null;
  function toast(message) {
    var el = $('#toast');
    if (!el) return;
    el.textContent = message;
    el.setAttribute('data-open', 'true');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.setAttribute('data-open', 'false'); }, 3200);
  }

  /* ---------- Modale de personnalisation ---------- */
  function openModal() {
    var backdrop = $('#perso-backdrop');
    if (!backdrop) return;
    lastFocus = document.activeElement;
    backdrop.setAttribute('data-open', 'true');
    document.body.style.overflow = 'hidden';
  }
  function closeModal() {
    var backdrop = $('#perso-backdrop');
    if (!backdrop) return;
    backdrop.setAttribute('data-open', 'false');
    document.body.style.overflow = '';
    if (lastFocus && typeof lastFocus.focus === 'function') lastFocus.focus();
  }

  function openPerso(btn) {
    var modal = $('#perso-modal');
    if (!modal) return;
    var d = btn.dataset;

    $('#perso-img', modal).src = d.img || '';
    $('#perso-img', modal).alt = d.name ? 'Aperçu : ' + d.name : '';
    $('#perso-name', modal).textContent = d.name || '';
    $('#perso-price', modal).textContent = money(d.price);
    $('#perso-sku', modal).value = d.sku;
    $('#perso-label', modal).textContent = d.persoLabel || 'Texte à personnaliser';
    var input = $('#perso-text', modal);
    input.value = '';
    input.setAttribute('maxlength', d.persoMax || '24');
    $('#perso-hint', modal).textContent = (d.persoMax || '24') + ' caractères maximum. Vérifiez l’orthographe : la personnalisation est définitive.';
    $('#perso-note', modal).value = '';
    $('#perso-qty', modal).value = '1';
    $('#perso-error', modal).textContent = '';
    openModal();
    setTimeout(function () { input.focus(); }, 140);
  }

  function submitPerso() {
    var modal = $('#perso-modal');
    if (!modal) return;
    var text = $('#perso-text', modal).value.trim();
    var errEl = $('#perso-error', modal);

    if (!text) {
      errEl.textContent = 'Merci d’indiquer le texte à personnaliser.';
      $('#perso-text', modal).setAttribute('aria-invalid', 'true');
      $('#perso-text', modal).focus();
      return;
    }
    $('#perso-text', modal).removeAttribute('aria-invalid');
    errEl.textContent = '';

    var note = $('#perso-note', modal).value.trim();
    var perso = text + (note ? ' — ' + note : '');

    addItem({
      sku: $('#perso-sku', modal).value,
      name: $('#perso-name', modal).textContent,
      price: parseFloat($('#perso-price', modal).textContent.replace(',', '.')),
      img: $('#perso-img', modal).getAttribute('src'),
      perso: perso,
      qty: parseInt($('#perso-qty', modal).value, 10) || 1
    });

    closeModal();
    toast('Ajouté au panier');
    openPanel($('#cart-drawer'), $('#cart-backdrop'));
  }

  /* ---------- Tunnel de commande ---------- */
  function renderCheckoutSummary() {
    var wrap = $('#order-lines');
    if (!wrap) return;

    if (!cart.length) {
      wrap.innerHTML = '<tr><td colspan="3" style="text-align:center;padding:32px 12px">' +
        'Votre panier est vide. <a href="/shop.html">Retour à la boutique</a>.</td></tr>';
      $('#order-subtotal').textContent = money(0);
      var shipEl = $('#order-shipping');
      if (shipEl) shipEl.textContent = '—';
      $('#order-total').textContent = money(0);
      var submit = $('#order-submit');
      if (submit) submit.setAttribute('aria-disabled', 'true');
      return;
    }

    wrap.innerHTML = cart.map(function (it) {
      return '<tr>' +
        '<td>' + esc(it.name) +
          (it.perso ? '<br><span class="text-sm">Personnalisation : « ' + esc(it.perso) + ' »</span>' : '') +
        '</td>' +
        '<td class="num">' + it.qty + '</td>' +
        '<td class="num">' + money(it.price * it.qty) + '</td>' +
      '</tr>';
    }).join('');

    var sub = cartTotal();
    var method = (document.querySelector('input[name="delivery"]:checked') || {}).value || 'ma_std';
    var ship = sub >= CONFIG.freeShippingThreshold ? 0 : (CONFIG.shipping[method] ? CONFIG.shipping[method].mad : 0);

    $('#order-subtotal').textContent = money(sub);
    $('#order-shipping').textContent = method === 'intl' ? 'devis' : money(ship);
    $('#order-total').textContent = method === 'intl' ? money(sub) + ' + port' : money(sub + ship);
    var submit = $('#order-submit');
    if (submit) submit.removeAttribute('aria-disabled');
  }

  function buildOrderMessage(data, ref) {
    var sub = cartTotal();
    var method = data.delivery;
    var ship = sub >= CONFIG.freeShippingThreshold ? 0 : (CONFIG.shipping[method] ? CONFIG.shipping[method].mad : 0);
    var lines = cart.map(function (it) {
      return '• ' + it.name + ' × ' + it.qty + ' — ' + money(it.price * it.qty) +
        (it.perso ? '\n   ↳ Personnalisation : « ' + it.perso + ' »' : '');
    }).join('\n');

    var paymentLabels = {
      wa: 'À confirmer avec vous (WhatsApp)',
      transfer: 'Virement bancaire',
      paypal: 'PayPal',
      cod: 'Paiement à la livraison (Agadir et région)'
    };

    return 'NOUVELLE COMMANDE — ' + ref + '\n\n' +
      lines + '\n\n' +
      'Sous-total : ' + money(sub) + '\n' +
      'Livraison (' + CONFIG.shipping[method].label + ') : ' +
        (method === 'intl' ? 'à confirmer' : money(ship)) + '\n' +
      'TOTAL : ' + (method === 'intl' ? money(sub) + ' + port' : money(sub + ship)) + '\n\n' +
      'Client : ' + data.name + '\n' +
      'Téléphone : ' + data.phone + '\n' +
      'E-mail : ' + (data.email || '—') + '\n' +
      'Ville : ' + data.city + '\n' +
      'Adresse : ' + data.address + '\n' +
      'Paiement souhaité : ' + (paymentLabels[data.payment] || data.payment) + '\n' +
      (data.notes ? 'Remarques : ' + data.notes + '\n' : '') +
      '\nEnvoyé depuis wonderdiina.com';
  }

  function handleOrderSubmit(e) {
    e.preventDefault();
    var form = e.currentTarget;

    if (!cart.length) { toast('Votre panier est vide.'); return; }
    if (!form.checkValidity()) {
      var firstInvalid = form.querySelector(':invalid');
      if (firstInvalid) firstInvalid.focus();
      form.reportValidity();
      return;
    }

    var data = {
      name: form.elements.name.value.trim(),
      phone: form.elements.phone.value.trim(),
      email: form.elements.email ? form.elements.email.value.trim() : '',
      city: form.elements.city.value.trim(),
      address: form.elements.address.value.trim(),
      delivery: (form.querySelector('input[name="delivery"]:checked') || {}).value || 'ma_std',
      payment: (form.querySelector('input[name="payment"]:checked') || {}).value || 'wa',
      notes: form.elements.notes ? form.elements.notes.value.trim() : ''
    };

    var ref = orderRef();
    var message = buildOrderMessage(data, ref);

    /* Sauvegarde locale de la dernière commande (le client peut la retrouver) */
    try {
      localStorage.setItem('wd_last_order', JSON.stringify({ ref: ref, message: message, date: new Date().toISOString() }));
    } catch (err) { /* ignore */ }

    /* 1) WhatsApp — canal principal */
    var waUrl = 'https://wa.me/' + CONFIG.whatsapp + '?text=' + encodeURIComponent(message);
    /* 2) E-mail de secours (si le client préfère écrire) */
    var mailUrl = 'mailto:' + CONFIG.email +
      '?subject=' + encodeURIComponent('Commande ' + ref) +
      '&body=' + encodeURIComponent(message);

    var recap = $('#order-recap');
    if (recap) {
      recap.hidden = false;
      $('#recap-ref').textContent = ref;
      $('#recap-wa').href = waUrl;
      $('#recap-mail').href = mailUrl;
      $('#recap-print').onclick = function () { window.print(); };
      $('#order-form').hidden = true;
      recap.scrollIntoView({ behavior: 'smooth', block: 'start' });
      $('#recap-ref').focus && $('#recap-ref').setAttribute('tabindex', '-1');
    }

    window.open(waUrl, '_blank', 'noopener');
    cart = [];
    saveCart();
  }

  /* ---------- Formulaire de contact ---------- */
  function handleContactSubmit(e) {
    var form = e.currentTarget;
    var hp = form.querySelector('[name="_gotcha"]');
    if (hp && hp.value) { e.preventDefault(); return; }   // robot détecté
    if (!form.checkValidity()) {
      e.preventDefault();
      var invalid = form.querySelector(':invalid');
      if (invalid) invalid.focus();
      form.reportValidity();
      return;
    }
    /* Formspree gère l'envoi ; on laisse le navigateur suivre l'action du formulaire. */
  }

  /* ---------- Initialisation ---------- */
  function init() {
    loadCart();

    /* Navigation mobile */
    var toggle = $('#menu-toggle');
    if (toggle) {
      toggle.addEventListener('click', function () {
        var nav = $('#mobile-nav');
        var open = nav.getAttribute('data-open') === 'true';
        nav.setAttribute('data-open', String(!open));
        toggle.setAttribute('aria-expanded', String(!open));
      });
    }

    /* Panier */
    var openCart = $('#open-cart');
    if (openCart) openCart.addEventListener('click', function () {
      openPanel($('#cart-drawer'), $('#cart-backdrop'));
    });
    $$('[data-close-cart]').forEach(function (b) {
      b.addEventListener('click', function () { closePanel($('#cart-drawer'), $('#cart-backdrop')); });
    });
    var checkoutBtn = $('#to-checkout');
    if (checkoutBtn) {
      checkoutBtn.addEventListener('click', function (e) {
        if (checkoutBtn.getAttribute('aria-disabled') === 'true') {
          e.preventDefault();
          toast('Votre panier est vide pour le moment.');
        }
      });
    }
    var cartBackdrop = $('#cart-backdrop');
    if (cartBackdrop) cartBackdrop.addEventListener('click', function () {
      closePanel($('#cart-drawer'), cartBackdrop);
    });

    /* Quantités & suppression (délégation) */
    var drawer = $('#cart-drawer');
    if (drawer) {
      drawer.addEventListener('click', function (e) {
        var qtyBtn = e.target.closest('[data-qty]');
        if (qtyBtn) {
          var it = cart[Number(qtyBtn.dataset.idx)];
          if (it) setQty(it.sku, it.perso, it.qty + Number(qtyBtn.dataset.qty));
          return;
        }
        var removeBtn = e.target.closest('[data-remove]');
        if (removeBtn) {
          var item = cart[Number(removeBtn.dataset.remove)];
          if (item) { removeItem(item.sku, item.perso); toast('Article retiré'); }
        }
      });
    }

    /* Boutons produit : personnalisation ou ajout direct */
    document.addEventListener('click', function (e) {
      var addBtn = e.target.closest('[data-add]');
      if (!addBtn) return;
      e.preventDefault();
      if (addBtn.dataset.perso === '1') { openPerso(addBtn); return; }
      addItem({
        sku: addBtn.dataset.sku,
        name: addBtn.dataset.name,
        price: addBtn.dataset.price,
        img: addBtn.dataset.img,
        qty: 1
      });
      toast('Ajouté au panier');
      openPanel($('#cart-drawer'), $('#cart-backdrop'));
    });

    /* Modale personnalisation */
    var persoModal = $('#perso-modal');
    if (persoModal) {
      $$('[data-close-perso]').forEach(function (b) {
        b.addEventListener('click', function () { closeModal(); });
      });
      var pb = $('#perso-backdrop');
      if (pb) pb.addEventListener('click', function (e) {
        if (e.target === pb) closeModal();
      });
      var pf = $('#perso-form');
      if (pf) pf.addEventListener('submit', function (e) { e.preventDefault(); submitPerso(); });
    }

    /* Échap + piège de focus */
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      var openDrawer = $('.drawer[data-open="true"]');
      var persoBackdrop = $('#perso-backdrop[data-open="true"]');
      if (persoBackdrop) {
        closeModal();
      } else if (openDrawer) {
        closePanel(openDrawer, $('#cart-backdrop'));
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab') return;
      var openDrawer = $('.drawer[data-open="true"]');
      if (openDrawer) trapFocus(e, openDrawer);
      var persoOpen = $('#perso-backdrop[data-open="true"] .modal');
      if (persoOpen) trapFocus(e, persoOpen);
    });

    /* Commande */
    var orderForm = $('#order-form');
    if (orderForm) {
      orderForm.addEventListener('submit', handleOrderSubmit);
      orderForm.addEventListener('change', function (e) {
        if (e.target.name === 'delivery') renderCheckoutSummary();
      });
    }

    /* Contact */
    var contactForm = $('#contact-form');
    if (contactForm) contactForm.addEventListener('submit', handleContactSubmit);

    /* Année du pied de page */
    $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

    render();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
