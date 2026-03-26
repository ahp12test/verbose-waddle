## 2026-03-26 - Screen Reader Hints for Icon-Only Links
**Learning:** Empty `<span>` tags (e.g., `<span class="sr-only"></span>`) in interactive elements like navbar toggles fail to provide context to screen readers, and icon-only links (like social media links) without `aria-label`s are completely opaque to assistive technologies.
**Action:** Always ensure `.sr-only` elements contain descriptive text (e.g., "Toggle navigation") and explicitly add `aria-label` to icon-only `<a>` or `<button>` tags.
