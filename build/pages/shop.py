"""Archive-type pages: catalog, category, brand, brands, search, sale, wishlist."""
from data import PRODUCTS, CATEGORIES, BRANDS, BY_ID
from ui import img, icon, page_head, breadcrumbs, product_grid, product_card, sec_head, trust_strip

SORTS = ["По популярности", "Сначала новые", "Сначала дешевле", "Сначала дороже", "По рейтингу"]


def _check(name, label, count, checked=False):
    return (f'<label class="check"><input type="checkbox" name="{name}"{" checked" if checked else ""}>'
            f'<span>{label}</span><span class="c">{count}</span></label>')


def filters(active_cat=None, active_brand=None):
    cats = "".join(_check("cat", s["name"], 6 + i * 3, s["slug"] == active_cat)
                   for i, s in enumerate(CATEGORIES[0]["children"]))
    brands = "".join(_check("brand", b, n, b == active_brand) for b, _, n in BRANDS[:7])
    need = "".join(_check("need", n, c) for n, c in [("Увлажнение", 42), ("Сияние", 28), ("Постакне", 19), ("Барьер", 24), ("Поры", 15)])
    skin = "".join(_check("skin", n, c) for n, c in [("Сухая", 31), ("Жирная", 27), ("Комбинированная", 33), ("Чувствительная", 22)])
    return f"""<aside class="filters" id="filters" aria-label="Фильтры">
<form action="catalog.html" method="get">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px"><h2>Фильтры</h2>
    <button class="icon-btn f-toggle" type="button" data-filters-toggle aria-label="Закрыть фильтры">{icon("close")}</button></div>
  <details class="f-group" open><summary>Категория</summary><div class="opts">{cats}</div></details>
  <details class="f-group" open><summary>Цена, Br</summary><div class="price-range">
    <label class="visually-hidden" for="pmin">от</label><input class="input" id="pmin" name="min_price" inputmode="numeric" placeholder="от 15">
    <label class="visually-hidden" for="pmax">до</label><input class="input" id="pmax" name="max_price" inputmode="numeric" placeholder="до 160"></div></details>
  <details class="f-group" open><summary>Бренд</summary><div class="opts">{brands}</div></details>
  <details class="f-group"><summary>Задача</summary><div class="opts">{need}</div></details>
  <details class="f-group"><summary>Тип кожи</summary><div class="opts">{skin}</div></details>
  <details class="f-group"><summary>Наличие</summary><div class="opts">{_check("stock", "В наличии", 112, True)}{_check("sale", "Со скидкой", 18)}</div></details>
  <button class="btn btn--primary btn--block" type="submit" style="margin-top:8px">Показать 124 товара</button>
  <button class="btn btn--outline btn--block" type="reset" style="margin-top:8px">Сбросить</button>
</form>
</aside>"""


def toolbar(found, chips=()):
    opts = "".join(f"<option>{s}</option>" for s in SORTS)
    active = "".join(f'<button class="chip" type="button">{c} ✕</button>' for c in chips)
    return f"""<div class="toolbar">
  <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">
    <button class="btn btn--outline f-toggle" type="button" data-filters-toggle aria-controls="filters">{icon("filter")} Фильтры</button>
    <span class="found">Найдено {found} товаров</span><div class="active-filters">{active}</div></div>
  <label><span class="visually-hidden">Сортировка</span><select class="select" name="orderby">{opts}</select></label>
</div>"""


def pagination():
    return ('<nav class="pagination" aria-label="Страницы"><span aria-current="page">1</span><a href="#">2</a><a href="#">3</a>'
            f'<a href="#" aria-label="Следующая страница">{icon("arrow")}</a></nav>')


def _listing(products, chips=(), active_cat=None, active_brand=None, found=124):
    return (f'<div class="shop">{filters(active_cat, active_brand)}<div>{toolbar(found, chips)}'
            f'{product_grid(products, cols=3)}{pagination()}</div></div>')


def _uniform(products):
    """Catalog grids use the unified card states (no decorative D/E variants)."""
    m = {"featured": "simple", "minimal": "simple"}
    return [dict(p, kind=m.get(p["kind"], p["kind"])) for p in products]


def catalog():
    cats = "".join(f'<a class="chip{" is-active" if i == 0 else ""}" href="category.html">{n}</a>'
                   for i, n in enumerate(["Все", "Очищение", "Тонеры", "Сыворотки", "Кремы", "SPF", "Маски", "Тело"]))
    body = (page_head("Каталог", [("Главная", "index.html"), ("Каталог", None)],
                      "Оригинальная корейская косметика: 124 средства от 12 брендов.") +
            f'<div class="container"><nav class="cats" aria-label="Категории">{cats}</nav>{_listing(_uniform(PRODUCTS[:12]))}</div>')
    return dict(title="Каталог корейской косметики", path="catalog/", active="catalog", body=body,
                desc="Каталог оригинальной корейской косметики: фильтры по бренду, задаче и типу кожи.")


def category():
    subs = "".join(f'<a class="subcat" href="category.html">{img(s["img"], "", 180, 180)}{s["name"]}<small>{8 + i * 4} товаров</small></a>'
                   for i, s in enumerate(CATEGORIES[0]["children"]))
    products = _uniform([p for p in PRODUCTS if p["cat"] in ("serums", "toners", "creams", "cleansing", "spf")])
    seo = """<section class="cat-seo prose"><h2>Как выбрать уход для лица</h2>
<p>Базовая корейская рутина — это очищение, тонер, сыворотка, крем и SPF днём. Начните с задачи кожи: для сияния подойдут ниацинамид и экстракт персика, для барьера — керамиды и рис, для восстановления — PDRN.</p>
<p>Не уверены? Напишите нам в Telegram — косметолог подберёт уход бесплатно.</p></section>"""
    body = (page_head("Уход за лицом", [("Главная", "index.html"), ("Каталог", "catalog.html"), ("Лицо", None)],
                      "Очищение, тонеры, сыворотки, кремы и SPF — всё для ежедневного ухода.", band=True) +
            f'<div class="container" style="margin-top:28px"><nav class="subcats" aria-label="Подкатегории">{subs}</nav>'
            f'{_listing(products, chips=("Лицо",), active_cat=None, found=len(products))}{seo}</div>')
    return dict(title="Уход за лицом", path="product-category/face/", active="catalog", body=body,
                desc="Корейский уход за лицом: очищение, тонеры, сыворотки, кремы и SPF.")


def brand():
    products = _uniform([p for p in PRODUCTS if p["brand"] == "Anua"])
    hero = f"""<div class="container">{breadcrumbs([("Главная", "index.html"), ("Бренды", "brands.html"), ("Anua", None)])}
<section class="brand-hero" style="margin-top:14px">
  <div class="b b-main"><span class="chip chip--ghost">✦ Корея · с 2019</span><h1 class="h1">Anua</h1>
    <p>Бренд, который сделал хауттюйнию и персик звёздами корейского ухода. Мягкие формулы для чувствительной кожи и видимый результат.</p>
    <a class="btn btn--light" href="#products">48 средств {icon("arrow")}</a>{img("p-serum-pink", "", 800, 800, "b-main__img")}</div>
  <div class="b b-photo">{img("l-texture", "Текстуры средств Anua", 1400, 788)}<span class="glass"><span><b>Серия Peach 70</b>Ниацинамид + персик</span><span class="go">{icon("arrow-ur")}</span></span></div>
</section></div>"""
    body = hero + f'<div class="container sec" id="products">{sec_head("Средства Anua")}{_listing(products, chips=("Anua",), active_brand="Anua", found=48)}</div>'
    return dict(title="Anua — корейская косметика", path="brand/anua/", active="brands", body=body,
                desc="Оригинальная косметика Anua: сыворотки Peach 70, тонер Heartleaf, маски PDRN.")


def brands():
    letters = sorted({b[0][0].upper() for b in BRANDS})
    az = "".join(f'<a href="#l-{l}">{l}</a>' for l in letters)
    cards = "".join(f'<a class="brand-card" id="l-{b[0][0].upper()}" href="brand.html"><b>{b[0]}</b><span>{b[1]}</span><small>{b[2]} товаров →</small></a>' for b in BRANDS)
    body = (page_head("Бренды", [("Главная", "index.html"), ("Бренды", None)], "Работаем напрямую с дистрибьюторами — только оригинальная продукция.") +
            f'<div class="container"><nav class="az" aria-label="Алфавитный указатель">{az}</nav><div class="brand-grid">{cards}</div></div>')
    return dict(title="Бренды корейской косметики", path="brands/", active="brands", body=body,
                desc="Все бренды LoveCosmetics: Anua, Medicube, COSRX, Beauty of Joseon, Round Lab и другие.")


def search():
    q = "сыворотка"
    res = _uniform([p for p in PRODUCTS if p["cat"] == "serums"] + [BY_ID["pdrn-toner"]])
    head = page_head(f"Результаты: «{q}»", [("Главная", "index.html"), ("Поиск", None)], f"Нашли {len(res)} товара и 2 статьи.")
    form = f"""<form class="container" role="search" action="search.html" style="display:flex;gap:10px;margin-bottom:26px">
<label class="visually-hidden" for="sq">Поиск</label><input class="input" id="sq" name="q" type="search" value="{q}"><button class="btn btn--primary" type="submit">Найти</button></form>"""
    tabs = f"""<div class="container tabs">
<div role="tablist" aria-label="Результаты"><button role="tab" id="t-p" aria-controls="p-p" aria-selected="true">Товары · {len(res)}</button><button role="tab" id="t-a" aria-controls="p-a" aria-selected="false" tabindex="-1">Статьи · 2</button></div>
<div role="tabpanel" id="p-p" aria-labelledby="t-p">{product_grid(res)}</div>
<div role="tabpanel" id="p-a" aria-labelledby="t-a" hidden><div class="posts">{_search_posts()}</div></div>
</div>"""
    empty = f"""<section class="container sec"><div class="empty-state" aria-label="Пример пустого результата">{icon("search")}
<h2 class="h2">Ничего не нашли по «хауттюйния 99»</h2><p>Проверьте написание или посмотрите популярные запросы.</p>
<div class="search-hints" style="justify-content:center"><a class="chip" href="#">PDRN</a><a class="chip" href="#">ниацинамид</a><a class="chip" href="#">SPF</a></div></div></section>"""
    return dict(title=f"Поиск: {q}", path="?s=serum", active="", body=head + form + tabs + empty, noindex=True,
                desc="Результаты поиска по каталогу LoveCosmetics.")


def _search_posts():
    from data import POSTS
    from ui import post_card
    return "".join(post_card(p) for p in POSTS[:2])


def sale():
    sale_items = [dict(p, kind="sale") for p in PRODUCTS if p.get("old")]
    sale_items += [dict(BY_ID[i], old=BY_ID[i]["price"] + 12, kind="sale") for i in ("niacinamide-10", "rice-7", "enzyme-powder", "sun-cream")]
    promos = f"""<div class="container"><div class="bento" style="grid-template-rows:280px">
  <div class="b b-main" style="grid-row:auto"><span class="chip chip--ghost">до 31 декабря</span><h2 class="h1" style="font-size:clamp(36px,4vw,54px)">Зимняя<br>распродажа</h2>
    <p>Скидки до 30% на хиты Anua, Medicube и COSRX.</p></div>
  <div class="b b-promo"><p class="n">−20%</p><p>на второе средство<br>серии Anua Peach</p><button class="code" type="button" data-copy="PEACH20">PEACH20</button></div>
  <div class="b b-promo" style="background:#fff"><p class="n" style="font-size:64px">1+1</p><p>на тканевые маски —<br>вторая в подарок</p><a class="code" href="category.html">Все маски</a></div>
</div></div>"""
    body = (page_head("Акции", [("Главная", "index.html"), ("Акции", None)], "Действующие скидки и промокоды. Обновляем каждую неделю.") +
            promos + f'<section class="container sec">{sec_head("Товары со скидкой")}{product_grid(sale_items)}</section>')
    return dict(title="Акции и скидки", path="sale/", active="sale", body=body,
                desc="Акции LoveCosmetics: скидки до 30%, промокоды и подарки.")


def wishlist():
    items = [dict(p, kind="simple" if p["kind"] in ("featured", "minimal") else p["kind"]) for p in PRODUCTS[:8]]
    cards = "".join(product_card(p, "unified") for p in items)
    body = (page_head("Избранное", [("Главная", "index.html"), ("Избранное", None)], "Нажмите ♡ на карточке товара, чтобы сохранить его здесь.") +
            f"""<div class="container" data-wishlist-page>
<div class="empty-state" data-wish-empty>{icon("heart")}<h2 class="h2">Пока ничего нет</h2><p>Сохраняйте понравившиеся средства — они будут ждать вас здесь.</p><a class="btn btn--primary" href="catalog.html">Перейти в каталог</a></div>
<div class="p-grid">{cards}</div></div>""")
    return dict(title="Избранное", path="wishlist/", active="", body=body, noindex=True, desc="Ваши избранные товары.")
