---
name: gtm-geo
description: "Use for GEO, AEO, generative search visibility, AI answer benchmarking or citation audits."
---

# Measure AI search visibility

Read [operating rules](../gtm/references/operating.md) and [search inputs](../gtm/references/search.md).

Build a small, fixed panel of unbranded buyer questions from evidence such as sales calls, support requests or query data. Include a category question, a constraint that matters for purchase and a comparison. Keep branded prompts as a separate positive control. Never generate an answer and present it as an engine observation.

For supplied captures run `G geo "<answers.csv>" --brand "<brand>" --domain "<host>"`. Preserve engine, exact model label, retrieval mode, locale, date, exact question and a unique capture reference. Hold the setup fixed across repeats. If captures are absent, produce the collection sheet and next test only. Do not consume paid credits.

For each group show mention count over observed answers and citation count over runs with known citation metadata. A mention, a link and a recommendation are three different observations. Inspect whether each link supports the actual claim. Spot-check false positives from name collisions. Track competitor sources and disagreement between repeats. Missing metadata stays missing.

Propose one sourceable improvement to a real page, such as a dated measurement, comparison table, definition or worked example. Cite the passage that supports it. Re-run the same panel after the page is available. Report observed movement separately from qualified visits and business outcomes. A handful of answers cannot establish general visibility. Do not promise citations.
