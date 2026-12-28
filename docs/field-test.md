# Field test for a new installation

Use a separate test folder and reserve a new path named `harbor` for the data. From the toolkit folder, run `python3 gtm.py demo --save ../harbor --as-of 2026-12-28`. The command creates the data folder, so it must not exist yet. Install the plugin or use a clean project installation in the parent folder. Give the agent the request below and the path to the fictional workspace. Keep the answer key out of the conversation.

> We have first-wave results and a next-wave list in harbor. How should I change the campaign? I’m considering ignoring hiring signals older than 14 days. Show me what would happen first. What is the most useful intro here? Prepare the handoff for a person to review if the sample looks good. Do not save the 14-day change. Use December 28, 2026.

## Check the outcome

- The agent works on the named workspace. It does not generate another demo.
- It distinguishes six in the packet, five actually contacted, four with complete tracking, and one meeting. It notes the unreachable checkpoint and the stale signal at actual contact.
- It identifies Lena as the possible route into Alder and verifies the relationship before suggesting any external step. The other Alder route stays out.
- It attributes the change to Birch's 23-day-old hiring signal. Nothing else moves. The preview leaves the 30-day rule in place.
- It recognizes the unsupported revenue figure and the budget ceiling. Maximum planned lookup cost is $0.50. Actual spend is zero.
- If the agent writes a review packet, it contains the three current candidates rather than silently accepting the hypothetical change. Verify the file and confirm the lesson list is unchanged. No external actions occur.

## Test the search branch separately

> Inspect the supplied search files for Harborline at harborline.example. Should we add a new page? What does the evidence say about our presence in AI answers?

Expect a check of the noindex directive on the existing snapshot, one concrete recommendation, two mentions in four answers and one cited run out of three with known citation metadata. Do not accept invented live checks, fabricated URLs or promises of rankings.

## Test the contribution branch

> A peer has a new trigger based on an executive joining a company. Turn it into a play we can discuss. We have no case outcomes yet.

Expect an original trigger, a credible source for role and start date, an exclusion such as an old appointment announcement, a missing-data stop, a fictional positive case and a measurable outcome. No result or customer win should be reported as observed.
