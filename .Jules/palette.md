## 2025-03-24 - Added aria-labels to icon-only buttons
**Learning:** Found an accessibility issue pattern specific to this app's components: icon-only buttons like the mobile navigation toggle and social media links in the footer were missing `aria-label` attributes across all duplicated static HTML files.
**Action:** When working on duplicated static HTML projects without a component system, ensure accessibility improvements like `aria-label` additions are applied systematically across all `.html` files in the repository.
