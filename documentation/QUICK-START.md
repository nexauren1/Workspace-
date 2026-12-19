# Quick Start

## 1. Preview the template
1. Download and extract the template package.
2. Keep every folder in its original location.
3. Open \`index.html\` in a browser.
4. Open the other page folders to preview About, Services, the service detail pages, Process, FAQs and Contact.

## 2. Change the demo business
1. Search the HTML files for \`Northline\` and replace the demo brand name.
2. Replace all example paragraphs, headings and service descriptions with accurate information.
3. Do not add made-up testimonials, awards, customer logos, metrics or case studies.
4. Keep each page's main heading and page purpose distinct.

## 3. Configure contact details
Open \`assets/js/main.js\` and edit the \`SITE_CONFIG\` object:

- Set \`contactEmail\` to an email address you monitor.
- Set \`whatsappNumber\` to an international number with country code and digits only, or leave it empty.

The form uses \`mailto:\`. It opens the visitor's email application; it does not transmit or store a message on a server.

## 4. Customize the design
- Edit CSS variables near the top of \`assets/css/styles.css\`.
- Use \`assets/css/pages.css\` for page-specific layouts.
- Replace \`assets/images/favicon.svg\` with your own SVG favicon.
- Keep the shared header and footer consistent on every page.

## 5. Understand the URLs
Each page lives in a folder with an \`index.html\` file. For example:
- \`about/index.html\` becomes \`/about/\`
- \`services/index.html\` becomes \`/services/\`
- \`services/business-strategy/index.html\` becomes \`/services/business-strategy/\`

When moving or renaming folders, update every navigation and footer link that points to them.

## 6. Update SEO page by page
Every page has its own \`<title>\`, meta description and Open Graph title/description. Replace these with concise, accurate summaries of that particular page. Do not promise search rankings. Google may rewrite title links and snippets and must recrawl updated pages.

## 7. Publish and test
1. Upload the complete folder structure to a static web host.
2. Keep all asset paths and nested page folders intact.
3. Test every navigation link, card, email link and form.
4. Check phone, tablet and desktop widths.
5. Test keyboard navigation and reduced-motion preferences.
6. Set the correct production domain and update any domain-specific canonical or sitemap files you choose to add.

## Important limitations
This is a static front-end template. It does not include a CMS, database, login, bookings, payments, analytics or server-side form delivery. Review the product facts file before making a sales listing.
