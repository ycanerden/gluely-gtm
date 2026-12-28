---
name: gtm-capture
description: "Use to interview a GTM engineer about a repeatable motion or package a community contribution with a realistic failure case."
---

# Capture an operator play

Read [operating rules](../gtm/references/operating.md) and [the play template](../gtm/assets/play.md). Ask about the last actual run, including a person they left out. A testimonial without decisions is insufficient.

1. Reconstruct the starting signal, input fields and constraints. Ask what changed a decision, which step cost money, which judgment required a person, what they measured and where the numbers came from.
2. Separate reusable logic from vendor syntax, local thresholds and customer facts. Translate the crucial decision into a check another engineer can apply with a spreadsheet or different provider. State fallback behavior when evidence is missing.
3. Build a fictional example that should proceed, a near-miss that should stop, and an ambiguous case. Include expected actions and reasons. Ask a second operator to run the cases without being told the expected answer when collaboration is available. Use a written test plan if it is not.
4. Deliver the draft play, routing trigger, sample files, expected outputs, boundaries and a short report of what was actually tested. A real failure should become a replayable fixture. Preserve attribution only with permission.

Keep all real CRM data, exact customer quotes, keys, company rules and nonpublic records in the private project. Produce a separate shareable draft with invented companies and .example domains. Never post, message or open a pull request on the user's behalf as part of this skill.
