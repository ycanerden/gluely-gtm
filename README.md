# <img src="assets/icon.png" width="38" height="38" align="absmiddle" alt=""> Gluely GTM

**Run your next campaign with what you learned from the last one.** Gluely’s 13 skills bring targeting, enrichment, outbound, SEO and AI search to your coding assistant. Start with `gtm` and a goal. You can use the skills without the Gluely Mac app.

[Try Claude Code](https://ycanerden.github.io/gluely-gtm/#demo/claude/brief) · [Try Codex](https://ycanerden.github.io/gluely-gtm/#demo/codex/brief) · [Choose your assistant](https://ycanerden.github.io/gluely-gtm/#install) · [Suggest a play](https://github.com/ycanerden/gluely-gtm/issues/new?template=play.yml) · [Discussions](https://github.com/ycanerden/gluely-gtm/discussions)

[![Codex prompt, reply and draft file for a fictional sales campaign](docs/preview.png)](https://ycanerden.github.io/gluely-gtm/#demo/codex/drafts)

## Install

In a project folder with Git and Node.js available, run

```sh
npx skills add ycanerden/gluely-gtm --skill "*"
```

Choose your assistant and **Project**. Review the 13 skills before confirming. Skip the optional `find-skills` offer. The campaign runner uses Python 3.9+ with no extra packages or API keys.

**Build a campaign from scratch.** Open a fresh session in an empty project and [follow the five prompts](https://ycanerden.github.io/gluely-gtm/). With a project install, type this in Claude Code. For Codex, replace `/gtm` with `$gtm`.

```text
/gtm Start Harborline’s practice pilot in gtm-lab. We have a territory handoff checklist for B2B software teams hiring in a second region. Who should we target? How will we measure it?
```

The assistant creates a new `gtm-lab` folder with an empty pilot and fictional inputs. In the same session, [qualify 15 leads](https://ycanerden.github.io/gluely-gtm/#demo/claude/audience), draft the outreach, tighten one rule and [prepare two messages for review](https://ycanerden.github.io/gluely-gtm/#demo/claude/handoff). The website shows example replies. Your assistant’s wording can vary. For a read-only tour, ask it to run the fictional demo. Choose just one installation method per host. If you already have skills named `gtm` or `gtm-*`, [check for conflicts](INSTALL.md) before installing.

<details>
<summary><strong>Prefer a native plugin?</strong> Codex, Claude Code, Cursor and Grok Build</summary>

**Claude Code** · Paste into a Claude Code session.

```text
/plugin install ycanerden/gluely-gtm
```

**Codex CLI** · Run in a terminal.

```sh
codex plugin marketplace add ycanerden/gluely-gtm && codex plugin add gluely-gtm@gluely-plays
```

**Cursor** · In versions with GitHub plugin import, paste into agent chat.

```text
/add-plugin https://github.com/ycanerden/gluely-gtm
```

**Grok Build CLI** · Run in a terminal and review the trust prompt.

```sh
grok plugin install ycanerden/gluely-gtm
```

Use `/gluely-gtm:gtm` for the Claude Code plugin. If Cursor does not accept a GitHub URL, use the project method above.

</details>

<details>
<summary><strong>No Node.js?</strong> Ask your agent to install the skills</summary>

Paste this into your coding agent with the destination project open.

```text
Install Gluely GTM from https://github.com/ycanerden/gluely-gtm using INSTALL.md for this project. Keep existing skills intact. Verify all 13 skills and run the fictional demo.
```

</details>

[Install guide and updates](INSTALL.md) · [Grok Bot chat version](GROK-BOT.md) · [Download ZIP](https://github.com/ycanerden/gluely-gtm/releases/latest/download/gluely-gtm.zip)

## See what changes

[Open the contact map](https://ycanerden.github.io/gluely-gtm/#wave) and read the introduction to Alder. Choose **Try 14 days**. Birch’s 23-day-old job post falls outside the window, leaving two drafts for review. Select any contact to see the draft, source or reason to wait.

The link button copies the current rules, contact and filter. [See the Birch decision](https://ycanerden.github.io/gluely-gtm/#wave/14/75/birch), [inspect a rejected claim](https://ycanerden.github.io/gluely-gtm/#wave/30/75/maple) or [compare the two lookup quotes](https://ycanerden.github.io/gluely-gtm/#wave/30/100/elm/enrich). The demo uses fictional records. It never sends an email or spends a credit.

[Review the previous campaign](https://ycanerden.github.io/gluely-gtm/#results) or [compare search clicks, mentions and citations](https://ycanerden.github.io/gluely-gtm/#search). To try it locally, [download the offline demo](https://github.com/ycanerden/gluely-gtm/releases/latest/download/DEMO.html) or run `python3 gtm.py demo` from a checkout.

## Run a campaign

You can start in plain English. Prefix these requests with the skill selector for your host.

1. **Start.** “Use the product notes I supplied. Set up a private workspace for this company. Pick a pilot where we have a credible reason to contact the buyer.”
2. **Prepare.** “Use this approved export. Prefer an introduction, show who is on hold and cap proposed lookups at $20. Explain what you would ask an enrichment provider for.”
3. **Ship.** “Check the draft claims against sources and prepare a local review packet. Show me what you left out.” The handoff can contain fewer contacts than requested. Refresh your inputs and run `recheck` before using it.
4. **Review.** “Here are the operator's results. How many had the full observation window? What do we know and what remains uncertain?”
5. **Improve.** “Preview the last two weeks as our new hiring-signal rule. Show everyone who moves, including any replacement.” A preview leaves the rule unchanged.
6. **Repeat.** “Make a fresh wave using that brief and my approved corrections. Start with this new roster.” Keep the previous handoff unchanged.

For search work try “Use my Search Console Pages export and saved HTML to pick one fix. Then assess these captured AI answers to the same buyer question. Keep mentions and citations separate.”

## What's in the plugin

| Task | Skills |
|---|---|
| Choose the workflow | [gtm](skills/gtm/SKILL.md) |
| Define the offer and pilot | [gtm-setup](skills/gtm-setup/SKILL.md), [gtm-plan](skills/gtm-plan/SKILL.md) |
| Decide whom to reach and what to spend | [gtm-audience](skills/gtm-audience/SKILL.md), [gtm-enrich](skills/gtm-enrich/SKILL.md) |
| Prepare a human handoff | [gtm-outbound](skills/gtm-outbound/SKILL.md), [gtm-ship](skills/gtm-ship/SKILL.md) |
| Find failures and carry corrections forward | [gtm-review](skills/gtm-review/SKILL.md), [gtm-diagnose](skills/gtm-diagnose/SKILL.md), [gtm-learn](skills/gtm-learn/SKILL.md) |
| Check organic and AI search | [gtm-seo](skills/gtm-seo/SKILL.md), [gtm-geo](skills/gtm-geo/SKILL.md) |
| Turn an operator's method into a contribution | [gtm-capture](skills/gtm-capture/SKILL.md) |

Use `python3 gtm.py plays` to inspect the warm introduction, regional hiring and event follow-up starters. The starter values are editable assumptions. The scripts do not decide if a buyer really qualifies or if a claim is true.

## Improve it with other GTM engineers

[Propose a play without writing code](https://github.com/ycanerden/gluely-gtm/issues/new?template=play.yml). Bring a trigger that worked, a tempting account you skipped and a case with missing evidence. Use invented examples only. Ask `gtm-capture` to prepare a draft before you share it.

[Contributor guide](CONTRIBUTING.md) · [Report a bug](https://github.com/ycanerden/gluely-gtm/issues/new?template=bug.yml) · [Discussions](https://github.com/ycanerden/gluely-gtm/discussions) · [MIT license](LICENSE)

## Data and limits

- Keep private workspaces outside the distributed plugin. Each project defaults to a separate `.gtm/` folder with a local ignore file. Keep one writer at a time. This is plain local storage without access controls or encryption supplied by the toolkit.
- The Python runner never spends credits, sends messages, verifies addresses with providers, publishes or calls external services. Handoff means a reviewable JSON file. The agent may use its own authorized read tools. Data it reads can be processed by that agent's provider.
- The runner accepts structured files. The agent can help map a CRM export. Keep permissions, opt-outs, ownership, prior contact, claims and source dates current. Mechanical checks do not replace operator review.
- [Optional relationship sources](skills/gtm/references/connections.md) can provide an initial shortlist. The runner also reads saved account rankings locally. Every candidate still needs verification.
- Hard rules are scoped to a company and play. Notes and search decisions need an agent or operator to interpret them. No model is retrained. No rules move between clients automatically.

[Work through both waves](docs/first-run.md) · [File contracts](skills/gtm/references/files.md) · [Search inputs](skills/gtm/references/search.md) · [Contribute a play](CONTRIBUTING.md)

Gluely GTM is an independent implementation inspired by the workflow structure of [Lauren Tan’s Pstack](https://github.com/cursor/plugins/blob/main/pstack/README.md). It has no Pstack dependency.
