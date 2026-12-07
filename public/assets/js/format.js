// Pure formatting helpers.
export const money = n => `${Number.isInteger(n) ? n : n.toFixed(2)} Br`;
export const FREE_SHIPPING = 100;
export const COUPONS = { PEACH20: 0.2, LOVE10: 0.1 };
