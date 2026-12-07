// Entry point: wires modules together.
import { initDrawers, initSearch, initTabs, initGallery, initQty, initChoice, initCarousels, initFilters, initCopy, initCountdown } from './ui.js';
import { initCart } from './cart-ui.js';
import { initAddToCart, initWishlist, initCoupon, initForms } from './shop.js';

const drawers = initDrawers();
initSearch(); initTabs(); initGallery(); initQty(); initChoice(); initCarousels(); initFilters(); initCopy(); initCountdown();
initCart(); initAddToCart(drawers); initWishlist(); initCoupon(); initForms();
