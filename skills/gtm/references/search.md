# Search evidence

Choose a single buyer decision. Before a repeat run, read the matching worksheet and decision notes in the private project's `.gtm/search/` if available. Use a separate topic folder when there are multiple panels. These two helpers also work without any company workspace.

## Organic search

Export a single date range and consistent filters from Search Console. Use the English Pages CSV with `Top pages,Clicks,Impressions,CTR,Position`. The helper computes CTR and ignores extra columns. Use unformatted integer counts and a decimal point. If headings or numbers are localized, make a clean copy first and reconcile totals.

```sh
G seo "pages.csv"
G inspect "saved-page.html" --url "https://harborline.example/territories"
```

Rows appear in order of exposure. Each has the weighted CTR of other supplied pages in a similar average position band, if any. This comparison omits the page itself. Different branded demand and query mix can explain the entire gap. An HTML file can show a canonical, headings, meta directives and links. Verify the actual served page and index state separately.

## AI answer visibility

```csv
run_id,date,engine,model,locale,mode,question,answer,citations,source
q01,2026-04-04,Demo,build-a,en-GB,web,How do I transfer sales accounts?,Harborline has a checklist.,https://harborline.example/territories,fixture:run-01
q02,2026-04-04,Demo,build-a,en-GB,web,How do I transfer sales accounts?,Ask about open opportunities.,none,fixture:run-02
```

Each row represents one saved run, with an independent capture ID and source pointer. Store human-visible answer text in `answer`. Use pipe-separated absolute links for citations. `none` means the interface showed no citations. `unknown` means citation metadata was unavailable. Never count failures as observed absences. Keep a log of failed captures outside the CSV.

```sh
G geo "answers.csv" --brand "Harborline" --domain "harborline.example"
```

Each exact combination of engine, model, locale, retrieval mode and question has its own counts. Split files by time window for before/after. The brand is matched literally in prose after excluding URLs, ignoring case. Citations are links to the host or its subdomains. Manually check ambiguous names and the claim each source supports. The detection does not judge sentiment or recommendability.

## What to verify on the web

- [Google's search guidance](https://developers.google.com/search/docs/appearance/ai-features) ties visibility in its AI features to search eligibility and useful content. Treat purported special markup shortcuts skeptically.
- [OpenAI's crawler documentation](https://developers.openai.com/api/docs/bots) distinguishes OAI-SearchBot from GPTBot. Check the operator's indexing preferences first.
- [Search Console performance definitions](https://support.google.com/webmasters/answer/7576553) help interpret impressions, CTR, grouping and position. Match periods and filters before comparing.

A useful search play produces one change to an answer the team can stand behind and an observable business outcome. Keep visits and qualified actions separate from citations.
