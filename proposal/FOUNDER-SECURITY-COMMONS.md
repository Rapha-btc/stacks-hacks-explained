# Stacks Founder Security Commons — community proposal

## Preamble

- SIP number: **unassigned**.
- Status: **community pre-draft; not accepted into the official SIP process**.
- Author/contact: Rapha-btc, through this repository. Formal author metadata to be completed before upstream submission.
- Proposed considerations: Governance and Economic.
- Type: to be agreed with SIP editors. SIP-000 defines Meta narrowly around the SIP process; a service organization should not casually claim that classification.
- Created: 2026-12-10.
- Version: 0.1.

## Abstract

Create an independent entity that gives every Stacks founder access to a basic security service: a public map of deployed contracts and effective governance powers, subsidized prelaunch reviews and bounties, and ongoing monitoring supplied by multiple independent providers. Eligibility must not depend on venture backing, token size, or an investment relationship with an ecosystem organization.

A 90-day pilot should prove delivery and publish its full costs before expansion. The present ballot asks whether the community supports developing this model. It does not create the entity, authorize spending or change Stacks consensus.

## Copyright

BSD-2-Clause, as in this repository's LICENSE. Third-party source documents retain their own licenses; an upstream submission must resolve any supplementary-material requirements in SIP-000.

## Introduction

A protocol can pass an audit yet retain a dangerous administrator, an unmonitored governance route, or a later deployment outside the reviewed scope. Smaller teams also need help before deposits arrive. The [incident collection](../README.md#incident-index) motivates a shared service whose outputs remain useful to users, founders, reviewers, wallets and researchers.

The directory must show effective powers, evidence and uncertainty. It must not sell a safety badge. Independent providers reduce reliance on a single vendor's model, finances or judgment; independence itself requires disclosed ownership and conflicts.

## Specification

### Open eligibility and funding access

All Stacks projects may apply, including prelaunch projects with no TVL and projects without institutional investors. Baseline directory inclusion and public monitoring information are free. Subsidized deep review is prioritized using published criteria: exposed funds, permission reach, code changes, novelty and founder resources. Reserve at least half of pilot review slots for teams without institutional backing; publish the definition, eligible demand and decisions. Reviewers must recuse from grants involving their investments or close project relationships.

Select an initial five-member oversight group through an open call with disclosed affiliations, published candidate statements and a separate documented selection process approved before funding. No single employer or investment organization may control a majority. Terms are six months during the pilot/initial rollout, renewable once pending review. Procurement and decisions involving a member require recusal and a published rationale. Do not appoint members through this initial advisory poll.

### Public directory and multiple monitoring providers

Start with every Stacks protocol in the [directory](../protocols/README.md), label CEX/base-layer entries separately, and admit missing protocols through a public process. TVL ranks exposure; it does not define eligibility or imply safety. Identify canonical deployments before labeling coverage active.

For each covered protocol publish contract identities, upgrade/withdrawal/minting powers, governance thresholds, timelocks, emergency controls and review dates. Track effective old versions as well as current interfaces. Record code/state evidence at a known block and distinguish project-reported from independently verified information.

Contract with at least two providers with separately disclosed controlling interests. They should operate read-only collection and review independently; they need not run identical models. Share deterministic checks, documented schemas, incident-derived regression cases and portable alert history. Avoid introducing a new central spending or pause key. Response authority remains with explicitly identified protocol actors.

AI may summarize changes, generate hypotheses and prioritize review. A qualified human must validate consequential security claims before they receive a verified public label. Sensitive newly discovered exploit paths use coordinated disclosure. Public alerts should describe effective control changes and verified effects without distributing live attack instructions. Publish corrected false positives and detection misses.

### Practical founder help

Offer deployment/version checks, adversarial test design, governance threat modeling and paid review bounties through platforms such as AIBTC. Pay for reproducible useful findings and fixes. Publish scope, accepted/rejected finding counts and reasons, remediation status, actual transfers and any exclusions. A low-budget bounty supplements deeper review; it is not presented as comprehensive assurance.

### Accountability and budget

Before accepting funds, publish a costed pilot budget with separate lines for independent providers, human validation, bounties, infrastructure and administration. Obtain real quotes; the present proposal intentionally makes no fabricated dollar commitment and assigns no existing Orange Hats balance.

Publish monthly receipts/disbursements and remaining balance, conflicts, coverage by protocol and contract, onboarding wait times, reviewed governance changes, confirmed findings, false positives and total costs. Distinguish compute cost from the complete cost of operating the service. No donations or paid reviews buy a favorable assessment or suppression of a finding.

### Pilot acceptance criteria

- By day 30: a costed approved budget, public intake, two independently controlled providers, coverage registry and incident-derived evaluation set.
- By day 60: at least 10 application protocols with evidence-backed control maps and named response contacts; at least 5 prelaunch founder reviews completed with documented scope.
- By day 90: publish 30 continuous days of monitoring logs for those deployments; identify gaps and outages; publish a fully reconciled financial report and independently reviewed results.
- Measure alert latency from finalized indexed events; target 95% of supported governance/privilege-change events classified within 15 minutes. Report indexer delays separately. This is a pilot target, not an existing capability or a guarantee against exploits.
- Test on held-out historical incidents and benign changes. Publish misses, human time and reviewer agreement. Do not score the model only on cases included in its prompts.

An independent public review decides whether the pilot met these criteria. Failure triggers a corrective proposal or wind-down; expansion requires a separate decision. Unspent funds follow the funding agreement, published before receipt.

## Related Work

[Orange Hats and Hypernative](../research/ecosystem-response.md) already demonstrate that subsidized security and monitoring are possible. [Endowment programs](../research/ecosystem-response.md) support founders. [AIBTC](../research/aibtc.md) provides accessible bounty work. [Friedger's repository](https://github.com/friedger/stacks-exploited) preserves incident knowledge. This proposal should integrate their useful outputs rather than duplicate them without purpose.

An alternative is a ring-fenced program within an existing entity, with the same open eligibility, independent providers and financial transparency. The case for a new entity must be demonstrated by independence and service delivery; its name alone creates no value. Ballot comments should address that alternative.

## Backwards Compatibility

No chain rule, smart-contract permission or user asset custody changes are proposed. Participation in deeper reviews is voluntary. Publicly observable code and permissions can be independently documented.

## Activation

This repository poll is an initial advisory consultation only. After feedback: resolve scope/type with SIP editors, complete author metadata and required materials, publish a costed charter and selection rules, and seek the applicable formal review/ratification under [SIP-000](https://github.com/stacksgov/sips/blob/main/sips/sip-000/sip-000-stacks-improvement-proposal-process.md). Funding bodies must separately authorize their commitments. Only then appoint operators and start the 90-day clock.

GitHub account reactions are not a token-holder vote, identity-verified electorate or official ratification. A support majority here cannot unlock funds or grant authority.

## Reference Implementations

This repository supplies research, the initial exposure directory and a review schema. There is **no live monitoring implementation yet**. Providers, running services, alert logs and a reproducible cost benchmark are pilot deliverables.
