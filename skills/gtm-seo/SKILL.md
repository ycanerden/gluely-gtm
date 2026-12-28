---
name: gtm-seo
description: "Use for organic search audits, technical SEO, Search Console analysis, content decisions and measurable page experiments."
---

# Audit search demand

Read [operating rules](../gtm/references/operating.md) and [search inputs](../gtm/references/search.md). Start with an actual buyer question and the next step a good answer should make easier.

1. With an English Pages export run `G seo "<pages.csv>"`. Match a page to its top queries, geography, device, brand mix and date range if available. The file's position bands only prioritize inspection. A low CTR alone cannot identify the cause. Without an export give an explicitly qualitative assessment.
2. With saved HTML run `G inspect "<page.html>" --url "<canonical candidate>"`. For authorized public URLs inspect live status, crawl access, indexing evidence, rendering, canonical, title, H1, internal links and snippet eligibility as available. Mark each unverified surface. Check if a noindex flag is intentional before proposing to change it.
3. Compare the buyer's actual decision with what the page answers above the fold. Cite a passage and its source. Pick the narrowest fix, such as a missing comparison criterion, an unsupported promise, a weak internal path or an unclear CTA. Prefer improving an existing useful page over creating near-duplicates.
4. Return a ranked finding with expected mechanism, a concrete edit, an acceptance check and how to roll it back. Use [the worksheet](../gtm/assets/search-test.md) for a sustained experiment. Track qualified actions separately from traffic. If AI visibility matters, reuse the same buyer question in [GEO](../gtm-geo/SKILL.md).

Do not guarantee ranking or traffic. Avoid site-wide changes from a single snapshot. Where current platform behavior matters use the official sources linked in the search guide.
