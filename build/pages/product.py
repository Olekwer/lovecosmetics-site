"""Single product page (WooCommerce single-product template)."""
from data import BY_ID, PRODUCTS
from ui import img, icon, stars, breadcrumbs, sec_head, carousel, ICONS

P = dict(BY_ID["peach-70-serum"])
VARIANTS = [dict(label="30 мл", price=89), dict(label="50 мл", price=119), dict(label="100 мл", price=169, na=True)]

REVIEWS = [
    ("Анастасия", "Комбинированная", 5, "29 ноября 2026", "Пользуюсь месяц — тон реально выровнялся, следы от акне посветлели. Текстура лёгкая, не липнет, пахнет персиком."),
    ("Мария", "Сухая", 5, "17 ноября 2026", "Под крем ложится идеально. Брала 30 мл на пробу, теперь возьму 50."),
    ("Ольга", "Чувствительная", 4, "3 ноября 2026", "Без раздражения, но эффект накопительный — первые две недели ничего не видела."),
]


def _gallery():
    shots = [("p-serum-pink", False), ("l-texture", True), ("l-routine", True), ("p-hero-serum", False)]
    thumbs = "".join(
        f'<button type="button" class="{"ph" if ph else ""}" data-src="assets/img/{s}.webp"{" aria-current=\"true\"" if i == 0 else ""} aria-label="Фото {i + 1}">{img(s, "", 160, 160)}</button>'
        for i, (s, ph) in enumerate(shots))
    return (f'<div class="gallery" data-gallery><div class="gallery__thumbs">{thumbs}</div>'
            f'<div class="gallery__main"><span class="pc__badge">−10%</span>{img("p-serum-pink", P["name"], 800, 800, priority=True)}</div></div>')


def _buybox():
    vol = "".join(
        f'<button type="button" aria-pressed="{str(i == 0).lower()}" data-name="{v["label"]}" data-price="{v["price"]}"{" disabled" if v.get("na") else ""}>{v["label"]}</button>'
        for i, v in enumerate(VARIANTS))
    perks = [("truck", "Доставка завтра по Минску"), ("gift", "Миниатюра в подарок"), ("shield", "Оригинал из Кореи"), ("box", "Возврат 14 дней")]
    return f"""<div class="pdp-info" data-product="{P["id"]}">
  <p class="pc__brand"><a href="brand.html">Anua</a></p>
  <h1 class="h1">Anua Peach 70 Niacin Serum</h1>
  <div class="rating" style="margin-top:12px">{stars(P["rating"])}<a href="#reviews">{P["reviews"]} отзывов</a></div>
  <p class="lead">Сыворотка с 70% экстракта персика и 5% ниацинамида. Выравнивает тон, сужает поры и дарит коже тёплое сияние без жирного блеска.</p>
  <div class="pdp-price"><b data-price>89 Br</b><s>99 Br</s><span class="pc__badge">−10%</span></div>
  <p class="stock-line">В наличии · отправим сегодня</p>
  <div class="pdp-block"><p class="vol-label">Объём</p><div class="vol" data-choice role="group" aria-label="Объём">{vol}</div></div>
  <div class="pdp-buy">
    <div class="qty" data-qty><button type="button" data-d="-1" aria-label="Меньше">−</button><input type="number" value="1" min="1" aria-label="Количество"><button type="button" data-d="1" aria-label="Больше">+</button></div>
    <button class="btn btn--primary" type="button" data-add="{P["id"]}">Добавить в корзину</button>
    <button class="wish-lg" type="button" data-wish="{P["id"]}" aria-pressed="false" aria-label="В избранное"><svg viewBox="0 0 24 24">{ICONS["heart"]}</svg></button>
  </div>
  <button class="btn btn--outline btn--block" type="button" data-add="{P["id"]}" data-buy-now style="margin-top:10px;border-radius:var(--r-sm)">Купить в 1 клик</button>
  <div class="pdp-perks">{"".join(f"<div>{icon(i)}{t}</div>" for i, t in perks)}</div>
</div>"""


def _tabs():
    spec = [("Бренд", "Anua"), ("Страна", "Южная Корея"), ("Объём", "30 / 50 мл"), ("Тип кожи", "Все типы, тусклая, с пигментацией"),
            ("Задача", "Сияние, ровный тон, поры"), ("Активы", "Экстракт персика 70%, ниацинамид 5%, пантенол"), ("Срок годности", "24 месяца")]
    rows = "".join(f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in spec)
    return f"""<section class="container sec tabs" aria-label="Подробности о товаре">
<div role="tablist" aria-label="Информация">
  <button role="tab" id="t1" aria-controls="tp1" aria-selected="true">Описание</button>
  <button role="tab" id="t2" aria-controls="tp2" aria-selected="false" tabindex="-1">Характеристики</button>
  <button role="tab" id="t3" aria-controls="tp3" aria-selected="false" tabindex="-1">Состав</button>
  <button role="tab" id="t4" aria-controls="tp4" aria-selected="false" tabindex="-1">Применение</button>
  <button role="tab" id="t5" aria-controls="tp5" aria-selected="false" tabindex="-1">Доставка и оплата</button>
</div>
<div role="tabpanel" id="tp1" aria-labelledby="t1" class="prose"><p>Peach 70 Niacin Serum — флагман персиковой линейки Anua. 70% экстракта персика из региона Чхондо питают и смягчают кожу, а 5% ниацинамида выравнивают тон и делают поры менее заметными.</p><p>Лёгкая гелевая текстура впитывается за секунды и не оставляет плёнки — сыворотку удобно наслаивать под крем и SPF.</p><ul><li>Видимое сияние уже через 2 недели</li><li>Подходит для чувствительной кожи</li><li>Без отдушек и спирта</li></ul></div>
<div role="tabpanel" id="tp2" aria-labelledby="t2" hidden><table class="spec">{rows}</table></div>
<div role="tabpanel" id="tp3" aria-labelledby="t3" hidden><p class="inci">Prunus Persica (Peach) Fruit Extract (70%), Niacinamide, Butylene Glycol, Glycerin, 1,2-Hexanediol, Panthenol, Sodium Hyaluronate, Ceramide NP, Allantoin, Carbomer, Arginine, Xanthan Gum, Ethylhexylglycerin, Adenosine.</p></div>
<div role="tabpanel" id="tp4" aria-labelledby="t4" hidden><ol class="steps"><li>Очистите кожу и нанесите тонер.</li><li>Распределите 2–3 капли сыворотки по лицу похлопывающими движениями.</li><li>Завершите кремом; утром — обязательно SPF.</li></ol></div>
<div role="tabpanel" id="tp5" aria-labelledby="t5" hidden class="prose"><p>Курьером по Минску — завтра, 7 Br (бесплатно от 100 Br). По Беларуси — Европочта и Белпочта, 2–4 дня. Оплата картой онлайн, через ЕРИП или при получении. <a href="delivery.html">Подробнее</a></p></div>
</section>"""


def _reviews():
    bars = "".join(f'<div><span>{s}</span><i style="--w:{w}%"></i><span>{n}</span></div>' for s, w, n in [(5, 86, 181), (4, 10, 21), (3, 3, 6), (2, 1, 2), (1, 0, 1)])
    items = "".join(
        f'<article class="review"><header><div><b>{n}</b><p class="skin">Тип кожи: {s}</p></div>'
        f'<div style="text-align:right">{stars(r)}<br><time>{d}</time></div></header><p>{t}</p></article>'
        for n, s, r, d, t in REVIEWS)
    return f"""<section class="container sec" id="reviews">{sec_head("Отзывы")}
<div class="reviews"><div class="r-sum"><b>5.0</b><div style="margin-top:8px">{stars(5)}</div><p class="muted" style="margin-top:6px;font-size:13px">211 отзывов</p><div class="r-bars">{bars}</div>
<button class="btn btn--outline btn--block" type="button" style="margin-top:20px">Написать отзыв</button></div><div>{items}
<button class="btn btn--outline" type="button" style="margin-top:24px">Показать ещё</button></div></div></section>"""


def render():
    related = [BY_ID[i] for i in ("peach-77-milk", "peach-77-essence", "collagen-mask", "niacinamide-10", "rice-7", "pdrn-toner")]
    body = (f'<div class="container">{breadcrumbs([("Главная", "index.html"), ("Каталог", "catalog.html"), ("Сыворотки", "category.html"), ("Peach 70 Niacin Serum", None)])}'
            f'<div class="pdp" style="margin-top:22px">{_gallery()}{_buybox()}</div></div>' + _tabs() + _reviews() +
            f'<section class="container sec" data-carousel>{sec_head("С этим покупают", arrows=True)}{carousel(related)}</section>'
            f'<div class="sticky-buy" data-product="{P["id"]}"><div><small class="muted">Peach 70 Serum</small><br><b data-sticky-price>89 Br</b></div>'
            f'<button class="btn btn--primary" type="button" data-add="{P["id"]}">В корзину</button></div>')
    jsonld = {"@context": "https://schema.org", "@type": "Product", "name": "Anua Peach 70 Niacin Serum", "brand": {"@type": "Brand", "name": "Anua"},
              "image": "https://lovecosmetics.by/assets/img/p-serum-pink.webp", "sku": "ANUA-P70-30",
              "aggregateRating": {"@type": "AggregateRating", "ratingValue": "5.0", "reviewCount": "211"},
              "offers": {"@type": "AggregateOffer", "priceCurrency": "BYN", "lowPrice": "89", "highPrice": "169", "availability": "https://schema.org/InStock"}}
    return dict(title="Anua Peach 70 Niacin Serum", path="product/anua-peach-70-niacin-serum/", active="catalog", body=body, jsonld=jsonld,
                desc="Сыворотка Anua Peach 70 Niacin Serum с персиком и ниацинамидом — оригинал, доставка завтра.")
