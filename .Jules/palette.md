
## 2025-03-27 - Icon-only element accessibility in static site
**Learning:** In a multi-page static HTML site without a component system, common UX elements like icon-only navigation toggles and footer social links are duplicated across many files, and often lack essential screen reader contexts (`aria-label`s).
**Action:** When auditing static template repositories, use a custom script (e.g. via python's `glob` and binary file modes) to safely append `aria-label`s across all duplicated HTML instances to ensure accessibility consistency without corrupting CRLF endings or polluting git history.
