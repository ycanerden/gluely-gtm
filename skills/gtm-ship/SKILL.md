---
name: gtm-ship
description: "Use for launch readiness, outbound QA, shipping a GTM pilot, stopping a risky launch or creating a local handoff for a human."
---

# Prepare a GTM handoff

Read [operating rules](../gtm/references/operating.md). “Ship” here means preparing a local artifact a person can inspect.

If an existing handoff is about to be used, refresh the operator-provided eligibility facts and run `G recheck <wave>`. It only redisplays unchanged, still-eligible drafts from that original subset, withholding contacts already logged. Report all differences. Never use a stale packet to bypass a hold.

1. Identify the company, wave, target, contact window and measurement owner. Reconcile source counts with `G check <wave>`. Confirm the operator supplied current suppression, account ownership, channel eligibility and limits. State any missing checks. Read the capacity warnings. If the cohort cannot reach its checkpoint, label it a feasibility sample, and never quietly change the target after seeing outcomes. Judge the reasons, not just the counts.
2. Manually compare every proposed pilot message with its source and proof, including addressee, route, company and date. Scrutinize one exclusion. Reject a misattributed quote even if the script passed it. Check the actual CTA, working destination if any, tracking plan, reply owner and stop conditions. Never substitute a different contact just to fill the batch.
3. Present the exact proposed subset and what is missing. For an audit, stop here. If a local handoff was requested and this subset is defensible, run `G handoff <wave> --expect <revision-from-check>`. It writes one private JSON packet containing only the review subset. Recheck a changed revision. Existing handoffs are frozen. Use a new wave for a changed audience.
4. Return the local path, count, excluded reasons, review owner and first date that a logged contact could mature. Mark the status as human review required. New opt-outs, ownership changes or stale evidence require a fresh check before anyone acts on a historical packet.

When there is no eligible subset, return a hold with the smallest repair. For a search play hand off a page diff, evidence, technical review, measurement window and rollback plan using the [search worksheet](../gtm/assets/search-test.md). No posting, uploading, spending or sending.
