---
name: gtm-enrich
description: "Use for enrichment waterfalls, email verification, vendor comparisons and calculating a campaign's maximum data cost before any paid lookup."
---

# Plan enrichment

Read [operating rules](../gtm/references/operating.md) and [the budget contract](../gtm/references/files.md). Treat every request for enrichment as a decision about a missing field.

1. For each gap, say which routing decision could change. Check available first-party data and known relationships first. An account with a useful introduction may need zero paid data. A blocked or ambiguous person stays out of the vendor plan.
2. Build the order from the operator's providers. Identify what each one bills for, the cap per attempt including verification, what it may receive, when to fall through and when to stop. Use the same currency. For credit pricing ask for the actual credit-to-cost conversion. Use `null` for an unknown ceiling.
3. For email gaps run `G check <wave>`. Inspect the eligible IDs, sum of all possible steps per ID, funded count and amount. A row is eligible for a proposed lookup only with explicit sharing clearance. The helper assumes every step could be billed on each planned row. It does not purchase data. For other fields, apply the same analysis manually and label estimates.
4. To compare providers use a common blinded sample with known current employers. Separate correct current matches, incorrect companies, catch-all, unverified and missing. Report verified net-new matches after overlap, total spend and spend per verified net-new match. Keep a zero denominator undefined. For sequential pricing multiply each quoted price by the number reaching that step.

Return the proposed order, stop conditions, worst-case bill, money remaining, held rows with reasons, and the precise data still needed. If results were supplied, keep their field-level source and date. A found address alone never clears outreach.
