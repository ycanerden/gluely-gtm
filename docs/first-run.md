# Take a campaign through two waves

For a blank pilot, open the [Claude Code](https://ycanerden.github.io/gluely-gtm/#demo/claude/brief) or [Codex](https://ycanerden.github.io/gluely-gtm/#demo/codex/brief) walkthrough. In the same session paste each prompt in order. The first turn runs `python3 gtm.py practice --save gtm-lab` from a checkout or its installed equivalent. It creates a new fictional workspace with an empty pilot, a 15-row export and one draft to audit. [Read the exact steps](../skills/gtm/references/practice.md). The assistant writes the other three drafts. Compare the decisions with the examples and inspect your local handoff before doing anything else.

## Explore a completed example

Run these commands from the toolkit directory. Use Python 3.9 or later. This walkthrough touches only a **new fictional directory**. If `gtm-demo` already exists, choose another name and use it consistently.

## Find the decision

```sh
python3 gtm.py demo --save gtm-demo
python3 gtm.py -w gtm-demo status
python3 gtm.py -w gtm-demo review first-wave
python3 gtm.py -w gtm-demo check next-wave
```

Read one candidate and one exclusion. The introduction at Alder comes before the other route at the same company. The revenue claim in Maple's draft lacks support. Dune fits the proposed budget. Elm would take the maximum to $1 against a $0.75 ceiling. No credits are spent.

The review shows one held meeting among four fully tracked contacts. Estuary is pending, and Field has no logged contact. The six-person handoff cannot reach its original eight-contact review point. The review also flags the signal that became too old before anyone acted.

## Try changing one rule

```sh
python3 gtm.py -w gtm-demo preview next-wave --rule max_signal_days --value 14 \
  --why "Prefer recent hiring signals" --evidence "operator:pilot-debrief"
```

Birch moves from review to hold. The preview should show no other selection changes. The cost stays the same. To inspect without changing the rule, stop here.

If you decide to keep that **fictional** correction, replace `PREVIEW_ID` with the top-level `preview` value you just read. Use the same calendar day and text. This command records the example reviewer's decision in the sample only.

```sh
python3 gtm.py -w gtm-demo keep next-wave --rule max_signal_days --value 14 \
  --why "Prefer recent hiring signals" --evidence "operator:pilot-debrief" \
  --expect PREVIEW_ID --by "Demo reviewer"
python3 gtm.py -w gtm-demo recall --play new-territory
python3 gtm.py -w gtm-demo check next-wave
```

You should see two drafts for human review and a 14-day maximum signal age. An accepted preference changes future checks for this play. It does not change the first wave or prove a better conversion rate.

## Freeze the checked subset

If you want a sample handoff, read a returned message alongside its source and proof. Replace `CHECK_REVISION` with `revision` from the **latest** check. The packet does not go to any provider.

```sh
python3 gtm.py -w gtm-demo handoff next-wave --expect CHECK_REVISION
python3 gtm.py -w gtm-demo recheck next-wave
python3 gtm.py -w gtm-demo new third-wave --from next-wave
python3 gtm.py -w gtm-demo status
```

Look inside `gtm-demo/campaigns/third-wave/`. The play definition is reusable. The audience and outcomes contain headers only. The new draft file is empty. The lesson is in the workspace so it can be applied when fresh records arrive. [How to reverse a correction](../skills/gtm/references/learning.md).

## Check the buyer's question

```sh
python3 gtm.py seo gtm-demo/search/pages.csv
python3 gtm.py inspect gtm-demo/search/territories.html --url https://harborline.example/territories
python3 gtm.py geo gtm-demo/search/answers.csv --brand Harborline --domain harborline.example
```

The page has 12 clicks on 1,200 impressions, and a saved copy has a noindex flag. Check actual deployment dates before attributing one observation to another. The fictional answers yield two brand mentions in four runs and one citation in three runs with known links.

## Start fresh for an actual company

Ask the installed agent to set up a private workspace in the appropriate project, or use these equivalent commands from the toolkit directory. Replace the path and company. Do not copy the demo as a starting customer database.

```sh
python3 gtm.py plays
python3 gtm.py plays warm-intro
python3 gtm.py -w "/path/to/project/.gtm" init --company "Your company"
python3 gtm.py -w "/path/to/project/.gtm" new wave-01 --template warm-intro
```

Fill the [company, brief and roster](../skills/gtm/references/files.md) from approved records. The starters do not supply a target audience, provider or spend authority. Then ask the agent to check the wave. For a second client, create a separate private folder.
