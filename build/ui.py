"""Reusable markup components (each maps 1:1 to a future Elementor widget)."""
from html import escape as e
from data import IMG, CAT_NAMES

# ── icons ──────────────────────────────────────────────────────────────
ICONS = {
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
    "heart": '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "bag": '<path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h10"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrow-l": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    "arrow-ur": '<path d="M7 17 17 7M8 7h9v9"/>',
    "truck": '<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
    "gift": '<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 12h18M12 8S10 3 7.5 4 9 8 12 8zm0 0s2-5 4.5-4S15 8 12 8z"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "leaf": '<path d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15z"/><path d="M5 19 14 10"/>',
    "box": '<path d="M3 7 12 3l9 4-9 4z"/><path d="M3 7v10l9 4 9-4V7M12 11v10"/>',
    "pin": '<path d="M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "card": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "orders": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
    "home": '<path d="M4 11 12 4l8 7v9H4z"/><path d="M10 20v-5h4v5"/>',
    "logout": '<path d="M15 4h4v16h-4M10 8l-4 4 4 4M6 12h10"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    "chat": '<path d="M4 5h16v11H8l-4 4z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "drop": '<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/>',
    "filter": '<path d="M4 6h16M7 12h10M10 18h4"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "check": '<path d="m5 12 5 5 9-10"/>',
}


ICONS_STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/></svg>'


def icon(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def logo():
    return ('<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="none" stroke="currentColor" stroke-width="1.2"/>'
            '<text x="20" y="25.5" text-anchor="middle" font-family="Unbounded" font-size="14" font-style="italic" fill="currentColor">Lc</text></svg>')


def img(name, alt="", w=800, h=800, cls="", lazy=True, priority=False):
    attrs = f' class="{cls}"' if cls else ""
    loading = ' fetchpriority="high"' if priority else (' loading="lazy" decoding="async"' if lazy else "")
    return f'<img src="{IMG}{name}.webp" alt="{e(alt)}" width="{w}" height="{h}"{attrs}{loading}>'


def stars(rating):
    full = round(rating)
    s = "".join(f'<svg viewBox="0 0 24 24"{"" if i < full else " class=\"off\""}>{ICONS["star"]}</svg>' for i in range(5))
    return f'<span class="stars" role="img" aria-label="Рейтинг {rating} из 5">{s}</span>'


def money(n):
    return f"{n} Br"


# ── navigation helpers ─────────────────────────────────────────────────
def breadcrumbs(items):
    """items: [(label, href|None)] — last is current page. Emits BreadcrumbList microdata."""
    lis = []
    for i, (label, href) in enumerate(items, 1):
        inner = (f'<a itemprop="item" href="{href}"><span itemprop="name">{e(label)}</span></a>' if href
                 else f'<span itemprop="name" aria-current="page">{e(label)}</span>')
        lis.append(f'<li itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">{inner}<meta itemprop="position" content="{i}"></li>')
    return f'<nav class="crumbs" aria-label="Хлебные крошки"><ol itemscope itemtype="https://schema.org/BreadcrumbList">{"".join(lis)}</ol></nav>'


def page_head(title, crumbs, lead="", band=False):
    cls = "page-head page-head--band" if band else "page-head"
    p = f"<p>{lead}</p>" if lead else ""
    return f'<div class="container">{breadcrumbs(crumbs)}<header class="{cls}"><h1 class="h1">{title}</h1>{p}</header></div>'


def sec_head(title, more=None, arrows=False, tag="h2"):
    right = ""
    if more:
        right = f'<a class="more" href="{more[1]}">{more[0]}</a>'
    if arrows:
        right = (f'<div class="arrows"><button type="button" data-prev aria-label="Назад">{icon("arrow-l")}</button>'
                 f'<button type="button" class="on" data-next aria-label="Вперёд">{icon("arrow")}</button></div>')
    return f'<div class="sec-head"><{tag} class="h2">{title}</{tag}>{right}</div>'


# ── product card ───────────────────────────────────────────────────────
def _wish(p):
    return (f'<button class="pc__wish" type="button" data-wish="{p["id"]}" aria-pressed="false" aria-label="В избранное">'
            f'<svg viewBox="0 0 24 24">{ICONS["heart"]}</svg></button>')


def _price(p):
    frm = "<small>от</small>" if p.get("from_price") or p.get("variants") else ""
    old = f'<s>{money(p["old"])}</s>' if p.get("old") else ""
    return f'<p class="pc__price" data-price>{frm}{money(p["price"])}{old}</p>'


def _title(p, h="h3"):
    return f'<{h} class="pc__title"><a class="pc__link" href="product.html">{e(p["name"])}</a></{h}>'


def _tag(p):
    t = p.get("tag")
    return f'<span class="tag tag--{t[0]}">{t[1]}</span>' if t else ""


def _variants(p):
    if p.get("variants"):
        btns = "".join(
            f'<button type="button" aria-pressed="{str(v["price"] == p["price"]).lower()}" data-name="{v["label"]}" data-price="{v["price"]}"'
            f'{" disabled" if v.get("na") else ""}>{v["label"]}</button>' for v in p["variants"])
        return f'<p class="vol-label">Объём</p><div class="vol" data-choice role="group" aria-label="Объём">{btns}</div>'
    if p.get("swatches"):
        btns = "".join(
            f'<button type="button" style="background:{c}" aria-pressed="{str(i == 0).lower()}" data-name="{n}" aria-label="{n}"></button>'
            for i, (c, n) in enumerate(p["swatches"]))
        return f'<p class="vol-label">Вид</p><div class="sw" data-choice role="group" aria-label="Вид">{btns}<b>{p["swatches"][0][1]}</b></div>'
    return ""


def _media(p, extra=""):
    return f'<div class="pc__media">{img(p["img"], p["name"])}{extra}</div>'


def _card_simple(p):
    return (_media(p) + _wish(p) +
            f'<div class="pc__info">{_tag(p)}{_title(p)}{_price(p)}'
            f'<div class="pc__actions"><button class="btn-p" type="button" data-add="{p["id"]}">В корзину</button></div></div>')


def _card_variable(p):
    return (_media(p) + _wish(p) +
            f'<div class="pc__info">{_variants(p)}<div class="pc__row">{_title(p)}{_price(p)}</div>'
            f'<div class="pc__actions"><a class="btn-o" href="product.html">Выбрать вариант</a></div></div>')


def _card_sale(p):
    pct = round((1 - p["price"] / p["old"]) * 100)
    return (_media(p, f'<span class="pc__badge">−{pct}%</span>') + _wish(p) +
            f'<div class="pc__info">{_price(p)}{_title(p)}<p class="pc__desc">{e(p["desc"])}</p>'
            f'<div class="pc__actions pc__actions--two"><button class="btn-s" type="button" data-add="{p["id"]}">В корзину</button>'
            f'<button class="btn-p" type="button" data-add="{p["id"]}" data-buy-now>Купить в 1 клик</button></div></div>')


def _card_featured(p):
    return (_media(p) + f'<span class="pc__ribbon">{p.get("ribbon", "Новинка")}</span>' +
            f'<div class="pc__info">{_title(p)}<p class="pc__desc">{e(p["desc"])}</p>{_price(p)}'
            f'<div class="pc__actions"><button class="btn-p" type="button" data-add="{p["id"]}">Купить</button></div></div>')


def _card_minimal(p):
    cnt = f'<span class="pc__cnt">{p["count"]}</span>' if p.get("count") else ""
    return (_media(p, '<a class="pc__quick" href="product.html">+ Быстрый просмотр</a>') + _wish(p) +
            f'<div class="pc__info">{_title(p)}<div class="pc__row">{_price(p)}{cnt}</div></div>')


def _card_oos(p):
    return (_media(p, '<span class="pc__stock">Нет в наличии</span>') + _wish(p) +
            f'<div class="pc__info">{_tag(p)}{_title(p)}{_price(p)}'
            f'<div class="pc__actions"><a class="btn-d" href="product.html">Сообщить о поступлении</a></div></div>')


def _badges(p):
    out = []
    if p.get("old"):
        out.append(f'<span class="tag tag--sale">−{round((1 - p["price"] / p["old"]) * 100)}%</span>')
    t = p.get("tag")
    if t and p["kind"] != "oos":
        out.append(f'<span class="tag tag--{t[0]}">{t[1]}</span>')
    if p["kind"] == "oos":
        out.append('<span class="tag tag--oos">Нет в наличии</span>')
    return f'<div class="pc__badges">{"".join(out)}</div>' if out else ""


def _meta(p):
    return (f'<div class="pc__meta"><span class="pc__star">{ICONS_STAR}</span><b>{p["rating"]}</b>'
            f'<span class="pc__cnt-r">({p["reviews"]} отзывов)</span></div>')


def _taxonomy(p):
    """Category + brand as real links (sit above the card's stretched link)."""
    cat = CAT_NAMES.get(p["cat"], "")
    return (f'<p class="pc__tax"><a class="pc__cat" href="category.html">{e(cat)}</a>'
            f'<span aria-hidden="true">·</span><a class="pc__brandlink" href="brand.html">{e(p["brand"])}</a></p>')


def _price_html(price, old):
    if old:
        return (f'<span class="visually-hidden">Цена по акции: </span>{money(price)}'
                f'<s><span class="visually-hidden">Старая цена: </span>{money(old)}</s>')
    return money(price)


def _price_block(p):
    sale = " pc__price--sale" if p.get("old") else ""
    save = f'Выгода {money(p["old"] - p["price"])}' if p.get("old") else ""
    return (f'<div class="pc__prices"><p class="pc__price{sale}" data-price-out>{_price_html(p["price"], p.get("old"))}</p>'
            f'<p class="pc__save" data-save-out{"" if save else " hidden"}>{save}</p></div>')


def _chip(v):
    attrs = [f'aria-pressed="{str(v["default"]).lower()}"', f'data-name="{v["label"]}"', f'data-price="{v["price"]}"']
    if v["old"]:
        attrs.append(f'data-old="{v["old"]}"')
    if v["na"]:
        attrs += ["disabled", 'title="Нет в наличии"']
    return f'<button type="button" {" ".join(attrs)}>{v["label"]}</button>'


def _volume_chips(p):
    vs = p.get("variants")
    if not vs:
        return '<div class="pc__vol pc__vol--empty"></div>'
    return f'<div class="pc__vol" data-choice role="group" aria-label="Объём">{"".join(_chip(v) for v in vs)}</div>'


def _card_unified(p):
    oos = p["kind"] == "oos"
    quick = ("" if oos else
             f'<button class="pc__quickadd" type="button" data-add="{p["id"]}" data-quiet>Быстро добавить</button>')
    action = (f'<a class="pc__add pc__add--notify" href="product.html" aria-label="Сообщить о поступлении">{icon("bell")}</a>' if oos else
              f'<button class="pc__add" type="button" data-add="{p["id"]}" data-quiet aria-label="Добавить {e(p["name"])} в корзину">'
              f'{icon("bag")}<span class="pc__ok" aria-hidden="true">{icon("check")}</span></button>')
    short = dict(p, name=p["name"].removeprefix(p["brand"] + " "))
    return (f'<div class="pc__media">{img(p["img"], p["name"])}{_badges(p)}{quick}</div>' + _wish(p) +
            f'<div class="pc__info">{_taxonomy(p)}{_title(short)}'
            f'<p class="pc__need">{e(p.get("need", ""))}</p>{_meta(p)}{_volume_chips(p)}'
            f'<div class="pc__foot">{_price_block(p)}{action}</div></div>')


CARD_RENDERERS = {
    "unified": ("pc--u", _card_unified),
    "simple": ("pc--a", _card_simple),
    "variable": ("pc--b", _card_variable),
    "sale": ("pc--c", _card_sale),
    "featured": ("pc--d", _card_featured),
    "minimal": ("pc--e", _card_minimal),
    "oos": ("pc--a pc--oos", _card_oos),
}


def product_card(p, kind=None, tag="article"):
    """Single reusable product card. `kind` overrides the product's own display type."""
    mod, render = CARD_RENDERERS.get(kind or p["kind"], CARD_RENDERERS["simple"])
    if kind == "unified" and p["kind"] == "oos":
        mod += " pc--oos"
    return (f'<{tag} class="pc {mod}" data-product="{p["id"]}">'
            f'{render(p)}</{tag}>')


def product_grid(products, cols=4, kind="unified"):
    cls = "p-grid" + (" p-grid--3" if cols == 3 else "")
    return f'<div class="{cls}">{"".join(product_card(p, kind) for p in products)}</div>'


def carousel(products, kind="unified"):
    items = "".join(product_card(p, kind) for p in products)
    return f'<div class="carousel" tabindex="0" aria-label="Товары">{items}</div><div class="progress" aria-hidden="true"><i></i></div>'


def post_card(p, h="h3"):
    return (f'<article class="post"><a href="{p["slug"]}.html"><div class="post__img">{img(p["img"], p["title"], 1400, 788)}</div>'
            f'<p class="post__meta">{p["cat"]} · {p["date"]} · {p["read"]}</p><{h}>{e(p["title"])}</{h}><p>{e(p["lead"])}</p></a></article>')


def trust_strip():
    items = [("truck", "Доставка 1–2 дня", "Бесплатно от 100 Br"), ("shield", "100% оригинал", "Прямые поставки из Кореи"),
             ("gift", "Подарок к заказу", "Миниатюры и пробники"), ("chat", "Подбор ухода", "Консультация косметолога")]
    return '<ul class="trust">' + "".join(f'<li><div>{icon(i)}<p><b>{t}</b>{s}</p></div></li>' for i, t, s in items) + "</ul>"
