# Lydian: the old governance door remained open

Date: **2023-08-10** · Classification: **governance-and-retired-authority** · Reviewed: **2026-12-10**

## What happened, in ordinary language

Lydian used token-holder proposals to authorize changes. Its published account says an older governance version remained effective while the interface displayed the newer one. An attacker used the old path to obtain owner/executor powers, then withdrew liquidity after its lock expired. The important boundary was between winning a proposal and gaining lasting authority over assets.

## Impact and response

**Reported impact:** LP assets removed; final reconciled gross value unknown.

The team reported assets returned minus roughly a 10% bounty and swap fees, and disabling old governance versions. This is a team claim preserved in Friedger's repository, not an independently reconciled repayment ledger. The original social thread was not separately retrieved.

## What the evidence says about prevention

Audit scope and pre-incident tests remain unverified. A new interface did not itself revoke the old on-chain permissions.

## Safeguards suggested by this incident

Enumerate every live governance version and revoke retired authorities. Alert on ownership changes, executor grants and approaching unlocks. Test whether one successful vote creates powers that bypass subsequent votes.

These safeguards are this repository's analysis, not proof that any current deployment has implemented them. Historical vulnerabilities described here have not been reproduced by this repository.

## Sources and uncertainty

- [lydian](https://github.com/friedger/stacks-exploited/blob/5acf4d5b8e61e4844221aa268e3ed21e3420eec7/exploits/2023-lydian.md)
- [lydian-original](https://twitter.com/Lydian_DAO/status/1690663514774396928)

See [source limitations](../SOURCES.md) and [methodology](../METHODOLOGY.md). Unknown current permissions are not evidence of safety or wrongdoing.
