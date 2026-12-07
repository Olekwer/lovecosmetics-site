"""Static content pages: about, contacts, delivery, FAQ, certificates, 404."""
from data import BRANDS
from ui import img, icon, page_head, sec_head, trust_strip

FAQ = {
    "Заказ": [("Как оформить заказ?", "Добавьте товары в корзину и нажмите «Оформить заказ». Регистрация не обязательна — можно оформить как гость."),
              ("Можно ли изменить заказ?", "Да, пока заказ в статусе «Принят». Напишите нам в Telegram или позвоните."),
              ("Есть ли минимальная сумма?", "Нет. Но от 100 Br доставка бесплатная.")],
    "Доставка": [("Как быстро доставите?", "По Минску — на следующий день, по Беларуси — 2–5 дней в зависимости от службы."),
                 ("Можно забрать самостоятельно?", "Да, самовывоз из шоурума на пр. Независимости, 1 — в день заказа после 16:00.")],
    "Оплата": [("Какие способы оплаты есть?", "Карты Visa, Mastercard, Белкарт онлайн, ЕРИП, наличные или карта при получении."),
               ("Безопасно ли платить картой?", "Платёж проходит на стороне банка-эквайера по протоколу 3-D Secure, мы не храним данные карт.")],
    "Товары": [("Это оригинальная продукция?", "Да. Работаем напрямую с официальными дистрибьюторами, на всё есть сертификаты и декларации."),
               ("Как подобрать уход?", "Напишите в Telegram — косметолог бесплатно подберёт средства по типу кожи и задачам."),
               ("Какой срок годности?", "Не менее 12 месяцев на момент отправки.")],
    "Возврат": [("Можно вернуть товар?", "Невскрытый товар надлежащего качества — в течение 14 дней. Брак заменим или вернём деньги.")],
}


def about():
    vals = [("leaf", "Честный состав", "Объясняем каждый ингредиент простыми словами"), ("shield", "Только оригинал", "Прямые контракты с дистрибьюторами"),
            ("chat", "Подбор ухода", "Бесплатные консультации косметолога")]
    body = (page_head("Мы любим кожу,<br>а не фильтры", [("Главная", "index.html"), ("О нас", None)], band=True) + f"""
<section class="container sec" style="padding-top:var(--gap)"><div class="split">
  <div class="photo-card">{img("l-store", "Шоурум LoveCosmetics", 1400, 788)}</div>
  <div class="panel"><h2 class="h2">С 2019 года привозим корейский уход в Беларусь</h2>
    <p class="muted" style="margin-top:18px;line-height:1.7">LoveCosmetics начался с маленького Instagram-магазина и любви к корейскому уходу. Сегодня это шоурум в Минске, 12 брендов и более 30&nbsp;000 довольных покупателей.</p>
    <p class="muted" style="margin-top:12px;line-height:1.7">Мы тестируем каждое средство сами и рассказываем о нём честно — без маркетинговых обещаний.</p></div>
</div></section>
<section class="container sec"><div class="nums"><div><b>30k+</b><span>покупателей</span></div><div><b>{len(BRANDS)}</b><span>корейских брендов</span></div><div><b>400+</b><span>средств в каталоге</span></div><div><b>4.9</b><span>средняя оценка</span></div></div></section>
<section class="container sec">{sec_head("Наши принципы")}<div class="values">{"".join(f'<div class="icard">{icon(i)}<b>{t}</b><span>{s}</span></div>' for i, t, s in vals)}</div></section>
<section class="container sec">{trust_strip()}</section>""")
    return dict(title="О компании", path="about/", active="", body=body, desc="LoveCosmetics — магазин оригинальной корейской косметики в Минске с 2019 года.")


def contacts():
    map_svg = ('<svg viewBox="0 0 600 440" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="10" opacity=".8">'
               '<path d="M-20 120 620 60"/><path d="M-20 300 620 340"/><path d="M180 -20 240 460"/><path d="M420 -20 380 460"/></g>'
               '<g fill="none" stroke="#fff" stroke-width="4" opacity=".6"><path d="M-20 210 620 200"/><path d="M90 -20 120 460"/><path d="M520 -20 500 460"/></g>'
               '<circle cx="312" cy="190" r="70" fill="#8A3A44" opacity=".08"/></svg>')
    items = [("Телефон", '<a href="tel:+375290000000">+375 29 000-00-00</a>'), ("Telegram / Instagram", '<a href="#">@lovecosmetics.by</a>'),
             ("Шоурум", "Минск, пр. Независимости, 1<br><span class=\"muted\" style=\"font-size:14px\">Ежедневно 10:00–21:00</span>"),
             ("E-mail", '<a href="mailto:hello@lovecosmetics.by">hello@lovecosmetics.by</a>')]
    lst = "".join(f'<div class="panel"><small>{t}</small><p>{v}</p></div>' for t, v in items)
    form = """<form class="panel" data-validate data-success="Сообщение отправлено — ответим в течение часа" novalidate style="margin-top:var(--gap)"><h2>Напишите нам</h2>
<div class="form-grid"><div class="field"><label for="cn">Имя *</label><input class="input" id="cn" required><span class="err" hidden>Укажите имя</span></div>
<div class="field"><label for="cc">Телефон или e-mail *</label><input class="input" id="cc" required><span class="err" hidden>Как с вами связаться?</span></div>
<div class="field full"><label for="cm">Сообщение</label><textarea class="textarea" id="cm"></textarea></div></div>
<button class="btn btn--primary" type="submit" style="margin-top:18px">Отправить</button></form>"""
    body = (page_head("Контакты", [("Главная", "index.html"), ("Контакты", None)], "Приходите в шоурум попробовать текстуры или пишите — ответим за 15 минут.") +
            f'<div class="container"><div class="contacts"><div class="contact-list">{lst}</div><div class="map" role="img" aria-label="Карта: пр. Независимости, 1">{map_svg}<span class="pin">LoveCosmetics</span></div></div>{form}</div>')
    jsonld = {"@context": "https://schema.org", "@type": "Store", "name": "LoveCosmetics", "telephone": "+375290000000",
              "address": {"@type": "PostalAddress", "streetAddress": "пр. Независимости, 1", "addressLocality": "Минск", "addressCountry": "BY"},
              "openingHours": "Mo-Su 10:00-21:00"}
    return dict(title="Контакты", path="contacts/", active="contacts", body=body, jsonld=jsonld, desc="Контакты LoveCosmetics: шоурум в Минске, телефон, Telegram.")


def delivery():
    cards = [("truck", "Курьер по Минску", "На следующий день, интервал 10:00–22:00. Звоним за час.", "7 Br · бесплатно от 100 Br"),
             ("box", "По Беларуси", "Европочта и Белпочта до отделения или курьером до двери.", "от 5 Br · 2–5 дней"),
             ("pin", "Самовывоз", "Шоурум на пр. Независимости, 1 — в день заказа после 16:00.", "Бесплатно")]
    pays = [("Банковская карта онлайн", "Visa, Mastercard, Белкарт", "Сразу"), ("ЕРИП", "Через интернет-банкинг или инфокиоск", "До 24 часов"),
            ("При получении", "Наличными или картой курьеру", "При получении"), ("Рассрочка", "Карты «Халва» и «Магнит» — до 3 месяцев", "Сразу")]
    rows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in pays)
    body = (page_head("Оплата и доставка", [("Главная", "index.html"), ("Оплата и доставка", None)], "Доставляем по всей Беларуси. Бесплатно — от 100 Br.") +
            f'<div class="container"><div class="ship-grid">{"".join(f"<div class=\"ship-card\">{icon(i)}<h3>{t}</h3><p>{d}</p><b>{p}</b></div>" for i, t, d, p in cards)}</div></div>'
            f'<section class="container sec">{sec_head("Способы оплаты")}<div class="price-table"><table><thead><tr><th>Способ</th><th>Как</th><th>Зачисление</th></tr></thead><tbody>{rows}</tbody></table></div></section>'
            f'<section class="container sec"><div class="split"><div class="panel panel--blush"><h2 class="h2">Возврат и обмен</h2><p class="muted" style="margin-top:16px;line-height:1.7">Невскрытый товар можно вернуть в течение 14 дней. Если пришёл брак — заменим или вернём деньги, доставку оплатим мы.</p><a class="btn btn--outline" href="faq.html" style="margin-top:22px;align-self:flex-start">Вопросы и ответы</a></div>'
            f'<div class="photo-card">{img("l-routine", "", 1400, 788)}</div></div></section>')
    return dict(title="Оплата и доставка", path="delivery/", active="", body=body, desc="Доставка по Минску и Беларуси, способы оплаты, возврат.")


def faq():
    nav = "".join(f'<a href="#faq-{i}">{k}</a>' for i, k in enumerate(FAQ))
    groups = "".join(f'<h2 id="faq-{i}">{k}</h2><div class="acc">' + "".join(f'<details><summary>{q}</summary><div class="acc-body">{a}</div></details>' for q, a in qs) + "</div>"
                     for i, (k, qs) in enumerate(FAQ.items()))
    jsonld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for qs in FAQ.values() for q, a in qs]}
    body = (page_head("Вопросы и ответы", [("Главная", "index.html"), ("FAQ", None)], "Не нашли ответ? Напишите в Telegram — ответим за 15 минут.") +
            f'<div class="container"><div class="faq"><nav class="faq-nav" aria-label="Разделы FAQ">{nav}</nav><div>{groups}</div></div></div>')
    return dict(title="Вопросы и ответы", path="faq/", active="", body=body, jsonld=jsonld, desc="Ответы на частые вопросы о заказе, доставке, оплате и возврате.")


def certificates():
    certs = "".join(f'<a class="cert" href="#"><div class="cert__doc"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><span class="seal">ЕАЭС<br>✓</span></div><b>{b}</b><span>Декларация ЕАЭС · до 2028</span></a>'
                    for b, _, _ in BRANDS[:8])
    body = (page_head("Сертификаты", [("Главная", "index.html"), ("Сертификаты", None)], "Вся продукция прошла регистрацию и имеет декларации соответствия ЕАЭС.") +
            f'<div class="container"><div class="certs">{certs}</div></div>'
            f'<section class="container sec"><div class="split"><div class="panel panel--blush"><h2 class="h2">Подарочные сертификаты</h2><p class="muted" style="margin-top:16px">Номиналом 50, 100 и 200 Br. Электронные — приходят на почту за минуту.</p>'
            f'<div style="display:flex;gap:8px;margin-top:22px;flex-wrap:wrap"><button class="chip" type="button">50 Br</button><button class="chip is-active" type="button">100 Br</button><button class="chip" type="button">200 Br</button></div>'
            f'<a class="btn btn--primary" href="cart.html" style="margin-top:22px;align-self:flex-start">Купить сертификат</a></div><div class="photo-card">{img("l-ingredients", "", 1400, 788)}</div></div></section>')
    return dict(title="Сертификаты", path="certificates/", active="", body=body, desc="Сертификаты соответствия и подарочные сертификаты LoveCosmetics.")


def not_found():
    body = f"""<div class="container" style="padding-top:20px"><div class="e404">
<div class="b b-main"><p class="num">404</p><h1 class="h2" style="color:#FBE9E8;margin-top:10px">Страница ушла на&nbsp;маску</h1>
<p>Возможно, ссылка устарела. Попробуйте поиск или загляните в каталог.</p>
<form role="search" action="search.html" style="display:flex;gap:8px;margin-top:24px;max-width:440px;position:relative;z-index:2"><label class="visually-hidden" for="q404">Поиск</label><input class="input" id="q404" name="q" placeholder="Что ищем?"><button class="btn btn--light" type="submit">Найти</button></form></div>
<a class="b b-mask" href="catalog.html"><span class="t">Пока вы здесь — маска недели</span>{img("p-mask-peach", "")}</a>
</div></div>"""
    return dict(title="Страница не найдена", path="404", active="", body=body, noindex=True, desc="Страница не найдена.")
