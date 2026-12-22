# Proposal: reduce required registration fields

Synthetic example; all values below are fictional. Status: proposed, not approved.

**Goal:** improve completion of registration without compromising account recovery or identity checks. Scope: new web registrations. Non-goal: changing existing account security.

| ID | Statement | Kind | Evidence | Status |
| --- | --- | --- | --- | --- |
| C1 | 40 of 100 sampled registration attempts stopped at the profile form. | observation | synthetic funnel fixture, row 1 | Illustrative only; not causal |
| C2 | The author prefers collecting nonessential profile fields after signup. | preference | stated proposal | Not an approved decision |
| A1 | Reducing mandatory fields will improve completion. | hypothesis | none | Unverified |

**Criteria:** preserve mandatory security/account-recovery checks (verify with security owner); measure registration completion and recovery failure, using identical cohort definitions; minimize engineering work.

**Option A:** keep required identity and recovery fields, defer nonessential profile fields. Preferred for lower initial friction (C1, C2, A1), not a verified conversion improvement.
**Option B:** keep all fields, improve explanations. Lower data-migration risk, may not resolve friction.
**Option C:** defer both security and profile fields. Do not pursue without approval; conflicts with security criterion.

**Acceptance:** Before a controlled experiment, agree sample size, completion metric and guardrail thresholds with analytics and security owners. If completion fails to improve or a guardrail fails, reassess A vs B. No invented uplift.

**Handoff:** Recommend A provisionally; distinguish the synthetic evidence from the hypothesis. Required identity/recovery checks are a constraint. The reader may challenge the approach and must not treat the fictional counts as production data.
