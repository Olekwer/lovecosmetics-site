"""Cart, checkout and order-received pages (WooCommerce cart / checkout / thankyou)."""
from data import BY_ID
from ui import img, icon, page_head, sec_head, carousel

SUMMARY_ROWS = '''<dl>
  <dt>Товары</dt><dd data-sum-sub>0 Br</dd>
  <dt>Скидка</dt><dd data-sum-disc>—</dd>
  <dt>Доставка</dt><dd data-sum-ship>—</dd>
</dl>
<dl class="total"><dt>К оплате</dt><dd data-sum-total>0 Br</dd></dl>'''

# Prototype only: pre-fills the cart so the page isn't empty on first open (cart.html?empty shows the empty state).
DEMO_SEED = """<script type="module">import {cart} from './assets/js/store.js';
if(location.search!=='?empty' && !cart.items().length){cart.add('niacinamide-10','30 мл',1);cart.add('rice-7','50 мл',1);cart.add('collagen-mask','1 шт',2);}
if(location.search==='?empty'){localStorage.removeItem('lc_cart');document.dispatchEvent(new CustomEvent('lc:change'));}</script>"""


def cart():
    upsell = [BY_ID[i] for i in ("hyaluron-mask", "collagen-mask", "foam-cleanser", "enzyme-powder", "sun-cream")]
    body = page_head("Корзина", [("Главная", "index.html"), ("Корзина", None)]) + f"""<div class="container" data-cart-page>
<div class="empty-state" data-cart-empty hidden>{icon("bag")}<h2 class="h2">Корзина пуста</h2><p>Загляните в бестселлеры — там лучшие средства по отзывам покупателей.</p><a class="btn btn--primary" href="catalog.html">В каталог</a></div>
<div class="cart" data-cart-full>
  <section aria-label="Товары в корзине"><div class="cart-table" data-cart-rows aria-live="polite"></div>
    <a href="catalog.html" class="btn btn--outline" style="margin-top:18px">{icon("arrow-l")} Продолжить покупки</a></section>
  <aside class="summary" aria-label="Итог заказа"><h2>Ваш заказ</h2>
    <div data-ship-bar></div>
    <form class="coupon" data-coupon><label class="visually-hidden" for="cp">Промокод</label><input class="input" id="cp" placeholder="Промокод, например PEACH20"><button class="btn btn--outline" type="submit">Применить</button></form>
    {SUMMARY_ROWS}
    <a class="btn btn--primary btn--block" href="checkout.html" style="margin-top:20px;border-radius:var(--r-sm)">Оформить заказ</a>
    <p class="secure">{icon("lock")} Безопасная оплата · данные защищены</p>
  </aside>
</div></div>
<section class="container sec" data-carousel>{sec_head("Добавьте к заказу", arrows=True)}{carousel(upsell)}</section>
{DEMO_SEED}"""
    return dict(title="Корзина", path="cart/", active="", body=body, noindex=True, desc="Корзина покупок LoveCosmetics.")


def _opt(name, title, sub, price, checked=False):
    return (f'<label class="opt-card"><span class="check"><input type="radio" name="{name}"{" checked" if checked else ""}>'
            f'<span>{title}<small>{sub}</small></span></span><span class="p">{price}</span></label>')


def checkout():
    items = [(BY_ID["niacinamide-10"], 1, "30 мл"), (BY_ID["rice-7"], 1, "50 мл"), (BY_ID["collagen-mask"], 2, "1 шт")]
    rows = "".join(f'<div class="co-item">{img(p["img"], "", 112, 112)}<div>{p["name"]}<div class="q">{v + " · " if v else ""}× {q}</div></div><b>{p["price"] * q} Br</b></div>' for p, q, v in items)
    total = sum(p["price"] * q for p, q, _ in items)
    body = page_head("Оформление заказа", [("Главная", "index.html"), ("Корзина", "cart.html"), ("Оформление", None)]) + f"""<div class="container">
<form class="checkout" data-validate data-success="Заказ оформлен!" data-redirect="order-received.html" novalidate>
<div>
  <section class="co-step"><h2><span>1</span>Контактные данные</h2>
    <p class="muted" style="font-size:14px;margin:-10px 0 18px">Уже покупали? <a href="login.html" style="color:var(--m)">Войдите</a> — заполним всё за вас.</p>
    <div class="form-grid">
      <div class="field"><label for="fn">Имя *</label><input class="input" id="fn" required autocomplete="given-name"><span class="err" hidden>Укажите имя</span></div>
      <div class="field"><label for="ln">Фамилия</label><input class="input" id="ln" autocomplete="family-name"></div>
      <div class="field"><label for="ph">Телефон *</label><input class="input" id="ph" type="tel" required placeholder="+375 (29) 000-00-00" autocomplete="tel"><span class="err" hidden>Укажите телефон</span></div>
      <div class="field"><label for="em">E-mail *</label><input class="input" id="em" type="email" required autocomplete="email"><span class="err" hidden>Проверьте e-mail</span></div>
      <label class="check full"><input type="checkbox"> Создать аккаунт для отслеживания заказов</label>
    </div></section>
  <section class="co-step"><h2><span>2</span>Доставка</h2>
    <div class="opt-cards">
      {_opt("ship", "Курьер по Минску", "Завтра, 10:00–22:00", "7 Br", True)}
      {_opt("ship", "Европочта", "2–3 дня, до отделения", "5 Br")}
      {_opt("ship", "Белпочта", "3–5 дней по Беларуси", "6 Br")}
      {_opt("ship", "Самовывоз", "пр. Независимости, 1 · сегодня после 16:00", "Бесплатно")}
    </div>
    <div class="form-grid" style="margin-top:20px">
      <div class="field"><label for="city">Город *</label><input class="input" id="city" required value="Минск" autocomplete="address-level2"><span class="err" hidden>Укажите город</span></div>
      <div class="field"><label for="addr">Улица, дом, квартира *</label><input class="input" id="addr" required autocomplete="street-address"><span class="err" hidden>Укажите адрес</span></div>
      <div class="field full"><label for="note">Комментарий к заказу</label><textarea class="textarea" id="note" placeholder="Код домофона, удобное время…"></textarea></div>
    </div></section>
  <section class="co-step"><h2><span>3</span>Оплата</h2>
    <div class="opt-cards">
      {_opt("pay", "Картой онлайн", "Visa, Mastercard, Белкарт", icon("card"), True)}
      {_opt("pay", "ЕРИП", "Оплата через интернет-банкинг", "")}
      {_opt("pay", "При получении", "Наличными или картой курьеру", "")}
    </div></section>
</div>
<aside class="summary" aria-label="Ваш заказ"><h2>Ваш заказ</h2><div class="co-items">{rows}</div>
  <dl><dt>Товары</dt><dd>{total} Br</dd><dt>Доставка</dt><dd>Бесплатно</dd></dl>
  <dl class="total"><dt>К оплате</dt><dd>{total} Br</dd></dl>
  <label class="check" style="margin-top:18px;font-size:13px"><input type="checkbox" required> Согласен(на) с условиями и политикой конфиденциальности</label>
  <button class="btn btn--primary btn--block" type="submit" style="margin-top:18px;border-radius:var(--r-sm)">Подтвердить заказ</button>
  <p class="secure">{icon("lock")} Защищённое соединение</p>
</aside>
</form></div>"""
    return dict(title="Оформление заказа", path="checkout/", active="", body=body, noindex=True, desc="Оформление заказа LoveCosmetics.")


def order_received():
    body = page_head("Спасибо за заказ!", [("Главная", "index.html"), ("Заказ принят", None)],
                     "Заказ №10482 принят. Мы отправили подтверждение на почту и позвоним для уточнения доставки.", band=True) + """<div class="container" style="margin-top:var(--gap)">
<div class="dash"><div class="stat"><small>Номер</small><b>№10482</b></div><div class="stat"><small>Доставка</small><b style="font-size:20px">Завтра, курьер</b></div><div class="stat stat--accent"><small>Сумма</small><b>226 Br</b></div></div>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn--primary" href="account.html">Отследить заказ</a><a class="btn btn--outline" href="catalog.html">Продолжить покупки</a></div></div>"""
    return dict(title="Заказ принят", path="checkout/order-received/", active="", body=body, noindex=True, desc="Заказ принят.")
