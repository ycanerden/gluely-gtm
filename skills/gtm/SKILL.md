---
name: gtm
description: "Use for go-to-market engineering, launching or improving a campaign, or a request to run Gluely. Route to the right play for targeting, enrichment, outbound, search visibility, diagnosis or learning. Excludes Google Tag Manager."
---

# Gluely GTM

Start with the business decision. If the user asks for an audit, explanation, or preview, keep it read-only. Work from the current project and supplied material. No past agents, private playbooks, external accounts or legacy CLI are assumed.

**Guided practice** · For the Harborline practice pilot or its follow-ups in `gtm-lab`, follow [the five practice turns](references/practice.md) instead of the full demo. Work one requested step at a time. Never use live records in practice.

**First use** · An explicit request to try the toolkit with examples means run `python3 "<this skill directory>/scripts/gtm.py" demo --json`. Explain one held row, one draft, one cost and the before/after of the proposed correction. State that the case is fictional. With no shell, walk through [the sample](references/sample.md) and label it a walkthrough. Never mix sample and live records. If a specific workspace or real files were named, work from them even when the user says “show me”.

**Real work** · Read [operating rules](references/operating.md). Use the file paths relative to this SKILL.md, including the sibling skills. Read only the chosen playbook and the specialists it calls. If the person names a single task, go directly to that specialist.

| Request | Start here |
|---|---|
| New company, incomplete setup, or switch projects | [Set up](../gtm-setup/SKILL.md) |
| Turn an offer or goal into a live-ready campaign plan | [First campaign](playbooks/launch.md) |
| Work the people we know, clean a list, find an intro | [Network first](playbooks/network.md) |
| Buy missing data or improve a waterfall | [Enrichment](../gtm-enrich/SKILL.md) |
| Write or edit messages only | [Outbound](../gtm-outbound/SKILL.md) |
| Check a sample, ship or hand off | [Ship](../gtm-ship/SKILL.md) |
| A funnel broke, response dropped, or data disagree | [Diagnose](../gtm-diagnose/SKILL.md) |
| A campaign ended, learn from outcomes, run it again | [Next wave](playbooks/iterate.md) |
| Remember a correction or undo a rule | [Learn](../gtm-learn/SKILL.md) |
| Search demand, SEO, citations, GEO or both | [Search visibility](playbooks/search.md) |
| Turn an operator's method into a reusable play | [Capture](../gtm-capture/SKILL.md) |

Use the narrowest route that resolves the decision. A request to “run outbound” can end with zero eligible people. A request to “ship” produces a local human review packet. Never contact anyone, spend credits, publish or update an external system through this stack.

Conclude with the decision, one concrete example, evidence or a file path, and the next unresolved choice. Mark what actually ran and what remains a proposal. Use rates with denominators. Do not recite workflow names to the user.
