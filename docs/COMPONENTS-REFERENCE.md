# Component reference

| Area | Class / pattern | Purpose |
| --- | --- | --- |
| Buttons | `.cu-btn`, `.cu-btn--secondary`, `.cu-btn--outline`, `.cu-btn--ghost`, `.cu-btn--danger`, `.cu-btn--success` | Actions |
| Sizing | `.cu-btn--sm`, `.cu-btn--lg`, `.cu-btn--icon` | Button sizes |
| Cards | `.cu-card`, `.cu-card__header`, `.cu-card__body` | Content surfaces |
| Forms | `.cu-field`, `.cu-label`, `.cu-hint`, `.cu-input`, `.cu-select`, `.cu-textarea` | Data entry |
| Choice | `.cu-check`, `.cu-radio`, `.cu-switch` | Selection |
| Status | `.cu-badge`, `.cu-alert` | Status and feedback |
| Data | `.cu-table`, `.cu-stat`, `.cu-progress`, `.cu-avatar`, `.cu-skeleton` | Information display |
| Navigation | `.cu-tabs`, `.cu-breadcrumbs`, `.cu-pagination`, `.cu-menu` | Wayfinding |
| Empty state | `.cu-empty`, `.cu-empty__icon` | No-content guidance |
| Overlay | `.cu-dialog`, `.cu-toast`, `.cu-tooltip` | Dialog, toast and tooltip |

## JavaScript data attributes
- `data-cu-theme-toggle`: toggle and persist light/dark preference.
- `data-cu-tabs`: enables tab selection and arrow-key navigation.
- `data-cu-dialog-open="#dialog-id"`: opens a native dialog.
- `data-cu-dialog-close`: closes the nearest dialog.
- `data-cu-toast-trigger`: displays a toast in an element with `data-cu-toast-region`.
- `data-cu-toast-message`: optional toast text.
- `data-cu-menu-toggle="#menu-id"`: toggles the target element's hidden state.
- `data-cu-copy="#element-id"`: copies text from a target element where Clipboard API is available.

The helper does not submit forms, persist application records or make network requests.
