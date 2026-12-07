// Commerce interactions wired to the store: add to cart, wishlist toggles, coupon, forms.
import { cart, wish } from './store.js';
import { toast } from './ui.js';
import { COUPONS } from './format.js';

function selectedVariant(scope) {
  return scope?.querySelector('[data-choice] [aria-pressed="true"]')?.dataset.name || '';
}

export function initAddToCart(drawers) {
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-add]'); if (!b) return;
    e.preventDefault();
    const scope = b.closest('[data-product]');
    const qty = +(scope?.querySelector('[data-qty] input')?.value || 1);
    b.classList.add('is-loading');
    setTimeout(() => {               // emulates WooCommerce AJAX add_to_cart
      b.classList.remove('is-loading');
      cart.add(b.dataset.add, selectedVariant(scope), qty);
      if (b.dataset.buyNow !== undefined) { location.href = 'checkout.html'; return; }
      if (b.dataset.quiet !== undefined) {   // shelf cards: inline confirmation instead of opening the drawer
        const btn = b.closest('[data-product]')?.querySelector('.pc__add') || b;
        btn.classList.add('added');
        setTimeout(() => btn.classList.remove('added'), 1600);
        toast('Добавлено в корзину');
        return;
      }
      drawers.open('minicart');
    }, 350);
  });
}

function paintWish() {
  document.querySelectorAll('[data-wish]').forEach(b => {
    const on = wish.has(b.dataset.wish);
    b.setAttribute('aria-pressed', on);
    b.setAttribute('aria-label', on ? 'Убрать из избранного' : 'В избранное');
  });
  const n = wish.ids().length;
  document.querySelectorAll('[data-wish-count]').forEach(el => { el.textContent = n; el.toggleAttribute('data-zero', n === 0); });
  const page = document.querySelector('[data-wishlist-page]');
  if (page) {
    const ids = wish.ids();
    page.querySelectorAll('[data-product]').forEach(c => { c.hidden = !ids.includes(c.dataset.product); });
    page.querySelector('[data-wish-empty]').hidden = ids.length > 0;
  }
}

export function initWishlist() {
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-wish]'); if (!b) return;
    e.preventDefault();
    toast(wish.toggle(b.dataset.wish) ? 'Добавлено в избранное' : 'Удалено из избранного');
  });
  document.addEventListener('lc:change', paintWish);
  paintWish();
}

export function initCoupon() {
  document.querySelectorAll('[data-coupon]').forEach(form => form.addEventListener('submit', e => {
    e.preventDefault();
    const code = form.querySelector('input').value.trim().toUpperCase();
    if (COUPONS[code]) { sessionStorage.setItem('lc_coupon', code); toast(`Промокод ${code} применён`); }
    else toast('Промокод не найден');
    document.dispatchEvent(new CustomEvent('lc:change'));
  }));
}

// Lightweight client validation; real validation stays server-side in WooCommerce.
export function initForms() {
  document.querySelectorAll('form[data-validate]').forEach(form => form.addEventListener('submit', e => {
    e.preventDefault();
    let ok = true;
    form.querySelectorAll('[required]').forEach(inp => {
      const bad = !inp.value.trim() || (inp.type === 'email' && !/^\S+@\S+\.\S+$/.test(inp.value));
      inp.setAttribute('aria-invalid', bad);
      const err = inp.closest('.field')?.querySelector('.err');
      if (err) err.hidden = !bad;
      ok &&= !bad;
    });
    if (!ok) { form.querySelector('[aria-invalid="true"]')?.focus(); return; }
    toast(form.dataset.success || 'Отправлено');
    if (form.dataset.redirect) setTimeout(() => (location.href = form.dataset.redirect), 700);
  }));
}
