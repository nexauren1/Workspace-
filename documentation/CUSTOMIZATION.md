# Customization Guide

This template uses plain HTML, CSS and JavaScript. You can edit it with any text editor. No package manager or build step is required.

## 1. Change the business identity

Open index.html.

- Replace every visible occurrence of Northline with your business name.
- Update the hero heading and paragraph to explain what your business does.
- Rewrite the About, Services, Why Us and Process sections.
- Replace the sample FAQ answers with accurate information about your business.
- Update the footer description and copyright name.

The word Northline is demo content, not a required product name.

## 2. Change the contact email

Open assets/js/main.js and find SITE_CONFIG near the top.

Set contactEmail to your real business email address, for example:

    contactEmail: "contact@yourbusiness.com"

The email must be valid and monitored. The contact links and contact form use this setting.

The form opens the visitor's email application. It does not deliver messages to a server.

## 3. Set your WhatsApp number

Open assets/js/main.js and set whatsappNumber inside SITE_CONFIG. Use the international number format with country code and digits only. Do not include spaces, plus signs or punctuation. The WhatsApp link appears automatically when the number contains 8 to 15 digits. Test it on a phone before publishing. Leave the value empty to keep the link hidden.

## 4. Change colors

Open assets/css/styles.css and edit the variables near the top inside :root.

- --paper controls the warm page background.
- --ink controls dark text and dark sections.
- --lime controls the bright accent.
- --blue controls links and secondary highlights.
- --muted controls paragraph text.

Keep contrast strong enough for text to remain readable.

## 5. Replace the sample testimonials

The two testimonial cards contain fictional sample copy and sample identities. They are clearly marked in the website. Replace them with genuine feedback only when you have permission to publish the quote and person's name. Otherwise, remove the testimonial section.

## 6. Update the favicon and search metadata

Replace assets/images/favicon.svg with your own SVG icon. Keep the file path unchanged or update the link in the head of index.html.

In index.html, update the page title, meta description and Open Graph title and description. Use a concise, accurate description of your own business.

## 7. Publish the website

Upload index.html and the complete assets folder to the root of your static hosting space. Keep the folder structure intact. Open the published URL on a phone and desktop and test every navigation item, button, email link and form field.

## 8. Contact form limitations

The current contact form uses a mailto hand-off. A visitor's email application may not be configured, and the website cannot confirm that an email was sent. For reliable form delivery, connect a form provider or your own secure backend and update the form message and privacy information accordingly.