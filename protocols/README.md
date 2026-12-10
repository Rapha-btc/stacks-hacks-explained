# Stacks exposure directory

Snapshot: 2026-12-10T17:17:12.657844+00:00. [Source](https://api.llama.fi/protocols). All **22 entries** matching Stacks in this source are included, even zero/unknown TVL, exchange custody and base-layer stacking. This is source-complete, not a census of every Stacks application.

Values below are **Stacks-specific USD estimates**, not global multi-chain TVL. Do not add them: staking, lending and receipt tokens can count the same underlying assets repeatedly. TVL prioritizes review; it is not a security score.

| Entry | Category | Stacks TVL, USD | Controls review |
|---|---|---:|---|
| Bitget | CEX | 284,873.68 | Not reviewed |
| Gate | CEX | 445,340.15 | Not reviewed |
| KuCoin | CEX | 1,245,060.32 | Not reviewed |
| Stacks Staking | Chain | 105,413,957.38 | Not reviewed |
| StackingDAO | Liquid Staking | 49,952,854.12 | Not reviewed |
| Gate US | CEX | 56,559.29 | Not reviewed |
| Zest V2 | Lending | 31,584,440.60 | Not reviewed |
| Granite | Lending | 5,796,729.01 | Not reviewed |
| Hermetica hBTC | Anchor BTC | 2,320,242.17 | Not reviewed |
| Hermetica USDh | Basis Trading | 2,260,684.69 | Not reviewed |
| Bitflow | Dexs | 1,872,042.49 | Not reviewed |
| Zest V1 | Lending | 1,347,691.31 | Not reviewed |
| CityCoins | Yield | 832,323.17 | Not reviewed |
| ALEX | Dexs | 565,164.02 | Not reviewed |
| LISA | Liquid Staking | 188,019.56 | Not reviewed |
| Arkadiko | CDP | 117,172.57 | Not reviewed |
| StackSwap | Dexs | 74,177.96 | Not reviewed |
| Velar AMM | Dexs | 16,658.34 | Not reviewed |
| Velar Perps | Derivatives | 10,496.90 | Not reviewed |
| UWU Protocol | CDP | 2,052.90 | Not reviewed |
| Brotocol | Bridge Aggregator | Unknown | Not reviewed |
| Satoshi DEX | Dexs | 0.00 | Not reviewed |

## Source omissions and historical protocols

FAKFUN/fak.fun, Charisma, Lydian and JingSwap are research/watchlist entries, not verified zero-TVL protocols. They are absent as named entries from this snapshot. Add them through a source-backed PR with canonical contract addresses and a measurement method. Historical incidents do not prove a current deployment remains vulnerable.

## What each review must answer

1. Which exact deployed contracts hold assets? At which block was this checked?
2. Who can replace logic, authorize an extension, change prices/caps/fees, mint or burn tokens, or withdraw pooled funds?
3. How many independent people must consent? What can one compromised signer do?
4. What can token-holder governance authorize, how much voting power suffices, and are old governance versions still effective?
5. Is there a delay, who can stop execution, and does the stop cover deposits and withdrawals as well as swaps?
6. Which report covers which source commit, and does that code match the deployment? What findings remain unresolved?
7. Which alerts run, who receives them, and what action can recipients actually take?

Machine-readable fields are in [protocols.json](../data/protocols.json). Empty fields mean **unknown / not reviewed**, never “no admin” or “safe.” Two independent reviewers must confirm consequential control claims against on-chain state before they receive a verified label. This repository currently supplies the directory and review specification; it does not run a monitoring service.
