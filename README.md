# NexaBiz — Small Business Website Template

**Version:** 1.0.0  
**Category:** Developer Resources → Website Templates  
**Format:** HTML, CSS and vanilla JavaScript  
**Pages:** Home, About, Services, Pricing and Contact

NexaBiz is a responsive, multi-page small-business website starter. It is designed to be easy to customize without a framework, build step, package manager or external JavaScript dependency.

## Included files

- index.html — Home
- about.html — About
- services.html — Services
- pricing.html — Pricing
- contact.html — Contact
- assets/css/styles.css — Shared responsive design system
- assets/js/main.js — Mobile navigation and contact form behavior
- assets/images/favicon.svg — Editable SVG favicon
- LICENSE.txt — Sample product license
- CHANGELOG.md — Version history

## Preview locally

1. Download and extract the ZIP.
2. Open index.html in a modern browser.
3. For the best local preview, use a small static server or the Live Server extension in Visual Studio Code.
4. Test all five pages and the contact flow.

No build command is required.

## Customize before publishing

- **Brand:** Replace every occurrence of NexaBiz with your business name.
- **Logo:** Edit the inline brand mark in each page and assets/images/favicon.svg.
- **Contact email:** Replace hello@example.com in the footer and contact page. Also update the data-email value on the contact form.
- **Services:** Rewrite the example service names, descriptions and lists to match your actual offer.
- **Pricing:** The amounts on pricing.html are illustrative sample values. Replace them with your actual offer, currency, taxes and terms.
- **Visual style:** Adjust colors in the :root section of assets/css/styles.css.
- **SEO:** Update each page title, meta description and Open Graph title/description. Add canonical URLs when you choose a production domain.

## Contact form behavior

The contact form validates the required fields and opens the visitor's default email application using a mailto link. It does **not** send messages to a server, store submissions or provide spam protection. For server-side submissions, connect a form service or your own backend and update the form code and privacy notice accordingly.

## Accessibility and responsive behavior

- Semantic page landmarks and heading structure
- Keyboard-visible focus indicators
- Skip-to-content link
- Accessible mobile navigation state
- Labels for form fields
- Reduced-motion preference support
- Responsive layouts for mobile, tablet and desktop

## Deploy with GitHub Pages

1. Open repository Settings → Pages.
2. Under Build and deployment → Source, select GitHub Actions.
3. The included workflow at .github/workflows/pages.yml deploys the site when changes are pushed to main.
4. Open the Actions tab and check that the Pages workflow completed successfully.
5. The public project site normally uses the address https://nexauren1.github.io/Workspace-/.

GitHub Pages is public. Do not place passwords, API keys, private customer data or other secrets in this repository.

## Pre-launch checklist

- [ ] Replace the sample brand and all placeholder copy.
- [ ] Set the correct email address and contact information.
- [ ] Replace example prices and confirm the offer.
- [ ] Test every navigation link on all pages.
- [ ] Submit the contact form and confirm the email draft opens correctly.
- [ ] Check the pages at mobile, tablet and desktop widths.
- [ ] Add real legal, privacy and cookie information if applicable.
- [ ] Check spelling, SEO metadata, social previews and final URLs.
- [ ] Confirm you have rights to all content you add.

## Technical notes

- No framework, external JavaScript library, icon library or build tool is required.
- The CSS imports DM Sans and Manrope from Google Fonts. If you prefer a fully self-hosted site, remove the @import line and use the system font fallbacks.
- The site is static and can be hosted on GitHub Pages or any standard static hosting provider.
- The included Pages workflow is for the Nexauren demonstration repository. Remove the .github/workflows/pages.yml file from a customer ZIP if the buyer will deploy to their own hosting account and does not need the sample workflow.

## License

See LICENSE.txt. The included license is a product-license template and should be reviewed and adapted to the seller's final terms before commercial distribution.
