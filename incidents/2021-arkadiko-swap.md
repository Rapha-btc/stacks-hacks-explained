# Arkadiko: the wrong receipt opened the real pool

Date: **2021-10-27** · Classification: **asset-identity-validation** · Reviewed: **2026-12-10**

## What happened, in ordinary language

Arkadiko lets people trade tokens in shared pools. Depositors receive LP tokens: receipts entitling them to withdraw their share. A newly created pair could be associated with the existing STX/USDA pool's receipts. The attacker minted real withdrawal claims without supplying the corresponding assets, then redeemed them. The missing check connected the receipt to the wrong pool.

## Impact and response

**Reported impact:** 400,000 STX + 740,000 USDA; approximately $1.5m at publication, team estimate.

The detailed report dates the attack to block 35441, October 27 at 16:00 UTC. It describes about 25% of that pool being taken, remaining liquidity safeguarded, and stolen USDA subsequently burned. Its preliminary report used a different percentage; we retain the later account. Gross assets removed, tokens burned, and final depositor loss are different quantities.

## What the evidence says about prevention

The team explicitly reports a full code audit and substantial public/private testing. Those measures missed the defect. “There were no tests” is unsupported.

## Safeguards suggested by this incident

Bind every withdrawal receipt to its canonical pool; test that creating an unrelated market cannot mint claims on existing reserves. Verify this property across arbitrary token contracts, not only normal examples.

These safeguards are this repository's analysis, not proof that any current deployment has implemented them. Historical vulnerabilities described here have not been reproduced by this repository.

## Sources and uncertainty

- [arkadiko-2021](https://arkadikofinance.medium.com/arkadiko-swap-detailed-post-mortem-b79f8a68f922)
- [arkadiko-initial](https://arkadikofinance.medium.com/arkadiko-swap-post-mortem-f38cef95ff28)

See [source limitations](../SOURCES.md) and [methodology](../METHODOLOGY.md). Unknown current permissions are not evidence of safety or wrongdoing.
