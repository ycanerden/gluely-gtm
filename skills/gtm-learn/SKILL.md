---
name: gtm-learn
description: "Use when a GTM operator corrects an account decision or message, wants to remember a lesson for the next campaign, or asks to undo a rule."
---

# Replay a GTM correction

Read [operating rules](../gtm/references/operating.md) and [the correction procedure](../gtm/references/learning.md). The goal is to make the next run behave differently for a known reason.

Separate three things. A factual correction belongs in the source record. A preference or repeated failure may justify a play rule. An observed rate is a hypothesis until alternatives are tested. Do not broaden an individual opt-out into an industry rule. Update the project's suppression record when explicitly asked to preserve a block.

For a proposed rule, state its narrowest scope, the observation that prompted it, and one example where it should leave behavior alone. Run `G preview` on the same roster. Inspect both removed and newly selected rows and any change in maximum spend. A rule can release a pilot slot to someone unexpected. Show the difference in plain language.

A preview is read-only. Keep a correction only when the person explicitly accepts its scope and impact. Record their chosen reviewer label and evidence, use the matching preview ID, rerun the check and verify the example and counterexample. If the person only wants advice or an experiment, leave it proposed. For search and other qualitative lessons use [the decision note](../gtm/assets/decision.md), preserving an evidence link and date for the next run.
