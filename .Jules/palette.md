## 2024-05-18 - Missing ARIA labels on Icon-only Navigation and Social Elements
**Learning:** Static HTML portfolios frequently use icon-only elements for responsive menus and social links without accessible names, causing poor screen reader experiences.
**Action:** Always verify mobile toggles (`navbar-toggle`) and social links containing only icons (`fa-*`, `ion-*`) have explicit `aria-label` attributes.
