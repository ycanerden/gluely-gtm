---
name: gtm-setup
description: "Use to start a new GTM workspace, resume an existing one or identify which company and offer a campaign belongs to."
---

# Set up a GTM workspace

Read [operating rules](../gtm/references/operating.md). Work in the user's project. The tool location is independent of the working directory.

1. Look for an explicitly selected workspace or the project's `.gtm/company.json`. If present, run `G status`. Confirm its identity against the request. Reuse its offer, evidence, recent plays and active decisions. Never merge companies on name similarity. Ask which workspace to use only when identity is ambiguous.
2. For a new campaign project, use the product material the user supplied or authorized. Extract what a buyer receives, who has this problem, one concrete trigger, the alternative they use today and one verifiable proof. Mark every unknown. Identify the smallest missing fact that changes the plan. Avoid asking for a questionnaire.
3. When the task calls for local setup, use `G init --company "Company"` in a new directory. Follow [the company file contract](../gtm/references/files.md). Save only confirmed claims. Keep guesses in a working brief. If an offer or audience is unclear, drafting an interview question or a test of demand may be more useful than outreach.
4. Identify available sources and whether you can read them. Record the date of the latest suppression check in the team's working notes. An empty suppression file alone is insufficient evidence of eligibility. If relevant, see [optional data connections](../gtm/references/connections.md).

Return a short card with the workspace, offer, proof and date, tentative buyer and the next useful action. No existing campaign is required for a search audit or the demo.
