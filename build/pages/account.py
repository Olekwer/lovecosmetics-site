"""My account (dashboard, orders, order detail, addresses, profile) and login/register."""
from data import BY_ID
from ui import img, icon, page_head, product_card

ORDERS = [("10482", "5 декабря 2026", "new", "Принят", 226, 4), ("10391", "21 ноября 2026", "ship", "В пути", 141, 2),
          ("10217", "2 ноября 2026", "done", "Доставлен", 178, 3), ("10044", "14 октября 2026", "done", "Доставлен", 92, 1),
          ("9921", "30 сентября 2026", "cancel", "Отменён", 64, 1)]

TABS = [("overview", "home", "Обзор"), ("orders", "orders", "Заказы"), ("addresses", "pin", "Адреса"), ("profile", "user", "Профиль")]


def _orders_table(rows):
    trs = "".join(f'<tr><td><a href="#order-{n}">№{n}</a></td><td>{d}</td><td><span class="status status--{s}">{t}</span></td><td>{q} шт.</td><td><b>{sm} Br</b></td></tr>'
                  for n, d, s, t, sm, q in rows)
    return f'<table class="orders"><thead><tr><th>Заказ</th><th>Дата</th><th>Статус</th><th>Товары</th><th>Сумма</th></tr></thead><tbody>{trs}</tbody></table>'


def _overview():
    recs = "".join(product_card(BY_ID[i], "unified") for i in ("peach-77-essence", "sun-cream", "hyaluron-mask"))
    return f"""<div class="dash"><div class="stat stat--accent"><small>Бонусы</small><b>340 баллов</b></div><div class="stat"><small>Заказов</small><b>12</b></div><div class="stat"><small>Ваша скидка</small><b>7%</b></div></div>
<div class="panel"><h2>Последние заказы</h2>{_orders_table(ORDERS[:3])}</div>
<div class="panel" id="order-10482" style="margin-top:var(--gap)"><h2>Заказ №10482 · <span class="status status--new">Принят</span></h2>
  <div class="co-items">{"".join(f'<div class="co-item">{img(BY_ID[i]["img"], "", 112, 112)}<div>{BY_ID[i]["name"]}<div class="q">× {q}</div></div><b>{BY_ID[i]["price"] * q} Br</b></div>' for i, q in (("niacinamide-10", 1), ("rice-7", 1), ("collagen-mask", 2)))}</div>
  <p class="muted" style="font-size:14px">Курьер по Минску · завтра 10:00–22:00 · ул. Сурганова, 12–45</p></div>
<h2 class="h3" style="margin:40px 0 20px">Подобрали для вас</h2><div class="p-grid p-grid--3">{recs}</div>"""


def _addresses():
    card = lambda t, a, main: (f'<div class="panel"><h2 style="font-size:18px">{t}{" · <span class=\"status status--new\">основной</span>" if main else ""}</h2>'
                               f'<p class="muted">{a}</p><div style="display:flex;gap:8px;margin-top:18px"><button class="btn btn--outline" type="button">Изменить</button><button class="btn btn--outline" type="button">Удалить</button></div></div>')
    return (f'<div class="split">{card("Дом", "Анастасия Ковалёва<br>Минск, ул. Сурганова, 12–45<br>+375 29 000-00-00", True)}'
            f'{card("Работа", "Минск, пр. Победителей, 7, офис 301<br>+375 29 000-00-00", False)}</div>'
            '<button class="btn btn--primary" type="button" style="margin-top:var(--gap)">+ Добавить адрес</button>')


def _profile():
    return """<form class="panel" data-validate data-success="Данные сохранены"><h2>Личные данные</h2>
<div class="form-grid">
  <div class="field"><label for="pn">Имя *</label><input class="input" id="pn" value="Анастасия" required><span class="err" hidden>Укажите имя</span></div>
  <div class="field"><label for="pl">Фамилия</label><input class="input" id="pl" value="Ковалёва"></div>
  <div class="field"><label for="pe">E-mail *</label><input class="input" id="pe" type="email" value="anastasia@example.com" required><span class="err" hidden>Проверьте e-mail</span></div>
  <div class="field"><label for="pp">Телефон</label><input class="input" id="pp" type="tel" value="+375 29 000-00-00"></div>
  <div class="field"><label for="ps">Тип кожи</label><select class="select" id="ps"><option>Комбинированная</option><option>Сухая</option><option>Жирная</option><option>Чувствительная</option></select></div>
  <div class="field"><label for="pb">День рождения</label><input class="input" id="pb" type="date" value="1996-04-12"><span class="hint">Подарим −15% в день рождения</span></div>
</div>
<h2 style="margin-top:32px">Смена пароля</h2>
<div class="form-grid">
  <div class="field"><label for="op">Текущий пароль</label><input class="input" id="op" type="password" autocomplete="current-password"></div>
  <div class="field"><label for="np">Новый пароль</label><input class="input" id="np" type="password" autocomplete="new-password"></div>
</div>
<label class="check" style="margin-top:20px"><input type="checkbox" checked> Получать новости и персональные скидки</label>
<button class="btn btn--primary" type="submit" style="margin-top:24px">Сохранить</button></form>"""


PANELS = {"overview": _overview, "orders": lambda: f'<div class="panel"><h2>Все заказы</h2>{_orders_table(ORDERS)}</div>',
          "addresses": _addresses, "profile": _profile}


def account():
    nav = "".join(f'<button role="tab" id="at-{k}" aria-controls="ap-{k}" aria-selected="{str(i == 0).lower()}"{"" if i == 0 else " tabindex=\"-1\""}>{icon(ic)}{t}</button>'
                  for i, (k, ic, t) in enumerate(TABS))
    panels = "".join(f'<div role="tabpanel" id="ap-{k}" aria-labelledby="at-{k}"{"" if i == 0 else " hidden"}>{PANELS[k]()}</div>'
                     for i, (k, _, _) in enumerate(TABS))
    body = page_head("Привет, Анастасия", [("Главная", "index.html"), ("Личный кабинет", None)]) + f"""<div class="container"><div class="account">
<aside class="acc-nav"><div class="who"><span class="ava">А</span><div>Анастасия К.<small>anastasia@example.com</small></div></div>
  <div role="tablist" aria-label="Разделы кабинета" aria-orientation="vertical" class="acc-tabs">{nav}
  <a href="wishlist.html">{icon("heart")}Избранное</a><a href="login.html">{icon("logout")}Выйти</a></div></aside>
<div>{panels}</div></div></div>"""
    return dict(title="Личный кабинет", path="my-account/", active="", body=body, noindex=True, desc="Личный кабинет LoveCosmetics.")


def login():
    body = f"""<div class="container" style="padding-top:20px"><div class="auth">
<div class="auth__art">{img("l-sheetmask", "", 1400, 788)}<p class="big">love<br>your skin</p></div>
<div class="auth__form tabs"><h1 class="h2" style="margin-bottom:24px">Добро пожаловать</h1>
  <div role="tablist" aria-label="Вход или регистрация"><button role="tab" id="lt1" aria-controls="lp1" aria-selected="true">Вход</button><button role="tab" id="lt2" aria-controls="lp2" aria-selected="false" tabindex="-1">Регистрация</button></div>
  <div role="tabpanel" id="lp1" aria-labelledby="lt1"><form data-validate data-success="Вы вошли" data-redirect="account.html" novalidate>
    <div class="field"><label for="le">E-mail или телефон *</label><input class="input" id="le" required autocomplete="username"><span class="err" hidden>Заполните поле</span></div>
    <div class="field"><label for="lp">Пароль *</label><input class="input" id="lp" type="password" required autocomplete="current-password"><span class="err" hidden>Введите пароль</span></div>
    <div class="row"><label class="check"><input type="checkbox" checked> Запомнить меня</label><a href="#reset">Забыли пароль?</a></div>
    <button class="btn btn--primary btn--block" type="submit">Войти</button></form>
    <div class="social-login"><button class="btn" type="button">Google</button><button class="btn" type="button">Telegram</button></div></div>
  <div role="tabpanel" id="lp2" aria-labelledby="lt2" hidden><form data-validate data-success="Аккаунт создан" data-redirect="account.html" novalidate>
    <div class="field"><label for="rn">Имя *</label><input class="input" id="rn" required autocomplete="given-name"><span class="err" hidden>Укажите имя</span></div>
    <div class="field"><label for="re">E-mail *</label><input class="input" id="re" type="email" required autocomplete="email"><span class="err" hidden>Проверьте e-mail</span></div>
    <div class="field"><label for="rp">Пароль *</label><input class="input" id="rp" type="password" required autocomplete="new-password"><span class="hint">Минимум 8 символов</span><span class="err" hidden>Придумайте пароль</span></div>
    <label class="check"><input type="checkbox" checked> Хочу получать персональные скидки</label>
    <button class="btn btn--primary btn--block" type="submit">Зарегистрироваться</button></form></div>
  <div id="reset" class="notice" style="margin-top:28px;max-width:420px">Восстановление пароля: введите e-mail во вкладке «Вход» и нажмите «Забыли пароль?» — пришлём ссылку.</div>
</div></div></div>"""
    return dict(title="Вход и регистрация", path="my-account/login/", active="", body=body, noindex=True, desc="Вход в личный кабинет LoveCosmetics.")
