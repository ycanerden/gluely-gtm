# Contribute one decision

Bring a play that worked **and** a time you deliberately stopped. For example, a hiring announcement could justify a timely note, but a job repost with no original date should hold. The second example teaches the system when to say no.

## Where to start

- [Suggest a play](https://github.com/ycanerden/gluely-gtm/issues/new?template=play.yml) with three invented cases. No code needed. The `gtm-capture` skill can help turn your notes into a shareable draft.
- [Open a discussion](https://github.com/ycanerden/gluely-gtm/discussions) if you want to compare approaches before proposing a change.
- [Report a bug](https://github.com/ycanerden/gluely-gtm/issues/new?template=bug.yml) with a minimal fictional reproduction and your host version.
- To submit code, fork the repo, create a branch in your fork, run the checks below and open a pull request against `main`. Keep each contribution focused on one decision. Only contribute work that you can share under the [MIT license](LICENSE).

## Invite a collaborator

> I'm building a GTM plugin that can replay a campaign decision before we commit to it. Could we take 20 minutes to reconstruct one play you actually ran? Bring a trigger that worked and an account you chose to skip. We'll use invented records, run the same cases independently and turn any disagreement into a test. No customer data needed.

## Run a 20-minute session with another engineer

| Time | Exercise |
|---|---|
| 0–4 min | Ask for the last campaign they actually ran. What changed in the buyer's world, who did they reject, and what counted as success? |
| 4–9 min | Rebuild one good fit, one tempting near-miss and one ambiguous row as invented examples. Record the expected decision privately before showing the examples to anyone else. |
| 9–14 min | Let the other engineer run the examples without the answer key. Ask where they disagreed, then find the earliest missing fact or unclear branch. |
| 14–18 min | Change one decision rule and replay the same cases. Check that the good fit still passes and the near-miss still stops. |
| 18–20 min | Write what changed, who can reuse it, how to verify it and why it might be wrong in another market. |

Use [the play template](skills/gtm/assets/play.md) or invoke `gtm-capture`. No need to share a CRM export. Use invented company names, .example domains, dummy IDs and made-up figures prominently labeled as synthetic. Never include a workspace, customer records, a real message thread, private pricing, API credentials or identifiable screenshots.

## Choose a contribution size

- **One better decision** can be a new fixture and a correction in a specialist skill. Use the existing entry point.
- **A campaign starter** is a JSON file in [the starter directory](skills/gtm/assets/plays/). Start with [warm-intro](skills/gtm/assets/plays/warm-intro.json). Use the same filename and id. Include when to apply it, the stop condition, measurement definition, example and counterexample. Leave company identity, budget, roles, segments and providers to the operator.
- **A new workflow** needs the trigger, example and fallback in its playbook, a link from [the router](skills/gtm/SKILL.md) and a behavioral test. A new standalone skill should earn its own way to invoke it.
- **A new integration** should first work read-only with fictional local records. Document the minimum fields, failure modes, permissions, per-step costs and what happens without that service.

## Verify the change

```sh
python3 tools/build_demo.py
python3 -B -m unittest discover -s tests -v
python3 gtm.py demo
```

If Claude Code is available, also run `claude plugin validate . --strict --profile directory`. Use an agent in a fresh test project to try the request in [the field test](docs/field-test.md). Repeat with another host if the change affects routing.

## What to include for review

State one decision that changed, who benefits, the prior failure, the smallest input that reproduces it, actual before/after output, a case that must stay unchanged, commands run and what you did not verify. Explain how to revert the change. Review diffs for personal data. A vendor-specific recommendation needs an explicit dependency and a fallback.

Before a public release, the maintainer should check the name, licensing, data examples and host instructions. Keep real company rules in that company's own workspace.
