// Renders cart state: header counters, mini-cart drawer, full cart page.
import { cart } from './store.js';
import { money, FREE_SHIPPING, COUPONS } from './format.js';

const P = () => window.LC_PRODUCTS || {};
const priceOf = (p, variant) => (p.variants?.find(v => v.label === variant)?.price ?? p.price);
export const subtotal = () => cart.items().reduce((s, i) => s + priceOf(P()[i.id] || { price: 0 }, i.variant) * i.qty, 0);

const ICON_X = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg>';
const EMPTY = `<div class="mc-empty"><svg viewBox="0 0 64 64"><path d="M14 22h36l-3 30H17z"/><path d="M24 22v-4a8 8 0 0 1 16 0v4"/></svg><p>В корзине пока пусто</p><a class="btn btn--outline" href="catalog.html" style="margin-top:16px">В каталог</a></div>`;

function counters() {
  const n = cart.count();
  document.querySelectorAll('[data-cart-count]').forEach(el => { el.textContent = n; el.toggleAttribute('data-zero', n === 0); });
}

function shippingBar(sum) {
  const left = Math.max(0, FREE_SHIPPING - sum);
  const pct = Math.min(100, (sum / FREE_SHIPPING) * 100);
  return `<p class="mc-progress">${left ? `До бесплатной доставки — ${money(left)}` : 'Доставка бесплатно ✦'}</p><div class="mc-bar"><i style="width:${pct}%"></i></div>`;
}

function miniCart() {
  const body = document.querySelector('[data-minicart-body]');
  const foot = document.querySelector('[data-minicart-foot]');
  if (!body) return;
  const items = cart.items();
  if (!items.length) { body.innerHTML = EMPTY; foot.hidden = true; return; }
  foot.hidden = false;
  body.innerHTML = items.map(i => {
    const p = P()[i.id]; if (!p) return '';
    return `<div class="mc-item"><img src="${p.img}" alt="" width="72" height="72"><div><h3><a href="product.html">${p.name}</a></h3>${i.variant ? `<small class="muted">${i.variant}</small>` : ''}<div class="price">${i.qty} × ${money(priceOf(p, i.variant))}</div></div><button class="mc-remove" data-rm="${i.id}" data-var="${i.variant}">Удалить</button></div>`;
  }).join('');
  const sum = subtotal();
  foot.querySelector('[data-mc-total]').textContent = money(sum);
  foot.querySelector('[data-mc-ship]').innerHTML = shippingBar(sum);
}

function cartPage() {
  const root = document.querySelector('[data-cart-page]');
  if (!root) return;
  const items = cart.items();
  root.querySelector('[data-cart-empty]').hidden = items.length > 0;
  root.querySelector('[data-cart-full]').hidden = items.length === 0;
  const list = root.querySelector('[data-cart-rows]');
  list.innerHTML = items.map(i => {
    const p = P()[i.id]; if (!p) return '';
    const price = priceOf(p, i.variant);
    return `<div class="cart-row"><img src="${p.img}" alt="${p.name}" width="96" height="96"><div><h3><a href="product.html">${p.name}</a></h3><p class="var">${i.variant || p.brand}</p></div>
      <div class="qty qty--sm" data-qty-cart="${i.id}" data-var="${i.variant}"><button type="button" data-d="-1" aria-label="Меньше">−</button><input type="number" value="${i.qty}" min="1" aria-label="Количество"><button type="button" data-d="1" aria-label="Больше">+</button></div>
      <div class="sum">${money(price * i.qty)}</div><button class="rm" data-rm="${i.id}" data-var="${i.variant}" aria-label="Удалить ${p.name}">${ICON_X}</button></div>`;
  }).join('');
  const sum = subtotal();
  const code = sessionStorage.getItem('lc_coupon');
  const disc = code && COUPONS[code] ? Math.round(sum * COUPONS[code]) : 0;
  const ship = sum - disc >= FREE_SHIPPING || !sum ? 0 : 7;
  root.querySelector('[data-sum-sub]').textContent = money(sum);
  root.querySelector('[data-sum-disc]').textContent = disc ? `−${money(disc)}` : '—';
  root.querySelector('[data-sum-ship]').textContent = ship ? money(ship) : 'Бесплатно';
  root.querySelector('[data-sum-total]').textContent = money(sum - disc + ship);
  root.querySelector('[data-ship-bar]').innerHTML = shippingBar(sum);
}

export function renderCart() { counters(); miniCart(); cartPage(); }

export function initCart() {
  document.addEventListener('click', e => {
    const rm = e.target.closest('[data-rm]');
    if (rm) cart.remove(rm.dataset.rm, rm.dataset.var);
    const q = e.target.closest('[data-qty-cart] button');
    if (q) {
      const box = q.closest('[data-qty-cart]');
      const input = box.querySelector('input');
      cart.setQty(box.dataset.qtyCart, box.dataset.var, +input.value + +q.dataset.d);
    }
  });
  document.addEventListener('change', e => {
    const box = e.target.closest('[data-qty-cart]');
    if (box) cart.setQty(box.dataset.qtyCart, box.dataset.var, +e.target.value || 1);
  });
  document.addEventListener('lc:change', renderCart);
  renderCart();
}
