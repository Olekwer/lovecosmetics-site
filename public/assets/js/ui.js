// Generic UI behaviours: drawers, search, tabs, gallery, qty, chips, carousel, toast, filters.
export function toast(msg) {
  let el = document.querySelector('.toast');
  if (!el) { el = Object.assign(document.createElement('div'), { className: 'toast', role: 'status' }); document.body.append(el); }
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(el._t);
  el._t = setTimeout(() => el.classList.remove('show'), 2200);
}

export function initDrawers() {
  let lastFocus;
  const open = id => {
    const d = document.getElementById(id); if (!d) return;
    lastFocus = document.activeElement;
    d.classList.add('open'); d.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    d.querySelector('button, a, input')?.focus();
  };
  const close = d => {
    d.classList.remove('open'); d.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    lastFocus?.focus();
  };
  document.addEventListener('click', e => {
    const t = e.target.closest('[data-open]');
    if (t) { e.preventDefault(); open(t.dataset.open); }
    const c = e.target.closest('[data-close]');
    if (c) close(c.closest('.drawer'));
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') document.querySelectorAll('.drawer.open').forEach(close);
  });
  return { open };
}

export function initSearch() {
  const btn = document.querySelector('[data-search-toggle]');
  const panel = document.getElementById('search-panel');
  if (!btn || !panel) return;
  btn.addEventListener('click', () => {
    const on = panel.classList.toggle('open');
    btn.setAttribute('aria-expanded', on);
    if (on) panel.querySelector('input').focus();
  });
}

export function initTabs() {
  document.querySelectorAll('[role=tablist]').forEach(list => {
    const tabs = [...list.querySelectorAll('[role=tab]')];
    const select = tab => tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute('aria-selected', on);
      t.tabIndex = on ? 0 : -1;
      const panel = document.getElementById(t.getAttribute('aria-controls'));
      if (panel) panel.hidden = !on;
    });
    list.addEventListener('click', e => { const t = e.target.closest('[role=tab]'); if (t) select(t); });
    list.addEventListener('keydown', e => {
      const i = tabs.indexOf(document.activeElement);
      const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (i < 0 || !step) return;
      const next = tabs[(i + step + tabs.length) % tabs.length];
      next.focus(); select(next);
    });
  });
}

export function initGallery() {
  const g = document.querySelector('[data-gallery]'); if (!g) return;
  const main = g.querySelector('.gallery__main img');
  g.querySelectorAll('.gallery__thumbs button').forEach(b => b.addEventListener('click', () => {
    g.querySelectorAll('.gallery__thumbs button').forEach(x => x.removeAttribute('aria-current'));
    b.setAttribute('aria-current', 'true');
    main.src = b.dataset.src;
    main.classList.toggle('photo', b.classList.contains('ph'));
  }));
}

export function initQty() {
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-qty] button'); if (!b) return;
    const input = b.parentElement.querySelector('input');
    input.value = Math.max(1, +input.value + +b.dataset.d);
  });
}

// Price output of a product card / buy box for the selected variation.
function renderPrice(card, price, old) {
  const out = card.querySelector('[data-price-out]');
  if (out) {
    out.classList.toggle('pc__price--sale', !!old);
    out.innerHTML = old
      ? `<span class="visually-hidden">Цена по акции: </span>${price} Br<s><span class="visually-hidden">Старая цена: </span>${old} Br</s>`
      : `${price} Br`;
    out.animate?.([{ opacity: .3, transform: 'translateY(3px)' }, { opacity: 1, transform: 'none' }], { duration: 250, easing: 'ease-out' });
    const save = card.querySelector('[data-save-out]');
    if (save) { save.hidden = !old; save.textContent = old ? `Выгода ${old - price} Br` : ''; }
    return;
  }
  const legacy = card.querySelector('[data-price]');   // product page buy box
  if (legacy) legacy.textContent = `${price} Br`;
}

// Single-select chip groups (volumes, swatches, filters with aria-pressed)
export function initChoice() {
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-choice] button:not(:disabled)'); if (!b) return;
    const group = b.closest('[data-choice]');
    group.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    const label = group.querySelector('b'); if (label && b.dataset.name) label.textContent = b.dataset.name;
    const card = b.closest('[data-product]');
    if (b.dataset.price && card) renderPrice(card, +b.dataset.price, +b.dataset.old || 0);
    const sb = document.querySelector('[data-sticky-price]');
    if (sb && b.dataset.price) sb.textContent = b.dataset.price + ' Br';
  });
}

export function initCarousels() {
  document.querySelectorAll('[data-carousel]').forEach(wrap => {
    const track = wrap.querySelector('.carousel');
    if (!track) { // grid with title tabs: arrows switch sets
      const tabs = [...wrap.querySelectorAll('button[data-set]')];
      const go = d => { const i = tabs.findIndex(t => t.getAttribute('aria-selected') === 'true'); tabs[(i + d + tabs.length) % tabs.length]?.click(); };
      wrap.querySelector('[data-prev]')?.addEventListener('click', () => go(-1));
      wrap.querySelector('[data-next]')?.addEventListener('click', () => go(1));
      return;
    }
    const bar = wrap.querySelector('.progress i');
    const step = dir => track.scrollBy({ left: dir * track.clientWidth * 0.75, behavior: 'smooth' });
    wrap.querySelector('[data-prev]')?.addEventListener('click', () => step(-1));
    wrap.querySelector('[data-next]')?.addEventListener('click', () => step(1));
    const sync = () => {
      if (!bar) return;
      const max = track.scrollWidth - track.clientWidth || 1;
      const ratio = track.clientWidth / track.scrollWidth;
      bar.style.width = `${Math.max(ratio, 0.15) * 100}%`;
      bar.style.transform = `translateX(${(track.scrollLeft / max) * (1 / Math.max(ratio, 0.15) - 1) * 100}%)`;
    };
    track.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    sync();
  });
  // Section title tabs (Бестселлеры / Новинки) swap carousel sets
  document.querySelectorAll('[data-set-tabs]').forEach(head => {
    head.addEventListener('click', e => {
      const b = e.target.closest('button[data-set]'); if (!b) return;
      head.querySelectorAll('button[data-set]').forEach(x => x.setAttribute('aria-selected', x === b));
      const sec = head.closest('section');
      sec.querySelectorAll('[data-set-panel]').forEach(p => { p.hidden = p.dataset.setPanel !== b.dataset.set; });
      window.dispatchEvent(new Event('resize'));   // re-measure progress bar of the newly shown track
    });
  });
}

export function initFilters() {
  const f = document.querySelector('.filters'); if (!f) return;
  document.querySelectorAll('[data-filters-toggle]').forEach(b => b.addEventListener('click', () => f.classList.toggle('open')));
}

export function initCopy() {
  document.addEventListener('click', e => {
    const c = e.target.closest('[data-copy]'); if (!c) return;
    navigator.clipboard?.writeText(c.dataset.copy);
    toast(`Промокод ${c.dataset.copy} скопирован`);
  });
}

// Countdown to the end of the current day (deal of the day). Timer = external system → interval is fine.
export function initCountdown() {
  document.querySelectorAll('[data-countdown]').forEach(el => {
    const end = new Date(); end.setHours(23, 59, 59, 999);
    const out = Object.fromEntries([...el.querySelectorAll('[data-cd]')].map(b => [b.dataset.cd, b]));
    const pad = n => String(n).padStart(2, '0');
    const tick = () => {
      const left = Math.max(0, end - Date.now());
      out.h.textContent = pad(Math.floor(left / 3.6e6));
      out.m.textContent = pad(Math.floor(left / 6e4) % 60);
      out.s.textContent = pad(Math.floor(left / 1e3) % 60);
    };
    tick(); setInterval(tick, 1000);
  });
}
