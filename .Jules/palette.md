## 2024-05-18 - Added ARIA labels to icon-only interactive elements
**Learning:** Found multiple instances of icon-only elements (mobile nav toggles and social links) missing aria-labels. This is a common pattern in static HTML sites relying on standard frameworks like Bootstrap, where screen-reader accessibility isn't built into the default snippets.
**Action:** When working on static HTML templates, always verify all instances of `.navbar-toggle` and `fa-*` icons wrapped in links across all pages to ensure proper ARIA labels are present.
