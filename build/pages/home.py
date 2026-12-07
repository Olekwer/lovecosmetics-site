"""Home page — mirrors 05_soft_bento_v2_cards."""
from data import PRODUCTS, BY_ID, POSTS
from ui import img, icon, product_card, post_card, sec_head, trust_strip
from pages import home_blocks as blocks

PEACH_SVG = ('<svg viewBox="0 0 200 200" aria-hidden="true"><path d="M100 50c40-8 70 25 66 68-4 42-38 64-66 64s-62-22-66-64c-4-43 26-76 66-68z"/>'
             '<path d="M100 50c-4 30-2 90 0 132"/><path d="M100 50c4-18 18-30 40-30-6 18-20 28-40 30z"/><path d="M60 90c-4 14-2 30 6 42"/></svg>')
RICE_SVG = ('<svg viewBox="0 0 200 200" aria-hidden="true"><path d="M100 180V60"/><path d="M100 70c-20-10-26-30-20-48 18 6 26 26 20 48z"/>'
            '<path d="M100 100c-22-6-32-24-28-44 18 4 30 22 28 44z"/><path d="M100 130c-22-4-34-20-32-40 18 2 32 18 32 40z"/>'
            '<path d="M100 85c20-8 26-28 22-46-18 6-26 24-22 46z"/><path d="M100 115c22-6 32-24 28-44-18 4-30 22-28 44z"/>'
            '<path d="M100 145c22-4 34-20 32-40-18 2-32 18-32 40z"/></svg>')

BEST = ["niacinamide-10", "rice-7", "peach-77-milk", "peach-70-serum", "pdrn-toner", "peach-77-essence", "collagen-mask", "pdrn-cream"]
NEW = ["hyaluron-mask", "glow-pads", "enzyme-powder", "sun-cream", "foam-cleanser", "sugar-scrub", "rice-7", "peach-70-serum"]


def _bento():
    return f"""<section class="container" aria-label="Главное">
<div class="bento">
  <div class="b b-main">
    <span class="chip chip--ghost">✦ Korean skincare</span>
    <h1 class="h1">Сияние<br>кожи без<br>фильтров</h1>
    <p>Сыворотки, тонеры и маски из Кореи — подбираем уход под ваш тип кожи.</p>
    <a class="btn btn--light" href="catalog.html">Смотреть каталог {icon("arrow")}</a>
    <a class="b-main__disc" href="product.html">новинка<br>PDRN</a>
    {img("p-hero-serum-cut", "", 760, 760, "b-main__img", priority=True)}
  </div>
  <a class="b b-photo" href="article.html">
    {img("l-cleansing", "Девушка наносит пенку для умывания", 1050, 1400, priority=True)}
    <span class="glass"><span><b>Ритуал очищения</b>Энзимная пудра с рисом</span><span class="go">{icon("arrow-ur")}</span></span>
  </a>
  <div class="b b-promo">
    <p class="n">−20%</p>
    <p>на второе средство<br>из серии Anua Peach</p>
    <button class="code" type="button" data-copy="PEACH20" aria-label="Скопировать промокод PEACH20">PEACH20</button>
  </div>
  <a class="b b-mask" href="product.html">
    <span class="t">Маска недели</span>
    {img("p-mask-aqua", "Anua PDRN Hyaluronic Mask")}
  </a>
</div>
</section>"""


def _set(ids, name, hidden=False):
    cards = "".join(product_card(BY_ID[i], "unified") for i in ids)
    h = " hidden" if hidden else ""
    return (f'<div class="shelf" data-carousel{h}>'
            f'<div class="carousel shelf__track" tabindex="0" aria-label="{name}">{cards}</div>'
            f'<div class="shelf__bar"><div class="progress" aria-hidden="true"><i></i></div>'
            f'<div class="arrows"><button type="button" data-prev aria-label="Назад">{icon("arrow-l")}</button>'
            f'<button type="button" class="on" data-next aria-label="Вперёд">{icon("arrow")}</button></div></div></div>')


def _products():
    return f"""<section class="container sec" aria-labelledby="best-title">
{sec_head('<span id="best-title">Бестселлеры</span> <span class="alt">недели</span>', more=("Смотреть все", "catalog.html"))}
{_set(BEST, "Бестселлеры")}
</section>"""


def _triptych():
    return f"""<section class="container sec" aria-label="Категории">
<h2 class="visually-hidden">Категории</h2>
<div class="tri">
  <a class="tt" href="category.html">{img("l-cleansing", "Уход за лицом", 1050, 1400)}<span class="v" aria-hidden="true">лицо</span><span class="btn btn--white">Уход за лицом</span></a>
  <a class="tt tt--blush" href="category.html">{img("p-mask-peach", "Маски")}<span class="v" aria-hidden="true">маски</span><span class="btn btn--white">Все маски</span></a>
  <a class="tt" href="category.html">{img("l-body", "Уход за телом", 1050, 1400)}<span class="v" aria-hidden="true">тело</span><span class="btn btn--white">Уход за телом</span></a>
</div>
</section>"""


def _ingredients():
    return f"""<section class="container sec">
<div class="ingr">
  <div class="tx">
    <h2 class="h2">Честные <span class="hl">ингредиенты</span> из Кореи</h2>
    <p>Персик, рис, керамиды и PDRN — каждый компонент работает на здоровье кожи. Мы рассказываем, что внутри, без сложных слов.</p>
    <a class="btn btn--outline" href="article.html">Все ингредиенты</a>
  </div>
  <a class="icard" href="search.html?q=персик">{PEACH_SVG}<b>Персик</b><span>Ниацин и экстракт персика выравнивают тон и дарят мягкое сияние</span></a>
  <a class="icard" href="search.html?q=рис">{RICE_SVG}<b>Рис</b><span>Ферментированный рис и керамиды укрепляют защитный барьер</span></a>
</div>
</section>"""


def _blog():
    return f"""<section class="container sec">
{sec_head("Журнал о&nbsp;уходе", more=("Все статьи", "blog.html"))}
<div class="posts">{"".join(post_card(p) for p in POSTS[:3])}</div>
</section>"""


def render():
    body = (_bento() + blocks.categories() + _products() + blocks.brands_strip() + blocks.deal_of_day() + blocks.new_arrivals() + blocks.promos()
            + _triptych() + _ingredients() + _blog() + f'<section class="container sec" aria-label="Преимущества">{trust_strip()}</section>')
    jsonld = {"@context": "https://schema.org", "@type": "OnlineStore", "name": "LoveCosmetics", "url": "https://lovecosmetics.by",
              "potentialAction": {"@type": "SearchAction", "target": "https://lovecosmetics.by/?s={q}", "query-input": "required name=q"}}
    return dict(title="Корейская косметика — оригинал с доставкой", path="", active="index", body=body, jsonld=jsonld,
                desc="Оригинальная корейская косметика: сыворотки, тонеры, маски Anua, Medicube, COSRX. Бесплатная доставка от 100 Br.")
