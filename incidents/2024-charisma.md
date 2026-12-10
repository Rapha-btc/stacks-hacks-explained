# Charisma: the contract was made to act with its own authority

Date: **2024-09-21 (public disclosure)** · Classification: **execution-context-and-privilege-escalation** · Reviewed: **2026-12-10**

## What happened, in ordinary language

Charisma's disclosure describes unauthorized privileged access, token minting and liquidity extraction. Beosin's later analysis identifies an unwrap path using as-contract: a caller could make an operation run with the contract's own authority. In plain terms, the program lent its master permissions to a caller it should not have trusted.

## Impact and response

**Reported impact:** 183,548 STX proceeds reported by the project.

The project reported SCHA, WCHA and IQC minting, liquidity drains, and affected Welsh/Roo/STX revenue assets. Reimbursement was promised; this research has not reconciled completed payments. We use the public statement's date rather than inventing a precise attack timestamp.

## What the evidence says about prevention

The available evidence supports an authority/context exploit, not a token-holder governance takeover. Exact audit coverage remains unverified.

## Safeguards suggested by this incident

Trace how caller identity changes through every external call. Restrict privileged operations to known targets and test hostile callbacks. Holding governance tokens and borrowing a contract's authority are different mechanisms requiring different protections.

These safeguards are this repository's analysis, not proof that any current deployment has implemented them. Historical vulnerabilities described here have not been reproduced by this repository.

## Sources and uncertainty

- [charisma](https://x.com/CharismaBTC/status/1837430901749244080)
- [beosin](https://official.beosin.com/resources/stacks-and-its-clarity-contract-security)

See [source limitations](../SOURCES.md) and [methodology](../METHODOLOGY.md). Unknown current permissions are not evidence of safety or wrongdoing.
