# Stacks Hacks, Explained

What failed, who could touch the money, and what would actually protect users?

An independent, plain-language research repository covering Stacks application exploits, governance attacks and a separately classified base-layer incident. **10 case files cover 11 incidents/events**, including the two StackSwap takeovers. This is an initial sourced collection, not a claim to have found every Stacks hack.

**[Vote on the proposed Founder Security Commons](VOTE.md)** · [Dissertation plan and factual hook](essay/PLAN.md) · [Classification](CLASSIFICATION.md) · [Protocol directory](protocols/README.md)

## Incident index

| Case | Mechanism | Reported impact / scope |
|---|---|---|
| [2021-arkadiko-swap](incidents/2021-arkadiko-swap.md) | asset-identity-validation | 400,000 STX + 740,000 USDA; approximately $1.5m at publication, team estimate |
| [2023-pox2](incidents/2023-pox2.md) | reward-state-accounting | Unequal BTC reward allocation; final reconciled amount not established here |
| [2023-lydian](incidents/2023-lydian.md) | governance-and-retired-authority | LP assets removed; final reconciled gross value unknown |
| [2024-zest](incidents/2024-zest.md) | duplicate-input-accounting | 322,000 STX removed, according to Zest |
| [2024-alex](incidents/2024-alex.md) | credential-compromise-and-privileged-control | 13.7m STX reported taken from Stacks vaults; bridge losses have a separate scope |
| [2024-charisma](incidents/2024-charisma.md) | execution-context-and-privilege-escalation | 183,548 STX proceeds reported by the project |
| [2025-alex](incidents/2025-alex.md) | deployment-verification-and-privilege-escalation | $8,373,227.13 at the project’s reported valuation |
| [2026-arkadiko-governance](incidents/2026-arkadiko-governance.md) | governance-capture-and-unbounded-authority | 2,065,481.479441 stSTX and 1.65221692 sBTC reported withdrawn |
| [2026-stackswap](incidents/2026-stackswap.md) | governance-capture | 98,034 STX attributed to the earlier actor; other assets need separate reconciliation |
| [2026-fakfun](incidents/2026-fakfun.md) | rounding-and-incomplete-emergency-controls | Final loss/recovery totals not reconciled; the public update contains interim estimates |

## What this work is for

An audit is evidence that a particular review happened. It is not a permanent safety label. We classify how money was exposed, distinguish mistakes from malicious actions, and ask whether prevention, detection and recovery improved afterward.

- [Methodology and limits](METHODOLOGY.md): source quality, losses, uncertainty and corrections.
- [Audit labels and AI economics](research/audit-labels-and-ai.md): why “audited / unaudited” is insufficient, and what inexpensive AI work does and does not establish.
- [Ecosystem response](research/ecosystem-response.md): Orange Hats commitments, observable work, missing reconciliation, Endowment support and access questions.
- [AIBTC case study](research/aibtc.md): findings, fixes and verified on-chain bounty payments.
- [Founder Security Commons proposal](proposal/FOUNDER-SECURITY-COMMONS.md): open eligibility, independent providers and public accountability.
- [Sources](SOURCES.md) and [coverage gaps](COVERAGE.md).

## Status and independence

Research cutoff: **10 December 2026**. Historical mechanisms are sourced explanations, not new independent exploit reproductions. The protocol directory has 22 source entries; current governance permissions have **not yet been audited**. The proposed monitoring service is **not operating**. The ballot is advisory, not official SIP ratification.

Maintained by Rapha-btc, who is involved in projects discussed here, including fak.fun, Juice/Jing and the CityCoins bounty example. That connection is disclosed because first-party accounts need the same scrutiny as anyone else's. No project buys inclusion, omission or a favorable assessment. Corrections and evidence are welcome through issues and pull requests.

[Friedger's stacks-exploited repository](https://github.com/friedger/stacks-exploited) provided an important starting point. This is an original synthesis with links and attribution, not a relicensing of that GPL-licensed collection. Original materials here use BSD-2-Clause; linked sources retain their own rights.
