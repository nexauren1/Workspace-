# Core UI — Web Component Library

Core UI is a lightweight, dependency-free front-end component library for modern web products. It includes reusable CSS components, design tokens, small vanilla JavaScript helpers, documentation and a responsive dashboard example.

## Quick start

Copy the `src/` directory into your project and include:

```html
<link rel="stylesheet" href="src/core-ui.css">
<script defer src="src/core-ui.js"></script>
```

Keep `tokens.css` beside `core-ui.css`; the latter imports it with a relative path. No package manager, bundler or runtime dependency is required.

## Included

- Design tokens for color, typography, spacing, radius, borders and elevation.
- Buttons, cards, badges, alerts, avatars, progress indicators and empty states.
- Text inputs, selects, textareas, checkboxes, radio buttons and switches.
- Tabs, breadcrumbs, dropdown menus, pagination and mobile menu helper.
- Native dialog triggers, toast notifications, tooltips and accordions.
- Data tables, statistic cards and loading skeletons.
- Light and dark themes, docs and responsive analytics dashboard example.

## Technical scope

HTML5, CSS3 and vanilla JavaScript. The helper script provides theme persistence, tabs with arrow-key navigation, native dialog triggers, toasts, mobile menu toggles and copy helpers. It makes no network requests and collects no analytics.

This is a front-end kit, not a backend or complete application. It does not include authentication, APIs, databases, payment processing, analytics collection, form submission, CMS features or hosting. Example metrics are fictional.

See `docs/` for setup and customization guides.
