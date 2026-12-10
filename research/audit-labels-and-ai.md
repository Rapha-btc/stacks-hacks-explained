# An audit checkbox measures a review, not the money at risk

A yes/no audit field can be useful as an index to reports. Used as a safety verdict, it is inadequate. It does not say which version was reviewed, which components were excluded, whether findings were fixed, whether deployed code matches, or who can change the rules tomorrow.

[Arkadiko's 2021 post-mortem](../incidents/2021-arkadiko-swap.md) explicitly describes an audit and testing that missed its flaw. [Zest](../incidents/2024-zest.md) had an audit and bounties. [ALEX](../incidents/2025-alex.md) had published audit material, but the exact exploited version's coverage needs checking. These cases defeat a guarantee of safety; they do not demonstrate that auditing has no value.

The incentive criticism is straightforward: if the public reward is a green “audited” cell, teams are encouraged to purchase a review that produces that cell. Auditors receive a visible commercial benefit; users still lack a view of effective permissions and remaining risk. This is an argument about what the indicator rewards, not evidence that a particular auditor or spreadsheet author acted corruptly or profited improperly.

An unaudited system with narrow, immutable permissions could expose fewer paths to loss than an audited system with an unrestricted administrator. That is a structural possibility, not a safety certificate for any named unaudited protocol. We must inspect both. An empty audit field should prompt investigation, not end it; a filled field should do the same.

## The Roo spreadsheet: attribution pending

A community member identified an audit-status spreadsheet associated with a Roo leader. The original document and accompanying claims have not been obtained. We therefore do not name its author, assert that it contained only one indicator, or call its entire contribution worthless. The criticism above applies **if** a binary audit status is presented as a meaningful safety ranking. Assessing this particular publication requires its dated contents and explanation. See [coverage gaps](../COVERAGE.md).

## What AI makes cheaper

AI can help collect public reports, compare versions, trace permissions, suggest adversarial test cases and summarize governance proposals repeatedly. Shared scripts can perform deterministic checks; models can explain and triage their output. Once this work is reusable, every additional founder and user benefits without commissioning an entirely separate research project.

The [AIBTC example](aibtc.md) provides concrete evidence that a small bounty can produce actionable review contributions. It does not measure all model inference, developer time or the quality of an equivalent professional audit. The defensible claim is: **AI-assisted screening and shared monitoring can cost a fraction of bespoke manual work; “pennies on the dollar” is a target to measure, not a demonstrated price for complete security.**

False positives require human triage; plausible summaries can miss a dangerous permission. Even an inexpensive model call becomes expensive when nobody can validate its output. Pay for confirmed contributions and useful fixes, not report volume. AI providers must not hold protocol spending keys.

## Publish the economics, not another badge

A pilot should log the model/version, input and output usage, actual provider charges, data costs, reviewer hours and rates, valid unique findings, fixes accepted, time to detection and missed historical cases. Report compute-only cost separately from total operating cost.

For illustration only: if a repeat screening run costs $5 in compute and needs 30 minutes of review at $100/hour, its cost is $55, before remediation and infrastructure. Comparing that $5 with a $10,000 full audit would compare different scopes. To claim savings, compare the same task, coverage and validation standard against a documented baseline.

A public directory should explain what can happen to a depositor's money, show its evidence, and admit what remains unknown. Replacing “audited” with “AI checked” would repeat the same mistake.
