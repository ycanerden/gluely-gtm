# Workspace file guide

A workspace is a local directory for one company, with a single writer. UTF-8 files, CSV headers exactly as shown, JSON with no duplicate keys. Store it privately. Its `.gitignore` is a convenience, never access control. Use one stable, pseudonymous contact ID per person across waves. Keep addresses in the operator's system. There is no need to put emails or phone numbers in these examples.

## Company and policy

`G init --company "Example"` creates `company.json`, `blocks.csv`, `lessons.json` and `campaigns/`. Leave `schema` and `workspace_id` as generated. Edit the offer, voice and proof fields. The following is an invented fragment, not a complete company file.

```json
{
  "offer": "A checklist for handing open accounts to a new sales rep.",
  "voice": "Short and concrete. Make it easy to decline.",
  "proof": {
    "list-v1": {
      "text": "The checklist covers open deals, owners and next steps.",
      "source": "product:checklist-v1",
      "on": "2026-03-15"
    }
  }
}
```

`blocks.csv` has `kind,value,source`. Use `id` with a stable contact ID, or `domain` with an exact company host. Include a provenance reference. Refresh it from the operator's suppression source. An ID flagged as opted out in another wave of this workspace is also skipped. Do not clear an objection to enable a run. Domains are lowercased and stripped of www and a trailing dot. Parent and subsidiary relationships require separate verification.

## A pilot

Run `G plays` to see starter plays. Use `G plays warm-intro` to inspect one. Use `G new north-01 --template warm-intro`, `G new north-01` or `G new north-02 --from north-01`. The latter copies the prior brief only. The `play` field is the reusable motion. Choose a new play when the decision context changes. Each wave is a separate folder under `campaigns/`. Campaign and contact IDs are lowercase letters, digits, hyphens or underscores, starting with a letter or digit.

The generated `brief.json` shows all fields. These example values are editable assumptions.

```json
{
  "play": "new-territory",
  "hypothesis": "Ops leads hiring in a second region will ask for the territory checklist.",
  "segments": ["B2B software"],
  "roles": ["Sales Ops", "Head of Sales"],
  "ask": "May I share the checklist?",
  "routes": ["intro", "direct", "email"],
  "primary": "held",
  "window_days": 14,
  "review_after": 8,
  "signal_days": 30,
  "cooldown_days": 14,
  "pilot_limit": 10,
  "currency": "USD",
  "budget_cents": 75,
  "providers": [{"name": "Finder A", "max_cents": 20}, {"name": "Verifier B", "max_cents": 30}]
}
```

- The allowed `routes` constrain each play. An intro-only play cannot fall back to email.
- Primary is `held`, `positive` or `reply`. Review after a specified number of mature contacts. If the pilot cannot reach this count, reconsider the design. This checkpoint does not estimate statistical power.
- Age is in calendar days. An observation at the signal limit still qualifies. A contact exactly at the cooldown limit is past cooldown. No dates in the future. `pilot_limit` counts candidates reserved across review, draft, revise and enrichment. Ordered by introduction, direct relationship, verified email and then possible enrichment. Ties use signal recency then ID. One per company, even if a draft needs revision.
- Costs are integer hundredths of the chosen currency, per contact. Set an unknown provider ceiling to `null`. Missing pricing holds the proposed lookup. Empty providers means no paid plan. New quotes or currencies require a new check.

## Audience

```csv
id,domain,segment,role,state,opt_out,route,via,route_ok,email_status,share_ok,signal,source,observed_on,last_touch
p01,alder.example,B2B software,Sales Ops,prospect,no,intro,Lena,yes,na,no,First Spain sales lead listed,https://alder.example/jobs,2026-04-04,none
```

| Field | What to provide |
|---|---|
| id, domain | A stable project ID and employer host. Use one row per contact. Resolve duplicate IDs with evidence. |
| segment, role | Values from the brief after confirming the mapping. Matching ignores case and repeated whitespace. Use `unknown` when uncertain. |
| state | `prospect` is the only eligible state. `customer`, `partner`, `active_deal` and `competitor` exclude that company in this roster. Put durable exclusions in blocks.csv. |
| opt_out, route_ok, share_ok | Independent yes, no or unknown decisions. Only an explicit `no` for opt-out and `yes` for route eligibility can progress. Sharing clearance matters for a lookup. Do not infer either from a source or a tool connection. |
| route, via | `intro` to an identified connector in `via`, `direct` for a documented direct relationship, or `email`. Verify the connector separately. Empty via is allowed for other routes. |
| email_status | `verified`, `missing`, `unknown`, `invalid`, `catch_all` or `na`. Only missing with clearance qualifies for lookup planning. An intro or direct note needs no email. |
| signal, source, observed_on | A concrete fact, source URL or internal record reference, and its observation date. Preserve the underlying event date when known. A newly fetched old event should stay old. |
| last_touch | Most recent contact date across the team or `none` when absence is confirmed. Unknown or blank means hold. The checker also reads other waves' recorded contact dates. |

A route, status or source label is an operator assertion. Confirm it independently. Do not backfill a literal `none` for an export that lacks history.

## Messages and handoff

`drafts.json` is keyed by contact ID. Copy the exact source reference and route for the current observation. With no draft, an otherwise eligible candidate becomes `draft`.

```json
{
  "p01": {
    "route": "intro",
    "message": "Lena, I saw Alder is hiring a sales lead in Spain. Would you be comfortable asking if a territory checklist would help?",
    "source": "https://alder.example/jobs",
    "proof_id": "list-v1"
  }
}
```

`G check north-01` returns per-row decisions, costs, review subset and revision. The script flags placeholders, mismatched references, unsupported numeric tokens, avoided phrases and messages over 120 words. It cannot verify the truth of a claim or authenticate the source. Review manually. `G handoff north-01 --expect REVISION` writes one local `handoff.json` with the checked subset, original brief and a checksum for accidental changes. Nothing leaves. Use a new wave to change a frozen pilot.

Before acting, refresh the roster and blocks, then run `G recheck north-01`. This prints the original subset minus contacts logged, suppressed, changed or no longer eligible according to local records. The check never substitutes new people or modifies the frozen packet. Recheck cannot see unreported contacts, missing suppressions or changes in an outside service. Only a human can verify those. Use `--json` for structured output.

## Outcomes

```csv
id,contacted_on,tracked_through,reply_on,positive_on,held_on,spent_cents
p01,2026-04-05,2026-04-19,2026-04-07,2026-04-07,2026-04-17,20
```

Use one row per actually contacted ID. For an intro, choose upfront whether the exposure is the request to the connector or a completed introduction. Keep that definition fixed. Contacted means the agreed action actually happened. `tracked_through` is the last day with verified event coverage. Leave incomplete data incomplete. Use the first genuine reply, first positive reply and first meeting actually held. A positive requires its reply date. Leave unobserved events blank. Blank spend is unknown, 0 is known free. Never add mock results to a real project.

`G review north-01` counts one contact per ID, with inclusive day zero through `window_days`. It separates early, missing and incomplete records, ignores late events for that window, and never treats an unlogged handoff as a failed contact. Spend covers all logged rows. All dates use YYYY-MM-DD.
