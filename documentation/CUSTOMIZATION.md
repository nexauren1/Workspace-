# Customization Guide

## 1. Replace the fictional identity
The business name “Northline” and the consulting copy are demonstration content. Replace all brand references, headings, paragraphs, service labels and footer text in the HTML files. Do not leave fictional company claims on a live website.

## 2. Edit each page
- \`index.html\`: home page.
- \`about/index.html\`: business introduction and principles.
- \`services/index.html\`: service overview.
- \`services/business-strategy/index.html\`: first service detail page.
- \`services/digital-presence/index.html\`: second service detail page.
- \`services/operations/index.html\`: third service detail page.
- \`process/index.html\`: project process.
- \`faq/index.html\`: common questions.
- \`contact/index.html\`: contact details and form.

Each HTML page has its own title, meta description and Open Graph tags. Update them individually to match the page content.

## 3. Configure email
Open \`assets/js/main.js\` and edit \`SITE_CONFIG.contactEmail\`. Replace the sample address with an inbox you actively monitor. Until you configure a real address, the form will not open a mail draft.

The form creates a \`mailto:\` link. It does not send messages to a server, save submissions or confirm delivery. For server-side submissions, connect a separate secure form provider or backend and update the interface and privacy disclosures.

## 4. Configure WhatsApp
Set \`SITE_CONFIG.whatsappNumber\` in \`assets/js/main.js\` to an international number with country code and digits only. Use 8–15 digits. Leave it empty to keep the WhatsApp link hidden. Test the link on a phone.

## 5. Change colours and layout
Edit the CSS custom properties in \`assets/css/styles.css\`. Multi-page components and responsive layouts are in \`assets/css/pages.css\`. Check text contrast after changing any colour.

## 6. Change the favicon
Replace \`assets/images/favicon.svg\`. Keep the file path or update the favicon link in every HTML page.

## 7. Rename URLs safely
Each page folder contains \`index.html\`; this creates a clean directory URL on standard static hosts. If you rename or move a folder, update all links in all pages. Keep the shared asset paths correct for each folder depth.

## 8. Content integrity
Use genuine company details. Publish only services, qualifications, prices, guarantees and policies that are accurate and current. Use testimonials only with authentic permission-based feedback. Do not invent clients, endorsements, awards or statistics.
