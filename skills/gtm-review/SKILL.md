---
name: gtm-review
description: "Use to review GTM results, compute conversion denominators, compare cohorts, inspect replies or decide what to test in the next campaign."
---

# Review GTM results

Read [operating rules](../gtm/references/operating.md) and [outcome fields](../gtm/references/files.md). Work from a frozen handoff and event records. Preserve unknowns.

1. Reconstruct the original hypothesis, segment, primary metric and time window. Verify contact IDs and dates. Distinguish handoff, actual action, reply, positive reply and meeting held. An auto-response is different from interest. A booking is different from a meeting held. If intent is unclear, record uncertainty for a human.
2. Run `G review <wave>` using a date at least as late as the last tracking update. Reconcile the review packet to logged and unlogged people. Reconcile logged people to mature, pending and incomplete. Report stale signals at actual contact and unreachable checkpoints. Do not silently drop these records. Blanks in a fully tracked mature window mean no such event was recorded. Missing tracking is its own failure.
3. Start with the primary metric as a fraction. Also explain what the rate excludes. Inspect the raw events when measurement looks surprising. Compare like audiences, routes and time windows only. Flag differences in mix, missing exposure, seasonality or selection. The review count is an operational checkpoint. It proves no lift.
4. Identify one actionable observation and one alternative explanation. If under-observed, improve measurement or fix a demonstrated error. If adequate for the operator's decision, propose one change and the evidence that would reverse it. Use [diagnosis](../gtm-diagnose/SKILL.md) for a broken funnel and [learning](../gtm-learn/SKILL.md) for a correction.

For data without a handoff, do an explicitly retrospective analysis from the supplied source. Do not construct a historical plan after observing its results.
