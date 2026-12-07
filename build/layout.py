"""Global site chrome: <head>, announcement, header, drawers (menu, mini-cart), footer."""
import json
from html import escape as e
from data import NAV, CATEGORIES
from ui import icon, logo

SITE = "https://lovecosmetics.by"
CSS = ["tokens", "base", "layout", "components", "cards", "pages"]


def head(title, desc, path, jsonld=None, noindex=False):
    links = "".join(f'<link rel="stylesheet" href="assets/css/{c}.css">' for c in CSS)
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ""
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} — LoveCosmetics</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}/{path}">
{robots}
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE}/assets/img/l-cleansing.webp">
<meta name="theme-color" content="#FBF4F2">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@300;400;500&family=Manrope:wght@400;500;600&display=swap" rel="stylesheet">
{links}
{ld}
</head>"""


def header(active):
    items = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if key == active else ""}>{label}</a></li>' for key, label, href in NAV)
    return f"""<a class="skip-link" href="#main">Перейти к содержимому</a>
<div class="ann">Бесплатная доставка от 100 Br · Подарок к каждому заказу</div>
<header class="site-header">
  <div class="container">
    <button class="icon-btn burger" type="button" data-open="menu" aria-label="Меню" aria-controls="menu">{icon("menu")}</button>
    <a class="brand" href="index.html" aria-label="LoveCosmetics — на главную">{logo()}<span>lovecosmetics</span></a>
    <nav class="main-nav" aria-label="Основная навигация"><ul>{items}</ul></nav>
    <div class="header-actions">
      <button class="icon-btn" type="button" data-search-toggle aria-expanded="false" aria-controls="search-panel" aria-label="Поиск">{icon("search")}</button>
      <a class="icon-btn hide-sm" href="account.html" aria-label="Личный кабинет">{icon("user")}</a>
      <a class="icon-btn hide-xs" href="wishlist.html" aria-label="Избранное">{icon("heart")}<span class="count" data-wish-count data-zero></span></a>
      <button class="cart-btn" type="button" data-open="minicart" aria-controls="minicart"><span class="cart-label">Корзина · </span><span data-cart-count>0</span></button>
    </div>
  </div>
  <div class="search-panel" id="search-panel">
    <div class="container">
      <form role="search" action="search.html"><label class="visually-hidden" for="q">Поиск по каталогу</label>
        <input class="input" id="q" name="q" type="search" placeholder="Сыворотка, тонер, Anua…" autocomplete="off">
        <button class="btn btn--primary" type="submit">Найти</button></form>
      <div class="search-hints"><span class="muted">Часто ищут:</span><a class="chip" href="search.html?q=PDRN">PDRN</a><a class="chip" href="search.html?q=ниацинамид">ниацинамид</a><a class="chip" href="search.html?q=SPF">SPF</a><a class="chip" href="search.html?q=Anua">Anua</a></div>
    </div>
  </div>
</header>"""


def drawers():
    groups = ""
    for c in CATEGORIES:
        if c["children"]:
            subs = "".join(f'<a href="category.html">{s["name"]}</a>' for s in c["children"])
            groups += f'<details><summary>{c["name"]}</summary>{subs}</details>'
        else:
            groups += f'<a href="category.html">{c["name"]}</a>'
    links = "".join(f'<a href="{h}">{l}{icon("arrow")}</a>' for k, l, h in NAV if k not in ("index", "catalog"))
    return f"""<div class="drawer drawer--left" id="menu" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Меню">
  <div class="drawer__scrim" data-close></div>
  <div class="drawer__panel">
    <div class="drawer__head"><a class="brand" href="index.html">{logo()}<span>lovecosmetics</span></a><button class="icon-btn" type="button" data-close aria-label="Закрыть">{icon("close")}</button></div>
    <nav class="drawer__body m-nav" aria-label="Мобильное меню">{groups}{links}
      <a href="wishlist.html">Избранное{icon("heart")}</a>
      <a href="account.html">Личный кабинет{icon("user")}</a>
      <div class="m-meta">+375 29 000-00-00<br>Ежедневно 10:00–21:00<br>Instagram · Telegram</div>
    </nav>
  </div>
</div>
<div class="drawer drawer--right" id="minicart" aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="mc-title">
  <div class="drawer__scrim" data-close></div>
  <div class="drawer__panel">
    <div class="drawer__head"><h2 id="mc-title">Корзина</h2><button class="icon-btn" type="button" data-close aria-label="Закрыть">{icon("close")}</button></div>
    <div class="drawer__body" data-minicart-body aria-live="polite"></div>
    <div class="drawer__foot" data-minicart-foot hidden>
      <div data-mc-ship></div>
      <div class="mc-total"><span>Итого</span><b data-mc-total>0 Br</b></div>
      <a class="btn btn--primary btn--block" href="checkout.html">Оформить заказ</a>
      <a class="btn btn--outline btn--block" href="cart.html" style="margin-top:8px">Перейти в корзину</a>
    </div>
  </div>
</div>"""


def footer():
    col = lambda title, links: (f'<div class="footer-col"><h2>{title}</h2><ul>' +
                                "".join(f'<li><a href="{h}">{l}</a></li>' for l, h in links) + "</ul></div>")
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div><p class="footer-big">love<br>your skin</p>
        <form class="footer-sub" data-validate data-success="Спасибо! Промокод уже в почте"><label class="visually-hidden" for="sub-email">E-mail</label><input id="sub-email" type="email" placeholder="E-mail для −10% на первый заказ" required><button type="submit">Подписаться</button></form></div>
      {col("Магазин", [("Каталог", "catalog.html"), ("Бренды", "brands.html"), ("Акции", "sale.html"), ("Новинки", "category.html"), ("Избранное", "wishlist.html")])}
      {col("Покупателям", [("Оплата и доставка", "delivery.html"), ("FAQ", "faq.html"), ("Сертификаты", "certificates.html"), ("Личный кабинет", "account.html")])}
      {col("LoveCosmetics", [("О нас", "about.html"), ("Блог", "blog.html"), ("Контакты", "contacts.html"), ("Instagram", "#"), ("Telegram", "#")])}
    </div>
    <div class="footer-bottom"><span>© 2026 LoveCosmetics. Оригинальная корейская косметика</span><span class="pay-icons"><span>VISA</span><span>MC</span><span>БЕЛКАРТ</span><span>ЕРИП</span></span></div>
  </div>
</footer>"""


def page(*, title, desc, path, active, body, jsonld=None, noindex=False):
    return (f'{head(title, desc, path, jsonld, noindex)}\n<body>\n{header(active)}\n'
            f'<main id="main">\n{body}\n</main>\n{footer()}\n{drawers()}\n'
            '<script src="assets/js/products.js"></script>\n<script type="module" src="assets/js/main.js"></script>\n</body>\n</html>\n')
