"""Home page commerce blocks: categories, deal of the day, new arrivals, promos, brands strip."""
from data import BY_ID, BRANDS
from ui import img, icon, product_card, sec_head

# (label, image, tint, count) — WooCommerce: product_cat thumbnails + term counts
CATEGORY_TILES = [
    ("Очищение", "p-cleanser", "#F6E6E4", 18), ("Тонеры", "p-toner-pink", "#F3DCDD", 24),
    ("Сыворотки", "p-serum-pink", "#F8ECE6", 36), ("Кремы", "p-cream-tube", "#EAF0EA", 21),
    ("SPF", "p-sunscreen", "#FBF0DC", 12), ("Маски", "p-mask-peach", "#F9E3DA", 29),
    ("Тело", "p-scrub-jar", "#F1E5DB", 15), ("Наборы", "p-giftset", "#F3D3D4", 9),
]

NEW_IDS = ["hyaluron-mask", "glow-pads", "enzyme-powder", "sun-cream", "foam-cleanser", "sugar-scrub"]

DEAL = dict(id="pdrn-toner", price=60, old=80, sold=68, left=14)

PROMOS = [
    dict(cls="promo--marsala", eyebrow="до 31 декабря", title="−20% на серию Peach", text="На второе средство линейки Anua Peach",
         code="PEACH20", img="p-hero-serum-cut", href="sale.html"),
    dict(cls="promo--white", eyebrow="каждую пятницу", title="1+1 на тканевые маски", text="Вторая маска — в подарок, можно разные",
         code=None, img="p-mask-aqua", href="category.html"),
    dict(cls="promo--rose", eyebrow="при заказе от 80 Br", title="Мини-набор в подарок", text="4 миниатюры для знакомства с брендами",
         code=None, img="p-giftset", href="sale.html"),
]


def categories():
    tiles = "".join(
        f'<li><a class="cat-tile" href="category.html"><span class="cat-tile__img" style="--tint:{tint}">{img(src, "", 400, 400)}</span>'
        f'<span class="cat-tile__name">{name}</span><span class="cat-tile__cnt">{cnt} товаров</span></a></li>'
        for name, src, tint, cnt in CATEGORY_TILES)
    return f"""<section class="container sec sec--tight" aria-labelledby="cats-title">
{sec_head('<span id="cats-title">Категории</span>', more=("Весь каталог", "catalog.html"))}
<ul class="cat-row">{tiles}</ul>
</section>"""


def deal_of_day():
    p = BY_ID[DEAL["id"]]
    pct = round((1 - DEAL["price"] / DEAL["old"]) * 100)
    units = "".join(f'<span class="cd__u"><b data-cd="{k}">00</b><small>{t}</small></span>' for k, t in (("h", "часов"), ("m", "минут"), ("s", "секунд")))
    return f"""<section class="container sec" aria-labelledby="deal-title">
<div class="deal" data-product="{p["id"]}">
  <div class="deal__info">
    <span class="chip chip--ghost">⚡ Акция дня</span>
    <h2 class="deal__title" id="deal-title">{p["name"]}</h2>
    <p class="deal__text">{p["desc"]}</p>
    <div class="deal__price"><b>{DEAL["price"]} Br</b><s>{DEAL["old"]} Br</s></div>
    <div class="cd" data-countdown role="timer" aria-label="До конца акции">{units}</div>
    <div class="deal__stock"><div class="deal__bar"><i style="width:{DEAL["sold"]}%"></i></div><p>Продано {DEAL["sold"]}% · осталось {DEAL["left"]} шт.</p></div>
    <div class="deal__cta"><button class="btn btn--light" type="button" data-add="{p["id"]}">В корзину {icon("bag")}</button><a class="deal__more" href="product.html">Подробнее</a></div>
  </div>
  <a class="deal__media" href="product.html" aria-label="{p["name"]}">
    <span class="deal__disc">−{pct}%</span>{img(p["img"], p["name"], 800, 800)}
  </a>
</div>
</section>"""


def new_arrivals():
    cards = "".join(product_card(BY_ID[i], "unified") for i in NEW_IDS)
    return f"""<section class="container sec" aria-labelledby="new-title">
<div class="news">
  <div class="news__intro">
    <p class="news__eyebrow">Декабрь 2026</p>
    <h2 class="h2" id="new-title">Новинки</h2>
    <p>Только что приехали из Сеула: PDRN-маски, пэды и зимний SPF. Пробуйте первыми.</p>
    <a class="btn btn--light" href="category.html">Все новинки {icon("arrow")}</a>
  </div>
  <div class="shelf" data-carousel>
    <div class="carousel shelf__track news__track" tabindex="0" aria-label="Новинки">{cards}</div>
    <div class="shelf__bar"><div class="progress" aria-hidden="true"><i></i></div>
      <div class="arrows"><button type="button" data-prev aria-label="Назад">{icon("arrow-l")}</button><button type="button" class="on" data-next aria-label="Вперёд">{icon("arrow")}</button></div></div>
  </div>
</div>
</section>"""


def promos():
    def tile(x):
        code = (f'<button class="code" type="button" data-copy="{x["code"]}" aria-label="Скопировать промокод {x["code"]}">{x["code"]}</button>'
                if x["code"] else f'<a class="promo__link" href="{x["href"]}">Подробнее {icon("arrow")}</a>')
        return (f'<article class="promo {x["cls"]}"><p class="promo__eyebrow">{x["eyebrow"]}</p><h3 class="promo__title">{x["title"]}</h3>'
                f'<p class="promo__text">{x["text"]}</p>{code}{img(x["img"], "", 400, 400, "promo__img")}</article>')
    return f"""<section class="container sec" aria-labelledby="promo-title">
{sec_head('<span id="promo-title">Акции</span>', more=("Все акции", "sale.html"))}
<div class="promos">{"".join(tile(x) for x in PROMOS)}</div>
</section>"""


# brand → (packshot, tint) for the index preview; WooCommerce: pa_brand term thumbnail
BRAND_LOOK = {
    "Anua": ("p-serum-pink", "#F6E1E1"), "Beauty of Joseon": ("p-sunscreen", "#FBF0DC"), "COSRX": ("p-cleanser", "#F4E4E6"),
    "Medicube": ("p-toner-pink", "#F3DCDD"), "Mixsoon": ("p-scrub-jar", "#F1E5DB"), "Round Lab": ("p-powder", "#EEF0EC"),
    "Skin1004": ("p-serum-clear", "#F5EEE6"), "Torriden": ("p-mask-aqua", "#E6F1F1"), "Dr.Jart+": ("p-cream-tube", "#EAF0EA"),
    "Isntree": ("p-essence-peach", "#F9E8DF"), "Laneige": ("p-mask-peach", "#F9E3DA"), "Numbuzin": ("p-serum-red", "#F6E0DF"),
}


def brands_strip():
    def items(dup=False):
        extra = ' tabindex="-1"' if dup else ""   # duplicate copy: clickable with mouse, skipped by keyboard/screen readers
        return "".join(f'<li><a href="brand.html"{extra}>{b}</a></li>' for b, _, _ in BRANDS)
    return f"""<section class="container sec" aria-labelledby="brands-title">
<div class="brands-band">
  <div class="brands-band__head"><h2 id="brands-title">Только оригинальные бренды</h2><a class="more" href="brands.html">Все бренды</a></div>
  <div class="marquee"><ul class="marquee__track">{items()}</ul><ul class="marquee__track" aria-hidden="true">{items(True)}</ul></div>
</div>
</section>"""
