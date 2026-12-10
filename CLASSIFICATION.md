# Classify the failure, then choose the protection

| Family | Cases | Plain-language failure | Useful prevention / detection |
|---|---|---|---|
| Asset identity | Arkadiko 2021 | A receipt for one pool could be created through another | Bind receipts to assets; cross-pool conservation tests |
| Repeated input | Zest 2024 | The same collateral counted several times | Uniqueness checks; derive values from canonical state |
| Key compromise | ALEX 2024 | Stolen credentials carried broad powers | Independent signers, minimal privileges, delayed changes |
| Execution context | Charisma 2024 | A caller borrowed the contract's authority | Track identity across calls; restrict privileged targets |
| Deployment verification | ALEX 2025 | A recorded transaction was mistaken for successfully deployed code | Verify execution result and deployed-code identity |
| Governance / legacy authority | Lydian; Arkadiko 2026; StackSwap | Valid permissions let attackers reach depositor assets | Bound proposal powers; monitor all versions; retire old grants |
| Rounding / emergency controls | fak.fun 2026 | Tiny underpayments accumulated; stopping swaps did not stop liquidity changes | Sequence/property tests; complete emergency paths |
| Reward accounting | PoX-2 2023 | State updates distorted reward allocation | Conservation across repeated updates and cycles |

These categories can overlap. ALEX's phishing mattered because privileged control existed; fak.fun's loss mechanism and rescue limitations are distinct. Technical decentralization, governance decentralization and emergency control should be described separately.

## Organizational explanations: what is established?

| Proposed explanation | Evidence available | Defensible conclusion |
|---|---|---|
| Rushed to market | Not established across these cases | Investigate timelines; do not infer intent from a hack |
| No tests / incomplete coverage | Audit/testing existed in Arkadiko and Zest; complete suites not reviewed | Relevant properties escaped the prevention process; total absence of tests is unsupported |
| No prelaunch outside review | fak.fun's own acknowledgment | Specific admission, not a claim about every project |
| Unsafe governance tradeoffs | Effective powers described in governance cases | Passing formal voting rules can still expose assets; review reach, cost and monitoring |
| Incomplete emergency protection | fak.fun swap gate excluded liquidity operations | Evaluate the whole response path, not a pause checkbox |
| Poor public accountability | No reconciled Orange Hats allocation ledger located in reviewed sources | Request reconciliation; do not assert misuse or non-spending |

See [incident files](README.md#incident-index) for evidence and dates. The same weakness can arise despite diligent work; classification helps identify missing safeguards without pretending to know every team's internal decisions.
