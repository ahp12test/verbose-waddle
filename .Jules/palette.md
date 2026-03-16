## 2024-03-16 - Add ARIA Labels to Navigation Toggles
**Learning:** The mobile navigation toggles (hamburger menu) across all HTML files lack an `aria-label` attribute, making them inaccessible to screen readers, as they only contain icon bars and an empty `<span class="sr-only">`. Adding `aria-label="Toggle navigation"` ensures screen reader users understand the button's purpose.
**Action:** Add `aria-label="Toggle navigation"` to the `.navbar-toggle` buttons in all main HTML files to improve accessibility.
