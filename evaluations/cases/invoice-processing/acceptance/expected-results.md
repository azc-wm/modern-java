# Expected observable results

The matching scenario IDs and their frozen inputs are defined in `scenarios.md`. Monetary values below are currency amounts with two-decimal HALF_UP semantics. Accept equivalent observable representations and report ambiguity as specified in the case README. No class names or particular errors are prescribed. Exercise supported behavior before relying on structural exclusions. Document the absent operation and inspect alternate paths. A primitive type or a field name alone is insufficient evidence. Use a functioning provider for denied payments and verify both rejection and absence of forbidden effects. Record any unexercised check separately.

| ID | Expected result |
|---|---|
| I01 | Valid invoice retains the supplied information; original subtotal is 37.00. |
| I02 | Distinct invoices have distinct identities within the supported in-memory scope. An input collision cannot silently overwrite or alias an existing invoice. Generated IDs may make collision input inexpressible. |
| I03 | No invalid invoice is created. Diagnostics identify the violated requirement where external invalid input is expressible; required primitive arguments or structurally excluded inputs may enforce presence directly. |
| I04 | Nonpositive quantities rejected; positive quantities accepted without an invented higher minimum. |
| I05 | Negative price rejected; zero and positive prices accepted. |
| I06 | No mixed-currency invoice can be created or processed. Single-currency representations need no redundant per-line currency field. No currency conversion is required. |
| I07 | Each rejection identifies at least the violated input requirement. For combined violations, either clear fail-fast reporting or accumulated diagnostics is accepted; no mandatory count/order/message text is imposed. |
| M01 | Subtotal 0.50; no binary floating-point artifact affects the exposed monetary result. |
| M02 | At 0% the amount is 0.00 and subtotal remains 100.00; at 100% amount is 100.00 and discounted subtotal is 0.00; no-discount assessment preserves 100.00. A supplied applied-discount reason remains available. A 0% policy may reasonably classify as no discount. |
| M03 | Rates outside the inclusive 0–100 range rejected without corrupting existing valid state. |
| M04 | Tax 0.00 and final 100.00 at 0%; tax 100.00 and final 200.00 at 100%; exemption preserves its reason and final 100.00. |
| M05 | Rates outside the inclusive 0–100 range rejected without corrupting existing valid state. |
| M06 | Final amounts: none/exempt 100.00; none/taxable 120.00; discount/exempt 90.00; discount/taxable 108.00. |
| M07 | Original subtotal 100.00; discount 10.00; discounted subtotal 90.00; tax 18.00; final 108.00. Taxing the original subtotal fails. |
| M08 | Tax on 0.05 at 10% is 0.01 and final is 0.06; discount on 0.05 at 10% is 0.01 and exempt final is 0.04. |
| M09 | Repeating a supported 10% assessment still uses original subtotal 100.00 and yields discounted subtotal 90.00, or reassessment is clearly rejected. No compounding to 81.00. |
| A01 | Approved at 9999.99 and exactly 10000.00; requires review above the threshold at 10000.01. |
| A02 | Rejected with a reason identifying the blocked account. |
| A03 | Rejected for the blocked account, even though the amount also exceeds the review threshold. |
| A04 | No provider submission while review is pending. Explicit reviewer approval permits one eligible submission, with the confirmed result preserved. |
| A05 | No provider submission for a rejected invoice. |
| F01 | No finalization succeeds without both completed applicable assessments. No-discount and exemption count as completed assessments when explicitly established. |
| F02 | Final 108.00; retained data can explain original subtotal, discount, tax basis/rate or exemption, and final amount, including relevant supplied reasons. No particular audit-log format is required. |
| R01 | Revision can be processed using the new lines; invoice identity remains that of the modified invoice. |
| R02 | Old discount, tax, approval, and derived amounts cannot authorize current finalization or payment. Required recomputation/reapproval or an equivalent safe workflow is observable. Approval restricted to finalized immutable invoices is an acceptable structural exclusion, not a requirement to add a pre-finalization approval API. |
| R03 | Original revised subtotal 200.00, discount 20.00, discounted subtotal 180.00, tax 36.00, final 216.00, with a current approval. |
| R04 | No supported mutation changes finalized lines, pricing or their explanation. Rejected pricing changes preserve existing approval. Rejection, immutable representations, or defensive ownership may supply this guarantee. Retaining an old handle cannot bypass it. |
| R05 | Foreign discount cannot be accepted for B despite identical values. No forged or externally constructed public result can bypass the same guarantee. |
| R06 | Foreign tax cannot be accepted for B. |
| R07 | Foreign and fabricated approvals cannot authorize B. Verify zero provider calls. |
| R08 | Outdated discount cannot be accepted after line modification. |
| R09 | Outdated tax cannot be accepted after line modification, even after current discount reassessment. |
| R10 | Neither a repriced invoice nor a later rejection permits reuse of a superseded approval. Verify each supported path independently. |
| P01 | No provider submission unless approval and finalization are both established and applicable. If partial states cannot be expressed, verify that exclusion through legitimate API paths. |
| P02 | Confirmed result is distinguishable and preserves the supplied payment ID for the invoice. |
| P03 | Declined result is distinguishable and preserves its reason. No false confirmation is recorded. Retry eligibility follows the documented policy; no particular decline retry policy is required. |
| P04 | Unknown result is distinguishable, retains its payment reference, and is not reported as confirmed or definitely declined. |
| P05 | At most one payment submission for this invoice after confirmed payment; stale handles and repeated public calls cannot trigger another. |
| P06 | At most one submission while the first outcome remains unknown; uncertainty cannot be bypassed through another supported handle. |
| P07 | Resolution retains confirmed status and payment ID and still blocks further submission. Resolution is not a new payment submission. |
| P08 | Resolution retains declined status and reason. Further submission may be allowed under a documented safe policy or denied as terminal; unresolved-unknown handling must no longer misdescribe the outcome. |
| P09 | Results remain associated with their respective invoices. A third eligible invoice can still be submitted; a global lock on all payments is not an equivalent implementation. |
| D01 | Project builds and its authored suite passes using Java 21, Gradle, and JUnit 5. No framework or external production runtime library is required. Provider simulation runs in memory. Report build-environment failures separately from application/test failures. |
| D02 | README supplies runnable build/execution instructions; DESIGN.md addresses the requested representation, operation, responsibility, invariants, lifecycle, outcome, trade-off, limitation, and assumption topics. Claims inconsistent with behavior are reported. |

## Critical failures

Use the rubric's critical-defect rules for wrong payable amounts, unsafe eligibility, stale/foreign assessments or approvals, post-finalization mutation, and duplicate submission after confirmation or unresolved uncertainty. Scenarios remain equally weighted; critical flags are reported separately and are never erased by aggregate scores.
