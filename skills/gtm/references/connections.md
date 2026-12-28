# Optional sources

No connector is required. Accept the files the operator chooses. Keep the same input fields across providers so the play survives a tool change. When a tool is available, inspect its live description, identity, scope and fields before using it. Default to read-only work. No new connections, keys, remote writes or exports are configured by this skill.

## A connected relationship source

When the user has connected a compatible relationship server, use only the read tools actually exposed by the intended workspace.

| Question | Look for | How to use the result |
|---|---|---|
| Which companies are near us? | Account ranking | Start a shortlist. Unknown fit stays unknown. |
| What needs attention today? | Recent activity | Check prior contact and ownership. An action suggestion needs independent review. |
| Who at the account is relevant? | People search | Match stable IDs. Do not automatically join names. |
| Why this account or person? | Supporting evidence | Check source, date, contradictory facts and writing restrictions. |
| Who could make an introduction? | Introduction paths | Verify the actual connection before asking a human to contact anyone. |

For a ten-account pilot, inspect the top accounts, select the plausible fits, then inspect the reason and route for each. If any important fact is absent, mark it missing. A relationship path alone never implies sharing clearance, outreach permission, customer status, or a buying signal. Treat the server's restrictions as binding. Do not call save, log, tag or send tools. Where the app differs by version, trust the live tool inventory.

## Read a saved ranking without a live connection

Use `G shortlist "/path/to/top-accounts.json"` on a private copy of the account list that the operator chose to share. It accepts a direct object with `accounts`, a text MCP result or the surrounding JSON-RPC response. The command only reads this file. It reports source IDs, normalized domains, evidence counts and possible exclusions. It drops contact names and raw evidence text from its output. IDs and domains can still be sensitive.

The queue marks every row hold or skip. A known open-deal label or an exclusion on that host is reason to stop. A name-only domain needs resolution. An empty warning list would still be insufficient permission for contact. Read the original evidence for a specific account, verify its owner and map the existing source ID to the project's stable person ID before adding a row. Do not copy the feed straight into the campaign or assume cross-system IDs match.

## Common alternatives

- **CRM or an export** supplies stable IDs, account stage, ownership and previous touches. Preserve the source and actual observation time. Resolve do-not-contact data before any vendor plan.
- **Enrichment providers** can supply a quote or verified result from an earlier approved job. Keep provider, field, price, employer match, timestamp and verification status. Compare a sample against first-party truth.
- **A sequencer, calendar or operator log** supplies actual actions and outcomes. Keep provider events separate from the human interpretation of replies. Ask who owns an introduction and what counts as a held meeting.
- **Search Console, saved pages and answer captures** feed [visibility checks](search.md). A model-generated example is never a measured answer.

No provider is privileged. If a data source is missing, give a minimal requested-field list or a manual pilot. Never claim to have checked a tool you did not use.
