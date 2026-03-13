## 2024-03-13 - [Navigation and Links Accessibility]
**Learning:** This static HTML portfolio was missing aria-labels on navigation toggles (screen readers only read an empty `.sr-only` span) and social icon-only links (e.g., LinkedIn).
**Action:** When working on similar static template sites, proactively check hamburger menu buttons and footer social links for proper aria-labels and target="_blank" security (rel="noopener noreferrer").
