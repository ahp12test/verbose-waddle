
## 2025-02-13 - Legacy Static Templates Need Manual ARIA Auditing
**Learning:** Legacy or static HTML templates using older frameworks (like Bootstrap 3 or FontAwesome) frequently lack essential `aria-label`s on icon-only interactive elements such as mobile navigation toggles and social media links. Since there is no component system, these issues must be fixed across all individual `.html` files.
**Action:** Always perform a manual regex or grep search for `<button` or `<a><i class=` elements without `aria-label` attributes when working with unstructured static site repositories to ensure basic screen-reader accessibility.
