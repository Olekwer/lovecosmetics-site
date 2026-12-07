"""Catalog fixtures that mirror WooCommerce entities (products, categories, brands, posts).

On WordPress these come from WC_Product / product_cat / pa_brand / WP_Post;
here they're static so the prototype renders identical markup.
"""

IMG = "assets/img/"

# kind: simple | variable | sale | featured | minimal | oos  → card modifier
PRODUCTS = [
    dict(id="niacinamide-10", name="Anua Niacinamide 10 TXA Serum", brand="Anua", cat="serums",
         price=92, img="p-serum-red", kind="simple", tag=("hit", "Хит"), rating=4.9, reviews=124,
         desc="Сыворотка с 10% ниацинамида и транексамовой кислотой против пигментации и постакне."),
    dict(id="rice-7", name="Anua Rice 7 Ceramide Serum", brand="Anua", cat="serums",
         price=88, img="p-serum-clear", kind="variable", rating=4.8, reviews=86,
         variants=[dict(label="30 мл", price=64), dict(label="50 мл", price=88), dict(label="100 мл", price=139, na=True)],
         desc="Увлажняющая сыворотка с рисовым экстрактом и керамидами для крепкого барьера."),
    dict(id="peach-77-milk", name="Anua Peach 77 Niacin Milk", brand="Anua", cat="toners",
         price=71, old=89, img="p-milk-pink", kind="sale", rating=4.7, reviews=52,
         desc="Лосьон-молочко с ниацинамидом и персиком для мягкой, увлажнённой кожи."),
    dict(id="peach-70-serum", name="Peach 70 Niacin Serum", brand="Anua", cat="serums",
         price=89, old=99, img="p-serum-pink", kind="featured", ribbon="−10%", rating=5.0, reviews=211,
         desc="Выравнивает тон и дарит коже тёплое сияние."),
    dict(id="pdrn-toner", name="Medicube PDRN Pink Milky Toner", brand="Medicube", cat="toners",
         price=80, img="p-toner-pink", kind="minimal", rating=4.8, reviews=64,
         desc="Молочный тонер с PDRN и пептидами для упругости и восстановления."),
    dict(id="peach-77-essence", name="Anua Peach 77 Essence Toner", brand="Anua", cat="toners",
         price=69, img="p-essence-peach", kind="minimal", count="3 объёма", from_price=True, rating=4.9, reviews=97,
         desc="Эссенция-тонер с 77% экстракта персика для сияния и увлажнения."),
    dict(id="collagen-mask", name="Anua Collagen Mask", brand="Anua", cat="masks",
         price=23, img="p-mask-peach", kind="variable",
         swatches=[("#F3B5B8", "Peach 70"), ("#BFE3E6", "Hyaluron"), ("#F1E2B0", "Rice"), ("#E2CFF2", "PDRN")],
         rating=4.6, reviews=38, desc="Гидрогелевая маска с коллагеном и персиком для мгновенного сияния."),
    dict(id="pdrn-cream", name="Anua PDRN Moisturizing Cream", brand="Anua", cat="creams",
         price=99, img="p-cream-tube", kind="oos", tag=("soon", "Скоро снова"), rating=4.8, reviews=41,
         desc="Лёгкий крем с PDRN и гиалуроновой кислотой."),
    dict(id="hyaluron-mask", name="Anua PDRN Hyaluronic Mask", brand="Anua", cat="masks",
         price=19, img="p-mask-aqua", kind="simple", tag=("new", "Новинка"), rating=4.7, reviews=22,
         desc="Тканевая маска с PDRN и 5 видами гиалуроновой кислоты."),
    dict(id="glow-pads", name="Medicube Zero Pore Pad 2.0", brand="Medicube", cat="toners",
         price=74, old=86, img="p-pads-jar", kind="sale", rating=4.8, reviews=133,
         desc="Пэды с AHA/BHA для гладкой кожи и чистых пор."),
    dict(id="enzyme-powder", name="Round Lab Rice Enzyme Powder", brand="Round Lab", cat="cleansing",
         price=58, img="p-powder", kind="simple", tag=("hit", "Хит"), rating=4.9, reviews=178,
         desc="Энзимная пудра с рисом для мягкого ежедневного очищения."),
    dict(id="sugar-scrub", name="Mixsoon Brown Sugar Body Scrub", brand="Mixsoon", cat="body",
         price=46, img="p-scrub-jar", kind="simple", rating=4.7, reviews=59,
         desc="Скраб для тела с коричневым сахаром и маслами."),
    dict(id="sun-cream", name="Beauty of Joseon Relief Sun SPF50+", brand="Beauty of Joseon", cat="spf",
         price=54, img="p-sunscreen", kind="simple", tag=("hit", "Хит"), rating=4.9, reviews=402,
         desc="Лёгкий солнцезащитный крем с рисом и пробиотиками."),
    dict(id="foam-cleanser", name="COSRX Low pH Good Morning Gel", brand="COSRX", cat="cleansing",
         price=39, img="p-cleanser", kind="simple", rating=4.8, reviews=265,
         desc="Мягкий гель для умывания с низким pH."),
]
BY_ID = {p["id"]: p for p in PRODUCTS}

CATEGORIES = [
    dict(slug="face", name="Лицо", children=[
        dict(slug="cleansing", name="Очищение", img="p-cleanser"),
        dict(slug="toners", name="Тонеры", img="p-toner-pink"),
        dict(slug="serums", name="Сыворотки", img="p-serum-pink"),
        dict(slug="creams", name="Кремы", img="p-cream-tube"),
        dict(slug="spf", name="SPF", img="p-sunscreen"),
    ]),
    dict(slug="masks", name="Маски", children=[]),
    dict(slug="body", name="Тело", children=[]),
]

BRANDS = [
    ("Anua", "Корея · персик, хауттюйния, PDRN", 48),
    ("Beauty of Joseon", "Корея · ханбанг и рис", 21),
    ("COSRX", "Корея · активы и барьер", 34),
    ("Medicube", "Корея · PDRN и поры", 26),
    ("Mixsoon", "Корея · ферменты и минимализм", 15),
    ("Round Lab", "Корея · морская вода Токто", 19),
    ("Skin1004", "Корея · центелла Мадагаскар", 17),
    ("Torriden", "Корея · гиалурон 5D", 12),
    ("Dr.Jart+", "Корея · цикапэйр", 14),
    ("Isntree", "Корея · гиалурон и SPF", 11),
    ("Laneige", "Корея · сон и маски", 9),
    ("Numbuzin", "Корея · номерной уход", 16),
]

POSTS = [
    dict(slug="article", title="Утренний ритуал за 5 минут: что действительно нужно коже", img="l-routine",
         cat="Ритуалы", date="2 декабря 2026", read="6 мин",
         lead="Разбираем базовый корейский уход без 10 шагов: очищение, тонер, сыворотка, крем и SPF."),
    dict(slug="article", title="PDRN: почему все говорят о «лососёвой» сыворотке", img="l-texture",
         cat="Ингредиенты", date="25 ноября 2026", read="8 мин",
         lead="Что такое полинуклеотиды, кому они подходят и как сочетать их с ниацинамидом."),
    dict(slug="article", title="Тканевые маски: как часто и зачем", img="l-sheetmask",
         cat="Уход", date="18 ноября 2026", read="4 мин",
         lead="Сколько держать маску, что делать с остатками эссенции и почему не стоит спать в ней."),
    dict(slug="article", title="SPF зимой: нужен ли он в декабре", img="l-spf",
         cat="Защита", date="11 ноября 2026", read="5 мин",
         lead="UVA-лучи никуда не уходят. Объясняем, какой фильтр выбрать для зимы и города."),
    dict(slug="article", title="Персик и рис: честные ингредиенты из Кореи", img="l-ingredients",
         cat="Ингредиенты", date="4 ноября 2026", read="7 мин",
         lead="Как работают экстракт персика, ферментированный рис и керамиды — без сложных слов."),
    dict(slug="article", title="Скраб для тела: сахар, соль или кислоты", img="l-body",
         cat="Тело", date="28 октября 2026", read="5 мин",
         lead="Выбираем отшелушивание для тела по типу кожи и сезону."),
]

NAV = [
    ("index", "Главная", "index.html"),
    ("catalog", "Каталог", "catalog.html"),
    ("brands", "Бренды", "brands.html"),
    ("sale", "Акции", "sale.html"),
    ("blog", "Блог", "blog.html"),
    ("contacts", "Контакты", "contacts.html"),
]

# What the product does — short benefit line on cards (WooCommerce: attribute pa_need)
NEEDS = {
    "niacinamide-10": "Против пигментации · Постакне", "rice-7": "Барьер · Увлажнение", "peach-77-milk": "Мягкость · Сияние",
    "peach-70-serum": "Сияние · Ровный тон", "pdrn-toner": "Упругость · Восстановление", "peach-77-essence": "Сияние · Увлажнение",
    "collagen-mask": "Мгновенное сияние", "pdrn-cream": "Увлажнение · Восстановление", "hyaluron-mask": "Глубокое увлажнение",
    "glow-pads": "Чистые поры · Гладкость", "enzyme-powder": "Мягкое очищение", "sugar-scrub": "Гладкая кожа тела",
    "sun-cream": "SPF50+ · Без белых следов", "foam-cleanser": "Деликатное умывание",
}
for _p in PRODUCTS:
    _p["need"] = NEEDS.get(_p["id"], "")

CAT_NAMES = {c["slug"]: c["name"] for c in CATEGORIES}
CAT_NAMES.update({s["slug"]: s["name"] for c in CATEGORIES for s in c["children"]})

# Variations per product (WooCommerce: variable product → pa_volume). (label, price, old_price|None, in_stock); * = default
VARIANTS = {
    "niacinamide-10":   [("30 мл", 92, None, True, "*"), ("50 мл", 128, None, True), ("100 мл", 205, None, False)],
    "rice-7":           [("30 мл", 64, None, True), ("50 мл", 88, None, True, "*"), ("100 мл", 139, None, False)],
    "peach-77-milk":    [("150 мл", 71, 89, True, "*"), ("250 мл", 104, 129, True), ("500 мл", 178, 219, True)],
    "peach-70-serum":   [("30 мл", 89, 99, True, "*"), ("50 мл", 119, 132, True), ("100 мл", 169, 188, False)],
    "pdrn-toner":       [("150 мл", 80, None, True, "*"), ("300 мл", 136, None, True)],
    "peach-77-essence": [("40 мл", 39, None, True), ("150 мл", 69, None, True, "*"), ("250 мл", 98, None, True), ("500 мл", 165, None, True)],
    "collagen-mask":    [("1 шт", 23, None, True, "*"), ("5 шт", 99, None, True), ("10 шт", 185, None, True)],
    "pdrn-cream":       [("50 мл", 99, None, False, "*"), ("100 мл", 159, None, False)],
    "hyaluron-mask":    [("1 шт", 19, None, True, "*"), ("10 шт", 165, None, True)],
    "glow-pads":        [("35 шт", 49, 58, True), ("70 шт", 74, 86, True, "*")],
    "enzyme-powder":    [("50 г", 58, None, True, "*"), ("100 г", 96, None, True)],
    "sugar-scrub":      [("200 г", 46, None, True, "*"), ("300 г", 62, None, True), ("500 г", 94, None, False)],
    "sun-cream":        [("10 мл", 18, None, True), ("50 мл", 54, None, True, "*"), ("100 мл", 92, None, True)],
    "foam-cleanser":    [("50 мл", 22, None, True), ("150 мл", 39, None, True, "*"), ("300 мл", 64, None, True)],
}
for _p in PRODUCTS:
    rows = VARIANTS.get(_p["id"])
    if not rows:
        continue
    _p["variants"] = [dict(label=r[0], price=r[1], old=r[2], na=not r[3], default=len(r) > 4) for r in rows]
    _d = next(v for v in _p["variants"] if v["default"])
    _p["price"], _p["old"] = _d["price"], _d["old"]
    _p.pop("swatches", None)
    _p.pop("from_price", None)
