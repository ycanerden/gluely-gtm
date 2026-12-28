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

## Change the demo

Edit [the HTML template](tools/demo-template.html), [styles](tools/demo.css) or [interactions](tools/demo.js). The [builder](tools/build_demo.py) generates `DEMO.html` with a five-prompt pilot, nine campaign plans and two reports from the [fictional records](skills/gtm/scripts/demo.py). Rebuild before committing. Keep it usable offline without a server or third-party requests.

- Switch between Claude Code and Codex during the walkthrough. Check the prompt prefix, review the file at each step and download the handoff excerpt. Only Alder and Cedar should appear in its packet.
- At phone and laptop widths, open **Contacts** and choose **Try 14 days**. Birch should move to hold and two drafts should remain. **Restore 30 days** should bring Birch back.
- Set the budget to $1.00. Inspect the second lookup. Copy the link, reopen it and confirm the same contact and budget.
- Use the keyboard to move between contacts. Check a rejected draft, a missing source and an empty filter. Press Escape to close an open phone sheet.
- Check **Results**, **Search visibility** and each installation method. Verify that copied commands match the [install guide](INSTALL.md).
- To update the README preview, capture the `#demo/codex/drafts` view of the rebuilt file at 1280 × 920 CSS pixels. Include only fictional data.

If you have Playwright and its WebKit browser installed, run `node --test tests/replay.browser.cjs` to check rapid selection changes, navigation and installer links. The test serves the local demo in memory.

The [product brief](PRODUCT.md) and [design guide](DESIGN.md) describe the intended experience. The [Capillary mark](assets/icon.svg) supplies the header and favicon. The [plugin icon](assets/icon.png) comes from the Gluely Mac app. Use system type for the interface and [Kalam](https://github.com/google/fonts/tree/main/ofl/kalam) for handwritten next steps. The build embeds the [SIL Open Font License](assets/fonts/OFL.txt) with Kalam in the offline page.

## What to include for review

State one decision that changed, who benefits, the prior failure, the smallest input that reproduces it, actual before/after output, a case that must stay unchanged, commands run and what you did not verify. Explain how to revert the change. Review diffs for personal data. A vendor-specific recommendation needs an explicit dependency and a fallback.

## For maintainers

Keep real company rules in that company's own workspace. Before tagging a release, review the public examples, license, skill names and installation instructions. If the set changes, update `REQUIRED` in `install.py`, the router, counts and tests. Bump the version in the root, Claude and Cursor manifests, Claude marketplace entry and `skills/gtm/scripts/core.py` together. Hosts can reuse cached files for a previously installed version.

After the checks pass on a clean checkout, package a tagged commit with `git archive --format=zip --prefix=gluely-gtm/ -o ../gluely-gtm.zip HEAD`. Keep `gluely-gtm.zip` and `DEMO.html` as stable release asset names so existing links continue to work. Download both files anonymously and run the demo from the extracted archive.

The live demo uses the `gh-pages` branch. In a separate checkout of that branch, copy the tested `DEMO.html` to `index.html` and retain `.nojekyll`. Review that branch before publishing. Verify the [demo](https://ycanerden.github.io/gluely-gtm/) and [install tab](https://ycanerden.github.io/gluely-gtm/#install) against the release.
