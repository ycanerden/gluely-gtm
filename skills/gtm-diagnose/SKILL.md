---
name: gtm-diagnose
description: "Use when a GTM metric falls, a pipeline breaks, enrichment quality degrades or reports disagree."
---

# Diagnose a GTM drop

Read [operating rules](../gtm/references/operating.md). Get the exact change, denominator, cohort, source, UTC or local window, and last known good run. If the premise is based on rates, recover the underlying counts first. For tracked pilots use [review](../gtm-review/SKILL.md).

Trace one successful and one failing record through the earliest observable divergence.

| Where it breaks | First discriminating check |
|---|---|
| Source → matches | Compare input headers, company joins, duplicate IDs, parent domains and data dates. |
| Matches → eligible | Diff suppression, ownership, age, relationship path and role reasons on the same records. |
| Eligible → verified | Inspect provider errors, catch-all handling, employer changes, overlapping results and credits. |
| Review → actual exposure | Check whether the operator used the packet and whether provider logs joined. Sending is distinct from delivery. |
| Delivered → reply | Verify observation time, bounce and inbox evidence, sender and cohort mix before copying a new angle. |
| Reply → positive → held | Read a small labeled sample. Separate timing, wrong role, unmet qualification, scheduling and no-shows. |
| Search → action | Inspect indexing, page or engine changes, query mix, tracking and CTA individually. |

Rank at most three plausible mechanisms by supporting evidence. Choose the cheapest check that separates the first two. If inputs allow it, run the check and report the before/after counts. Give one narrow repair, a rollback, and a test case. If the original data cannot distinguish causes, say what to capture next. Never improve the metric by silently changing who counts.
