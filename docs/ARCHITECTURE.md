# Architecture

SLAProof uses one bounded JSON evidence packet per review. The leader and validators independently classify each rule. The contract verifies the shape, verdict vocabulary and citation bounds and requires exact agreement over the resulting ordered checks. Text and model responses supply the adjudicated findings. Ranking, permissions, credit amounts and state transitions are computed in deterministic Python.

## Lifecycle

An agreed policy starts fixed-length billing periods at client acceptance. The provider publishes immutable maintenance intervals in advance under a per-period duration cap. Maintenance intervals cannot overlap. The client files an incident after it ends and within the filing window. Half-open incident intervals must remain within one billing period. Outstanding or credited intervals may not overlap.

Billable seconds equal the incident duration minus intersecting maintenance and the per-incident grace, floored at zero. Zero billable seconds close immediately. The provider can respond before assessment. The adversely affected party can appeal a provisional result, and the other party has a reply window. A timed-out appeal settles using the provisional verdict.

For an approved case, nominal credit is the billable seconds multiplied by the rate per minute, divided by 60 and rounded up to a whole unit. Final credit is limited to the remaining period budget. The ledger tracks service-credit units per agreement. The claimant and provider can inspect each calculation and the cited decision.
