# Northline — Multi-page Corporate Website Template

A responsive, multi-page HTML template for consultancies and professional service businesses. Northline is fictional demo branding; all copy is illustrative and must be replaced before a real business launch.

## Product facts

- **Format:** Static HTML, CSS and vanilla JavaScript.
- **Pages:** Home, About, Services, three individual service pages, Process, FAQs and Contact.
- **URL structure:** Each page has its own folder and \`index.html\`, so pages use readable directory URLs such as \`/about/\` and \`/services/business-strategy/\`.
- **Dependencies:** No framework, package manager, build step, external font, icon library or JavaScript library is required.
- **Assets:** Original CSS/SVG visual elements and a local SVG favicon. No stock photography is bundled.
- **Contact:** Email-app handoff using \`mailto:\`; the form does not send to a server, store submissions or guarantee delivery.
- **Optional WhatsApp:** A link appears only after a valid international number is configured in \`assets/js/main.js\`.
- **Not included:** CMS, admin panel, database, login, booking, payments, analytics, newsletter service, hosting, domain registration or server-side form processing.

## Included pages and URLs

| Page | URL path |
|---|---|
| Home | \`/\` |
| About | \`/about/\` |
| Services overview | \`/services/\` |
| Business strategy | \`/services/business-strategy/\` |
| Digital presence | \`/services/digital-presence/\` |
| Operations & growth | \`/services/operations/\` |
| Process | \`/process/\` |
| FAQs | \`/faq/\` |
| Contact | \`/contact/\` |

The paths above are relative to the website root. When hosted as a GitHub Pages project site, the repository prefix appears before them.

## Files

- \`index.html\` — Home page.
- \`about/index.html\`, \`services/**/index.html\`, \`process/index.html\`, \`faq/index.html\`, \`contact/index.html\` — Individual page documents.
- \`assets/css/styles.css\` — Shared design system.
- \`assets/css/pages.css\` — Multi-page layouts and responsive page components.
- \`assets/js/main.js\` — Mobile navigation, contact handoff, optional WhatsApp link and subtle motion.
- \`assets/images/favicon.svg\` — Editable favicon.
- \`documentation/QUICK-START.md\` — Installation and launch checklist.
- \`documentation/CUSTOMIZATION.md\` — Editing and configuration guide.
- \`PRODUCT-FACTS.md\` — Accurate feature and limitation summary.
- \`LICENSE.txt\` — Single-site product license text.

## Quick start

1. Download and extract the product package.
2. Keep the folder structure intact.
3. Open \`index.html\` in a browser to preview the home page.
4. Open the other folders to inspect their pages.
5. Read \`documentation/QUICK-START.md\` before publishing.

## Contact form limitations

The contact form validates required fields and creates a \`mailto:\` link. It opens the visitor's default email application with the message prepared. The visitor must review and send it. This static website has no server, database or form endpoint, and cannot confirm that an email was sent. For direct form delivery, connect a separate provider or backend and update the privacy information.

## Honest-content checklist

- Replace the fictional Northline branding and all example copy.
- Do not publish fictional testimonials, client logos, awards, statistics or case studies.
- Describe only services you actually provide.
- Replace \`hello@example.com\` and test the email handoff.
- Configure WhatsApp only with a verified number.
- Update every page's title, meta description and Open Graph copy.
- Check every navigation link and test at phone, tablet and desktop widths.
- Add your own privacy, legal, cookie or tracking disclosures if your final site uses tools that require them.

## Public preview notice

This GitHub repository is public and its source files can be inspected or cloned by anyone. Treat it as a preview/demo repository, not a protected customer download. Do not advertise the source code as exclusive or access-controlled. Provide the buyer package separately through the chosen sales platform, and make sure its contents and version match the product listing.
