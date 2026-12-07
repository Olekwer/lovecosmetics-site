"""Blog archive and single article."""
from data import POSTS, BY_ID
from ui import img, icon, page_head, breadcrumbs, post_card, product_card, sec_head


def blog():
    f = POSTS[0]
    cats = "".join(f'<a class="chip{" is-active" if i == 0 else ""}" href="blog.html">{c}</a>' for i, c in enumerate(["Все", "Ритуалы", "Ингредиенты", "Уход", "Защита", "Тело"]))
    featured = f"""<div class="blog-featured"><a class="photo-card" href="article.html">{img(f["img"], f["title"], 1400, 788, priority=True)}</a>
<a class="b b-main" href="article.html"><span class="chip chip--ghost">{f["cat"]} · {f["read"]}</span><h2 class="h2">{f["title"]}</h2><p>{f["lead"]}</p><span class="btn btn--light">Читать {icon("arrow")}</span></a></div>"""
    body = (page_head("Журнал", [("Главная", "index.html"), ("Блог", None)], "Пишем об уходе честно: ингредиенты, ритуалы и разборы средств.") +
            f'<div class="container"><nav class="cats" aria-label="Рубрики">{cats}</nav>{featured}<div class="posts" style="row-gap:48px">{"".join(post_card(p, "h2") for p in POSTS[1:] + POSTS[:2])}</div>'
            f'<nav class="pagination" aria-label="Страницы"><span aria-current="page">1</span><a href="#">2</a><a href="#" aria-label="Дальше">{icon("arrow")}</a></nav></div>')
    return dict(title="Блог об уходе за кожей", path="blog/", active="blog", body=body, desc="Журнал LoveCosmetics: ингредиенты, ритуалы и советы по корейскому уходу.")


def article():
    p = POSTS[0]
    toc = [("s1", "Шаг 1. Очищение"), ("s2", "Шаг 2. Тонер"), ("s3", "Шаг 3. Сыворотка"), ("s4", "Шаг 4. Крем и SPF")]
    aside = "".join(product_card(BY_ID[i], "unified") for i in ("enzyme-powder", "peach-70-serum"))
    body = f"""<article class="container">
{breadcrumbs([("Главная", "index.html"), ("Блог", "blog.html"), (p["cat"], "blog.html"), (p["title"], None)])}
<header style="max-width:900px;margin-top:22px"><span class="chip">{p["cat"]}</span><h1 class="h1" style="margin-top:18px;font-size:clamp(34px,4.4vw,58px)">{p["title"]}</h1>
<div class="article-meta"><span>Автор: косметолог Юлия Н.</span><time datetime="2026-12-02">{p["date"]}</time><span>{p["read"]} чтения</span></div></header>
<div class="article-hero">{img(p["img"], p["title"], 1400, 788, priority=True)}</div>
<div class="article">
<nav class="toc" aria-label="Содержание"><b>Содержание</b>{"".join(f'<a href="#{i}">{t}</a>' for i, t in toc)}</nav>
<div class="prose">
<p><strong>{p["lead"]}</strong></p>
<p>Корейский уход часто ассоциируется с десятью шагами, но утром коже нужно гораздо меньше. Главное — мягко очистить, восстановить pH, дать активный компонент и защитить от солнца.</p>
<h2 id="s1">Шаг 1. Очищение</h2><p>Утром достаточно геля с низким pH или энзимной пудры. Они убирают себум без ощущения стянутости. Если кожа сухая — можно просто умыться водой.</p>
<h2 id="s2">Шаг 2. Тонер</h2><p>Тонер выравнивает pH и подготавливает кожу к следующим шагам. Наносите ладонями, похлопывая, — так меньше средства уходит в ватный диск.</p>
<blockquote>Хороший утренний уход занимает 5 минут и не требует 10 баночек.</blockquote>
<h2 id="s3">Шаг 3. Сыворотка</h2><p>Утро — время антиоксидантов и ниацинамида. Они выравнивают тон и помогают коже справляться со стрессом в течение дня.</p>
<ul><li>Для сияния — ниацинамид и экстракт персика</li><li>Для барьера — керамиды и рис</li><li>Для упругости — PDRN и пептиды</li></ul>
<h2 id="s4">Шаг 4. Крем и SPF</h2><p>Лёгкий крем запечатывает увлажнение, а SPF защищает от фотостарения и пигментации — даже зимой и в пасмурную погоду.</p>
{img("l-spf", "Нанесение солнцезащитного крема", 1400, 788)}
<div class="share"><span class="muted" style="font-size:14px;align-self:center">Поделиться:</span><a class="chip" href="#">Telegram</a><a class="chip" href="#">Instagram</a><button class="chip" type="button" data-copy="https://lovecosmetics.by/blog/morning-routine/">Копировать ссылку</button></div>
</div>
<aside class="aside-products" aria-label="Товары из статьи"><b>Средства из статьи</b>{aside}</aside>
</div></article>
<section class="container sec">{sec_head("Читайте также", more=("Все статьи", "blog.html"))}<div class="posts">{"".join(post_card(x) for x in POSTS[1:4])}</div></section>"""
    jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "datePublished": "2026-12-02",
              "image": f"https://lovecosmetics.by/assets/img/{p['img']}.webp", "author": {"@type": "Person", "name": "Юлия Н."}}
    return dict(title=p["title"], path="blog/morning-routine/", active="blog", body=body, jsonld=jsonld, desc=p["lead"])
