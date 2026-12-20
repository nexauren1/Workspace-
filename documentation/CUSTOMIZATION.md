# Customization Guide

## 1. Page map
- `index.html` — home.
- `product/index.html` — product overview.
- `features/index.html` — feature overview.
- `integrations/index.html` — integration directory layout.
- `pricing/index.html` — pricing cards and billing toggle.
- `solutions/index.html` — solutions overview.
- `solutions/startups/index.html` — startup use case.
- `solutions/teams/index.html` — team use case.
- `security/index.html` — trust and security content structure.
- `resources/index.html` — resource hub.
- `about/index.html` — company story.
- `faq/index.html` — expandable FAQs.
- `contact/index.html` — contact form and details.

## 2. Brand and content
Replace Atlas and OrbitDesk demo branding, all illustrative copy, dashboard data, prices, plan terms, integration categories, security statements, resource links and calls to action. Do not leave fictional customer or company claims on a live site.

## 3. Styling
Edit CSS custom properties at the beginning of `assets/css/styles.css`. Components and responsive breakpoints are organized in the same file. Check text contrast and focus visibility after changing colors.

## 4. Contact details
Edit the `config` object in `assets/js/main.js`. Set a real contact email. The form only creates a `mailto:` message; it is not a server-side form endpoint.

## 5. Pricing toggle
The pricing page uses `data-monthly` and `data-yearly` attributes on each `data-price` element. Update these values and adjacent period labels to match real commercial terms. The toggle changes displayed text only; it does not charge a customer.

## 6. Integrations and security
List only integrations that work. Explain supported capabilities, setup and plan limits. On the security page, publish only policies, controls and certifications that are current and verifiable.

## 7. SEO metadata
Update the title, meta description and Open Graph text in the head of every HTML page. Match metadata to the page's actual content.

## 8. Content quality
Use real product screenshots, permissioned customer logos, verified testimonials and substantiated outcomes only. Do not add made-up reviews, certifications, customer counts or performance statistics.
