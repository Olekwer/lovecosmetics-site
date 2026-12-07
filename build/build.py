"""Static build: renders every page into ../public/*.html.  Run: python3 build/build.py"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from data import PRODUCTS, IMG  # noqa: E402
from layout import page  # noqa: E402
from pages import home, shop, product, checkout, account, content, blog  # noqa: E402

OUT = ROOT.parent / "public"

# output filename → page factory (each returns dict(title, desc, path, active, body, …))
PAGES = {
    "index": home.render,
    "catalog": shop.catalog,
    "category": shop.category,
    "brand": shop.brand,
    "brands": shop.brands,
    "product": product.render,
    "search": shop.search,
    "sale": shop.sale,
    "wishlist": shop.wishlist,
    "cart": checkout.cart,
    "checkout": checkout.checkout,
    "order-received": checkout.order_received,
    "account": account.account,
    "login": account.login,
    "about": content.about,
    "contacts": content.contacts,
    "delivery": content.delivery,
    "faq": content.faq,
    "certificates": content.certificates,
    "blog": blog.blog,
    "article": blog.article,
    "404": content.not_found,
}


def write_products_js():
    """Client-side product lookup used by the mini-cart (WooCommerce fragments do this on WP)."""
    data = {p["id"]: dict(name=p["name"], brand=p["brand"], price=p["price"], img=f'{IMG}{p["img"]}.webp',
                          variants=p.get("variants")) for p in PRODUCTS}
    (OUT / "assets/js/products.js").write_text("window.LC_PRODUCTS=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")


def main():
    for name, factory in PAGES.items():
        html = page(**factory())
        (OUT / f"{name}.html").write_text(html, encoding="utf-8")
        print(f"  ✓ {name}.html  ({len(html) // 1024} KB)")
    write_products_js()
    print(f"Built {len(PAGES)} pages → {OUT}")


if __name__ == "__main__":
    main()
