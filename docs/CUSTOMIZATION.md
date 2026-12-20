# Morrow — Customization Guide

## Brand and design
- Replace the Morrow wordmark in the HTML pages.
- Edit the color variables at the top of `assets/css/store.css`.
- Replace the favicon and social preview in `assets/images/`.
- Replace the supplied SVG product illustrations only with assets you have rights to use.

## Product data
The sample catalog is defined in `assets/js/store.js`. Current IDs:
- `solis-lamp`
- `arc-tray`
- `tide-glass-set`

Keep product IDs, prices, images, product detail pages and shop cards in sync when editing or adding products.

## Shopping bag
The demonstration bag uses localStorage under `morrow-cart-v1`. Coupon `MORROW10` applies a 10% front-end discount. It is not server-validated and must not be treated as a secure promotion system.

## Contact and checkout
Set `contactEmail` in `assets/js/store.js`. The contact form prepares a mailto draft; it does not send or store messages. Checkout creates only a local demo confirmation. It does not transmit data, take card details or submit an order.

To accept real orders, connect a trusted commerce provider or secure backend. Do not collect payment details in this static template.
