// Persistent client state (cart + wishlist) in localStorage. Pure data layer, no DOM.
const KEY = { cart: 'lc_cart', wish: 'lc_wish' };
const read = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } };
const write = (k, v) => { localStorage.setItem(k, JSON.stringify(v)); document.dispatchEvent(new CustomEvent('lc:change', { detail: k })); };

export const cart = {
  items: () => read(KEY.cart, []),
  add(id, variant = '', qty = 1) {
    const items = cart.items();
    const hit = items.find(i => i.id === id && i.variant === variant);
    hit ? (hit.qty += qty) : items.push({ id, variant, qty });
    write(KEY.cart, items);
  },
  setQty(id, variant, qty) {
    const items = cart.items().map(i => (i.id === id && i.variant === variant ? { ...i, qty: Math.max(1, qty) } : i));
    write(KEY.cart, items);
  },
  remove(id, variant) { write(KEY.cart, cart.items().filter(i => !(i.id === id && i.variant === variant))); },
  count: () => cart.items().reduce((s, i) => s + i.qty, 0),
};

export const wish = {
  ids: () => read(KEY.wish, []),
  has: id => wish.ids().includes(id),
  toggle(id) {
    const ids = wish.ids();
    write(KEY.wish, ids.includes(id) ? ids.filter(x => x !== id) : [...ids, id]);
    return wish.has(id);
  },
};
