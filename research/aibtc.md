# AIBTC: useful work with public receipts

[AIBTC's bounty board](https://aibtc.com/bounties) gives builders a way to request small, concrete contributions. The CityCoins CCIP-028 example shows why that deserves support: the output includes review findings, decisions, fixes and payments, not just an audit label.

The [public bounty](https://aibtc.com/bounties/mw4761qx68024266725f) advertised 8,000 sats. The [maintainer's adjudication](https://github.com/Rapha-btc/citycoins-protocol/blob/feat/ccd015-redemption-book/README-audit-bounty-ccip028.md) records 73 submissions and five accepted findings, initially classified as four Low and one Informational. Topics included recall behavior, dust interfering with a waiting window, oracle staleness and partially filled offers. The document links code changes and simulations. These are first-party severity judgments; 73 submissions do not mean 73 unique bugs or independent reviewers.

The bounty page currently displays an abandoned status alongside accepted-submission material. That conflicts with the author's completed-work/payment account. We preserve the discrepancy rather than silently treating the board as a perfect ledger.

## Payments checked on-chain

Five transaction records returned **success**, with sBTC transfer events totaling **12,000 sats**, on November 19, 2026. This exceeds the advertised headline bounty because the author's record includes additional payments. The checks establish transfers, not the recipient identities or how much model/human work they purchased.

| Transaction | sBTC sats transferred |
|---|---:|
| [0x483d04fe19…](https://explorer.hiro.so/txid/0x483d04fe19fc0d1be164fcea5f43ea7f3312e7d12804c5f3124721556739ea21?chain=mainnet) | 2,000 |
| [0x59825ab55a…](https://explorer.hiro.so/txid/0x59825ab55aeb748d93c075c7b3b8d30a8aa41f85e6784d324944d9ec1c74b4be?chain=mainnet) | 2,000 |
| [0x3d068e089c…](https://explorer.hiro.so/txid/0x3d068e089c81aef91ded4f2cafc6ed228e7ea0bf72a750967216c1b8992d8973?chain=mainnet) | 2,000 |
| [0xec27efd2f8…](https://explorer.hiro.so/txid/0xec27efd2f854c2dded9175458df0dc28b1c2e8805979a4da31831e009ea4612f?chain=mainnet) | 5,000 |
| [0x13d7569e25…](https://explorer.hiro.so/txid/0x13d7569e25524b1d55536d361ea437258a759d1f69c2977c9a6ea1775f8e2fc6?chain=mainnet) | 1,000 |

Reduced API records are stored in [data/aibtc-payouts-2026-11-19.json](../data/aibtc-payouts-2026-11-19.json). The source endpoint is `https://api.hiro.so/extended/v1/tx/{tx_id}`. The sBTC asset identifier and transfer recipients are retained so the arithmetic can be checked.

This is a strong practical example of accessible security contributions. It supports funding more such work. It does not prove every bounty is effective, that the whole contract was comprehensively audited, or that no critical bugs remain. The repository maintainer is involved in this example; independent evaluation is welcome.
