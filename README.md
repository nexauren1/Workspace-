# Northline — Multi-Page Website Template

Thank you for purchasing Northline.

Northline is an editable, responsive website starter for consultancies, agencies and professional service businesses. It is built with plain HTML, CSS and vanilla JavaScript, so you can customize the files directly without installing a framework or running a build process.

## Included in your download

- **9 separate pages:** Home, About, Services, Business Strategy, Digital Presence, Operations & Growth, Process, FAQs and Contact.
- **Clean page paths:** Each page has its own folder and `index.html`, for example `/about/` and `/services/business-strategy/`.
- **Responsive layout:** Shared navigation with a mobile menu, reusable page sections and responsive styling.
- **Editable design:** Shared CSS files, local SVG favicon and original CSS/SVG decorative elements.
- **Contact page:** Labelled enquiry fields and a `mailto:` handoff to the visitor's email application.
- **Optional WhatsApp link:** Can be enabled by adding a valid international number in the configuration.
- **Page metadata:** Individual page titles, meta descriptions and Open Graph text are included as editable starting points.
- **Guides:** Quick-start and customization instructions are in the `documentation` folder.

## Pages

| Page | File |
|---|---|
| Home | `index.html` |
| About | `about/index.html` |
| Services overview | `services/index.html` |
| Business Strategy | `services/business-strategy/index.html` |
| Digital Presence | `services/digital-presence/index.html` |
| Operations & Growth | `services/operations/index.html` |
| Process | `process/index.html` |
| FAQs | `faq/index.html` |
| Contact | `contact/index.html` |

## Get started

1. Extract the ZIP file.
2. Keep the included folder structure and file locations unchanged.
3. Open `index.html` in a browser to preview the home page.
4. Read `documentation/QUICK-START.md` and `documentation/CUSTOMIZATION.md`.
5. Replace the sample brand, text and contact details before publishing.
6. Upload the complete website folder to a static website host. Do not upload only the home page; all page folders and the `assets` folder are required.

No package manager, framework, command-line build step or external JavaScript library is required.

## Important customization

### Replace the sample content

Northline is fictional demonstration branding. Replace the brand name, headings, paragraphs, service descriptions, footer copy and contact details with accurate information about your business. Remove any sample statement that does not apply to your business.

Do not publish fictional customer testimonials, client logos, awards, statistics, case studies or guarantees.

### Configure email and WhatsApp

Open `assets/js/main.js` and find the `SITE_CONFIG` object near the top.

- Set `contactEmail` to an inbox you actively monitor.
- Set `whatsappNumber` to a valid international number containing the country code and digits only. Use 8–15 digits. Leave it empty to keep the WhatsApp link hidden.

**Contact form limitation:** The form validates the fields and prepares a message in the visitor's default email application using `mailto:`. The visitor must review and send the email. The website does not send the message to a server, store submissions or confirm delivery. A configured email application is required on the visitor's device.

### Adjust the design

- `assets/css/styles.css` — shared colours, typography, spacing and core components.
- `assets/css/pages.css` — multi-page layouts and page-specific components.
- `assets/images/favicon.svg` — editable SVG favicon.
- Each page's HTML file — its content, title, description and social metadata.

When changing page folder names, update every navigation and content link that points to those folders.

## What is not included

Northline is a static front-end template. The purchase does not include a CMS, visual page builder, admin dashboard, user accounts, database, online bookings, calendar integration, payment checkout, shopping cart, newsletter service, analytics, tracking, server-side form processing, domain registration, web hosting, maintenance or guaranteed search rankings and business results.

No stock photography, paid fonts or external code libraries are bundled.

## License

The included `LICENSE.txt` explains the standard single-site usage rights. In summary, one valid purchase allows use and customization for one business website or one client project. The template files may not be redistributed or resold as a standalone product. Read the full license before use.

## Before publishing checklist

- [ ] Replace the Northline brand and all fictional sample text.
- [ ] Configure and test the email address.
- [ ] Configure WhatsApp only if you have a verified number.
- [ ] Update the page titles, meta descriptions and Open Graph text on all nine pages.
- [ ] Add your own genuine images and confirm you have permission to use them.
- [ ] Test every menu item, page link and contact interaction.
- [ ] Check the site on a phone, tablet and desktop.
- [ ] Add any privacy, cookie, legal or tracking disclosures required by the services you choose to use.

## Technical details

- HTML5, CSS and vanilla JavaScript.
- Static files; no backend or database.
- No build step or package installation.
- The full folder structure must be preserved when hosting.
- The template is supplied as-is; hosting, custom development and ongoing maintenance are not included unless separately agreed.

Thank you for choosing Northline.
