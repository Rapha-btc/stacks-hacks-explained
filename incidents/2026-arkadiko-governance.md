# Arkadiko: a valid vote authorized an invalid use of funds

Date: **2026-10-22** · Classification: **governance-capture-and-unbounded-authority** · Reviewed: **2026-12-10**

## What happened, in ordinary language

A malicious proposal installed vault logic with permission to withdraw collateral and mint USDA. The project reports 4.57m DIKO voting in favor and no opposition. The formal vote passed; that did not make the resulting control over depositors' assets safe.

## Impact and response

**Reported impact:** 2,065,481.479441 stSTX and 1.65221692 sBTC reported withdrawn.

The October 30 team account reports 1,500,354,999 USDA minted, disabling the malicious contract and pausing governance and several operations. Treasury purchases replaced backing; that differs from recovering stolen assets. USDA had not regained its peg at that update. Minted USDA units are not an equivalent dollar loss.

## What the evidence says about prevention

The protocol had governance rules; the failure was not simply their absence. No audit-to-exploited-governance-version comparison is claimed here.

## Safeguards suggested by this incident

Limit what proposals can authorize, publish executable changes in understandable terms, independently monitor all live governance paths, and measure voting power against reachable assets. Delay helps only when somebody watches and can act.

These safeguards are this repository's analysis, not proof that any current deployment has implemented them. Historical vulnerabilities described here have not been reproduced by this repository.

## Sources and uncertainty

- [arkadiko-2026](https://arkadikofinance.medium.com/arkadiko-governance-attack-post-mortem-and-recovery-update-f9d948a7ffac)

See [source limitations](../SOURCES.md) and [methodology](../METHODOLOGY.md). Unknown current permissions are not evidence of safety or wrongdoing.
