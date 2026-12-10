# fak.fun: small rounding errors accumulated into withdrawals

Date: **2026-12-03** · Classification: **rounding-and-incomplete-emergency-controls** · Reviewed: **2026-12-10**

## What happened, in ordinary language

The FAKFUN pool charged a rounded-down contribution when minting liquidity receipts. Repeated small contributions could acquire claims for less than the backing they later withdrew. Each discrepancy was small; repetition made it economically meaningful.

## Impact and response

**Reported impact:** Final loss/recovery totals not reconciled; the public update contains interim estimates.

The project says its swap gate did not stop liquidity operations and that approximately 99% of LP receipts were burned, obstructing ordinary withdrawal for rescue. It describes using the same weakness to recover assets and planning migration. These are an ongoing team's reports, not proof of completed restitution.

## What the evidence says about prevention

The team explicitly acknowledges no audit or AIBTC bounty before deployment. That supports a specific process criticism; it does not establish no tests existed. The pools were forked from Charisma code, but this rounding incident is distinct from Charisma's 2024 authority exploit.

## Safeguards suggested by this incident

Test value conservation over long sequences and tiny amounts, including round trips. Verify every emergency stop against swaps, deposits and withdrawals. Burned liquidity receipts reduce some administrator powers but can also remove a recovery path.

These safeguards are this repository's analysis, not proof that any current deployment has implemented them. Historical vulnerabilities described here have not been reproduced by this repository.

## Sources and uncertainty

- [fakfun](https://fak.fun/m/blog/fakfun-pool-whitehat)

See [source limitations](../SOURCES.md) and [methodology](../METHODOLOGY.md). Unknown current permissions are not evidence of safety or wrongdoing.
