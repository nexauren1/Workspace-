# Quick start

1. Copy `src/tokens.css`, `src/core-ui.css` and `src/core-ui.js` into your project.
2. Link the stylesheet in the document head.
3. Load the script with `defer` before the closing body tag.
4. Compose semantic HTML elements with the documented `cu-` classes.

```html
<link rel="stylesheet" href="src/core-ui.css">
<script defer src="src/core-ui.js"></script>
<button class="cu-btn">Save changes</button>
<button class="cu-btn cu-btn--secondary">Cancel</button>
```

Keep `tokens.css` beside `core-ui.css`; no build step is required.
