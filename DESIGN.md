---
name: Gluely GTM
description: A campaign replay that connects each contact to a decision and its evidence.
colors:
  paper: "#fff"
  base: "#ffffff"
  text: "#1f1f1e"
  secondary: "#565652"
  muted: "#656561"
  rule: "#ebebe8"
  edge: "#dfdfda"
  soft: "#f4f4f2"
  selected: "#ededea"
  blue: "#2f5fc4"
  rail: "#f7f7f4"
  ready: "#147253"
  amber: "#91520e"
  lookup: "#7144b3"
  hold: "#565652"
  skip: "#99453c"
  charcoal: "#232322"
typography:
  next-step:
    fontFamily: "Kalam, cursive"
    fontSize: "1.19rem"
    fontWeight: 400
    lineHeight: 1.43
  request:
    fontFamily: "-apple-system, BlinkMacSystemFont, system-ui, Helvetica Neue, sans-serif"
    fontSize: "clamp(1.13rem, 1.6vw, 1.47rem)"
    fontWeight: 470
    lineHeight: 1.48
    letterSpacing: "-0.023em"
  headline:
    fontFamily: "-apple-system, BlinkMacSystemFont, system-ui, Helvetica Neue, sans-serif"
    fontSize: "1.95rem"
    fontWeight: 525
    lineHeight: 1.32
    letterSpacing: "-0.037em"
  title:
    fontFamily: "-apple-system, BlinkMacSystemFont, system-ui, Helvetica Neue, sans-serif"
    fontSize: "1.17rem"
    fontWeight: 585
    lineHeight: 1.32
    letterSpacing: "-0.028em"
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, system-ui, Helvetica Neue, sans-serif"
    fontSize: "0.945rem"
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "-0.009em"
  row:
    fontFamily: "-apple-system, BlinkMacSystemFont, system-ui, Helvetica Neue, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: "-0.006em"
  label:
    fontFamily: "-apple-system, BlinkMacSystemFont, system-ui, Helvetica Neue, sans-serif"
    fontSize: "0.79rem"
    fontWeight: 495
    letterSpacing: "-0.008em"
  command:
    fontFamily: "ui-monospace, Menlo, Consolas, monospace"
    fontSize: "0.84rem"
    lineHeight: 1.75
rounded:
  row: "9px"
  decision: "7px"
  button: "8px"
  workbench: "0px"
spacing:
  pad: "28px"
  row: "36px"
  names: "181px"
  buckets: "148px"
components:
  install:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.paper}"
    rounded: "{rounded.button}"
    padding: "7px 15px"
  copy:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.secondary}"
    rounded: "{rounded.button}"
    padding: "7px 13px"
  replay:
    backgroundColor: "{colors.selected}"
    textColor: "{colors.text}"
    rounded: "{rounded.button}"
    padding: "6px 11px"
  pager:
    textColor: "{colors.secondary}"
    rounded: "{rounded.row}"
    size: "30px"
  parameter:
    textColor: "{colors.blue}"
    padding: "1px 0 2px"
  contact:
    textColor: "{colors.text}"
    typography: "{typography.row}"
    rounded: "{rounded.row}"
    padding: "0 12px 0 7px"
  contact-selected:
    backgroundColor: "{colors.selected}"
    textColor: "{colors.text}"
  decision:
    textColor: "{colors.text}"
    rounded: "{rounded.decision}"
    padding: "4px 6px 4px 12px"
  navigation:
    textColor: "{colors.muted}"
  source:
    textColor: "{colors.secondary}"
---

# Gluely GTM design system

## Overview

Open on a five-turn assistant session. Pair each copyable prompt with one example reply and its corresponding file. On smaller screens the file follows the reply. Keep the selected step when switching hosts. Use the blue handwriting for the next action. Label practice data and distinguish a local review packet from sent messages.

In Contacts, edit the hiring window and lookup budget directly in the campaign brief. Follow a contact across the board to see what changed and why.

Keep the roster stable as decisions change. The selected account, its path and its evidence should be easy to connect at a glance.

**Key characteristics**

- The Gluely Capillary mark beside the product name. Use the full app icon in the plugin listing.
- One editable brief above a flat campaign board.
- A fixed roster with one path per contact.
- The draft or explanation beside its source.

## Colors

The active path turns blue. The decision icon and the status in the inspector keep their original color.

Use graphite for names and draft text, warm gray for supporting detail and a slightly darker surface for selection. Follow the system appearance. In dark mode the board uses `#1b1b1b`, the sidebar uses `#222220` and active paths and handwritten notes use `#93b5f7`. Decision labels use darker inks than the paths. The paths in `tools/demo.js` use the following colors before opacity.

| Decision | Actions in the campaign | Label token | Path |
| --- | --- | --- | --- |
| For review | `review` | `ready` | `#49b499` |
| To write | `draft`, `revise` | `amber` | `#eaa452` |
| Lookups | `enrich` | `lookup` | `#9979ce` |
| On hold | `hold` | `hold` | `#96a4bf` |
| Excluded | `skip` | `skip` | `#d8867e` |

## Typography

Use the device’s system font for names, drafts and prompts. Set ages, counts and costs in tabular figures and terminal commands in monospace. Reserve the embedded Kalam font for one next step in blue, such as “Find a newer job post first.” Keep evidence and explanations in system type.

## Layout

At 1060px and wider, place the campaign beside a 184–226px sidebar. Cap the main area at 1310px. The inspector takes 30% of the viewport, with a 350px minimum and a 432px maximum. Fixed name and decision columns leave the center free for the SVG paths.

| Width | Adaptation |
| --- | --- |
| 1060–1249px | Shorten “Signal age” to “Age” and tighten the decision column. |
| 1059px and below | Move the sidebar into the header. Keep the inspector beside the roster down to 900px. |
| 899px and below | Put a selected-contact summary above the roster. Open the same inspector in a bottom dialog up to 560px wide and 85dvh tall. Stack report evidence below the tables with a return link. |
| 704px and below | Move navigation onto a second line. Retain decision labels and counts when hiding icons. |
| 560px and below | Wrap the draft count onto its own line. Use 34px rows and 14px panel padding. |
| 389px and below | Reduce padding to 11px and keep the 109px name column and 85px decision column visible together. |

## Elevation & Depth

Thin rules separate the header, map and evidence on one flat surface. The phone dialog dims the page with `rgb(15 21 41 / 31%)`. There are no drop shadows.

## Shapes

Keep the board flush with the page. Round selected rows and buttons. The phone dialog rounds its two top corners to 20px. Repeat the account’s SVG mark in the roster and inspector.

## Components

**Brief and actions.** Place native selects over blue values with a dashed underline. Hover makes the underline solid. Give installation the highest contrast and use a soft gray fill for the 14-day preview. A 2px keyboard focus ring sits 3px outside most controls and 4px outside the select wrappers.

**Decision map.** Hover or focus traces a path. Activating a row or path opens its evidence. Arrow keys, Home and End move focus through matching rows. Filters dim the other paths. Group counts still cover all 15 contacts. Empty filters offer “All contacts”.

**Inspector.** Lead with the account and its exact decision. Show the draft or reason, then the hiring signal and expandable source. Only drafts marked `review` offer a copy action. In reports, lead with the account, page address or quoted answer.

**Routes and data.** Edit `tools/demo-template.html`, `tools/demo.css` and `tools/demo.js`. Run `python3 tools/build_demo.py` to embed the font, scripts and fictional data in `DEMO.html`.

| Fragment | Data and behavior |
| --- | --- |
| `#demo/codex/drafts` | Choose `claude`, `claude-plugin` or `codex` followed by `brief`, `audience`, `drafts`, `cutoff` or `handoff`. Show the matching skill prefix. Build reviewed files and counts with `practice_run`. The public handoff excerpt omits private workspace identifiers. |
| `#wave/14/75/birch` | Days and cents select one of nine entries in `D.cases`. Each row supplies the action and reason. Join by contact ID to `D.roster` and `D.drafts`. An optional final segment restores a filter or `group-<id>`. |
| `#results` | Read the previous campaign from `D.previous`. Keep pending and unlogged contacts out of completed response rates. |
| `#search` | Read saved pages, answers and citation evidence from `D.search`. Keep missing citation data distinct from a recorded “No”. |
| `#install/project` | Select a command and first prompt from `installers`. The host also accepts `codex`, `claude`, `cursor` and `grok`. |

## Do's and Don'ts

### Do

- **Do** compare changes with the original 30-day, $0.75 case. At 14 days with the same budget, Birch moves to On hold and Alder stays For review.
- **Do** keep the exact action available in the inspector and accessible row text, even when two actions share a destination.

### Don't

- **Don't** reorder contacts when a rule changes or animate paths during keyboard navigation or reduced motion.
- **Don't** let a preview alter recorded outcomes, send messages or spend credits.
