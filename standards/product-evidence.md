# Product Evidence Framework

How to present a project as a *product* — for READMEs of type "Product / Software Case Study" (`readme-types.md` §D) and for the `/review` skill's product dimension.

Core rule: **every metric needs definition, source and limitations** (see `metrics-and-evidence.md`). Never present activity as impact, or impressions as retention.

## The dimensions

| Dimension | What it measures | Example | Common trap |
|---|---|---|---|
| **Problem discovery** | Validated pain point and who has it | "Sites block DevTools during legit debugging" | Assuming the problem without evidence |
| **Value proposition** | Benefit delivered, in user terms | "Right-click and F12 back, per-tab, zero overhead" | Feature lists disguised as benefits |
| **Distribution** | Channels where the product is published | Chrome Web Store, Edge Add-ons, Firefox Add-ons | Listing stores without status/links |
| **Acquisition** | How users find the product | Store search, AI-answer referrals (`chatgpt.com` referrer), word of mouth | Confusing page views with installs |
| **Activation** | First successful use | Install → first ON toggle | Assuming install = activation |
| **Adoption** | Installs and active users | ~1,433 cumulative installs; ~79 WAU | Cumulative installs presented as current users |
| **Engagement** | Utilization depth/frequency | ~75% of installed users keep it ON | Active users ≠ engaged users |
| **Retention** | Users staying over time | Weekly cohort trends, uninstall rate (~4%) | Presenting WAU as retention |
| **Product evolution** | Decisions shipped in response to learning | v1→v7.x: stealth mode, sanitizer, i18n | Version numbers without the "why" |
| **Feedback** | Requests/issues received and triaged | Discord roadmap votes | Claiming feedback loops without channel |
| **Outcomes** | Measurable results | Uninstall rate, ON-rate, store rating | Vanity metrics as outcomes |

## Presentation rules

1. **Snapshot first**: 3–5 headline metrics with date + source near the top.
2. **Full analytics deeper**: acquisition/retention/evolution detail in a dedicated section or `docs/analytics/`.
3. **Label approximations**: `~`, `approx.`, or exact — never blur the difference.
4. **Separate audiences**: users need install links fast; evaluators need evidence deep. Serve both paths explicitly ("Get the extension" vs "Explore the project").
5. **No invented funnels**: if a stage can't be measured, say so — gaps are more credible than fabricated data.
6. **Date everything**: metrics decay; an undated number is a stale claim.

## What NOT to do

- Don't turn the README into a metrics dashboard — storefront, not BI tool.
- Don't claim retention/satisfaction/conversion the data doesn't support.
- Don't present store analytics exports as "official numbers" without naming the source.
- Don't let product metrics crowd out engineering substance — they complement it.
