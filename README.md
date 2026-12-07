# LoveCosmetics — прототип сайта (Soft Bento)

Основа: `../05_soft_bento_v2_cards.jpg` + `../src/v5.html`, `../src/cards.css`.
Список страниц взят из раздела 5 `../design-plan.md`.

## Запуск
```bash
python3 build/build.py                        # собрать страницы в public/
cd public && python3 -m http.server 8765      # открыть http://localhost:8765
```
Мобильный превью: `http://localhost:8765/_mobile.html?p=index,catalog,product,cart`

## Структура
| Путь | Что |
|---|---|
| `build/data.py` | товары, категории, бренды, статьи (аналог данных WooCommerce) |
| `build/ui.py` | компоненты: карточка товара (одна, 6 состояний), крошки, заголовки секций, карусель, иконки |
| `build/layout.py` | шапка, мобильное меню, мини-корзина, подвал, `<head>` с SEO |
| `build/pages/*.py` | страницы, по файлу на группу |
| `public/assets/css/` | tokens → base → layout → components → cards → pages |
| `public/assets/js/` | `store` (данные) · `cart-ui` · `shop` · `ui` · `main` (точка входа) |
| `tools/images.tsv`, `gen_images.sh` | промпты и генерация картинок (Gemini, ключ в `GOOGLE_AI_API_KEY`) |

## Страницы (22)
index, catalog, category, brand, brands, product, search, sale, wishlist, cart, checkout,
order-received, account, login, about, contacts, delivery, faq, certificates, blog, article, 404.

Картинки товаров — сгенерированные упаковки без брендов (заглушки). На WordPress их заменят фото из WooCommerce.
