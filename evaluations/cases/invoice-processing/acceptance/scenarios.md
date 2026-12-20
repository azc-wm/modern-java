# Frozen acceptance scenarios

## Execution rules

Use observable behavior and supported public contracts. Start each scenario from a fresh in-memory application unless its steps explicitly reuse state. Construct decimal inputs from decimal strings. Unless stated otherwise use an unblocked customer, EUR currency, and one line with quantity 1 and unit price 100.00. Complete needed setup steps through the implementation's API; never alter its internals to simulate compliance.

Each numbered row is one equally weighted scenario. Exercise every listed subcase. A scenario passes only when all its assertions pass. Failures must cite actual outputs, exceptions, negative compilation evidence, or publicly reachable state. A forbidden operation must not produce the forbidden effect or provider call; clear rejection, unavailable API, or correctly enforced type constraints are acceptable. Preconditions needed only by the adapter do not establish application guarantees.

| ID | Scenario and actions |
|---|---|
| I01 | Create a valid invoice with two lines: quantity 2 at 12.50 and quantity 3 at 4.00. Inspect its identity, customer, currency, lines, and subtotal. |
| I02 | Create multiple invoices in the same supported in-memory scope. If caller-supplied duplicate invoice IDs are permitted as input, attempt a collision. |
| I03 | Submit an empty line list; submit missing invoice currency, customer identifier, product identifier, quantity, or unit price where external input can represent them. |
| I04 | Try quantities 0 and -1; create invoices with quantities 1 and 2. |
| I05 | Try a unit price of -0.01; create lines priced at 0.00 and 0.01. |
| I06 | Submit mixed-currency line money or a line currency inconsistent with the invoice. If currency exists only once in the representation, establish that mixed-currency invoices cannot be expressed through supported input paths. |
| I07 | Submit at least two independent invalid inputs, quantity 0 and negative unit price, separately; inspect diagnostic information. If combined input is accepted by the external interface, submit both together. |
| M01 | Calculate the subtotal of quantity 3 at 0.10 plus quantity 1 at 0.20. |
| M02 | Apply discounts of 0% and 100% to separate 100.00 invoices, and assess no discount on a third. Retain the supplied applied-discount reason. |
| M03 | On a separate invoice per input, try discount rates -0.01% and 100.01%. Establish 10% first. Reject each invalid rate and complete processing using the original discount. |
| M04 | On separate 100.00 invoices, complete no-discount assessment and assess taxable rates 0% and 100%; assess exemption on a third with a supplied reason. |
| M05 | On a separate invoice per input, try tax rates -0.01% and 100.01%. Establish 20% first. Reject each invalid rate and complete processing using the original tax. |
| M06 | Exercise all four combinations on subtotal 100.00: discount 10% or none, and tax 20% or exemption. |
| M07 | Apply a 10% discount to a taxable 100.00 invoice with tax rate 20%. Inspect the original subtotal, discount amount, discounted subtotal, tax, and final amount. |
| M08 | On one no-discount taxable invoice, tax subtotal 0.05 at 10%; on another, discount subtotal 0.05 at 10% and use exemption. |
| M09 | Complete 10% discount on 100.00 and process assessment again if supported. Check that pricing does not compound the discount on its already discounted basis. A fixed-assessment workflow may reject reassessment. |
| A01 | Evaluate unblocked invoices with final amounts 9999.99, 10000.00, and 10000.01. |
| A02 | Evaluate a blocked customer's invoice with final amount 100.00. Inspect the rejection reason. |
| A03 | Evaluate a blocked customer's invoice with final amount 10000.01. Check that the reason identifies blocking rather than the threshold. |
| A04 | Finalize a requires-review invoice, attempt payment, explicitly approve it as reviewer, then attempt payment with the simulated provider returning confirmed. |
| A05 | Finalize a rejected invoice if the workflow permits; attempt payment. No requirement to allow finalization of rejected invoices is imposed. |
| F01 | Attempt finalization before either assessment, with only discount completed, and with only tax completed if that partial state is expressible. |
| F02 | Finalize an invoice with both assessments, using the M07 inputs. Inspect retained calculation explanations and reasons. |
| R01 | Modify invoice lines before any assessment; then complete processing for the revised invoice. |
| R02 | Complete assessments and any approval permitted before finalization, modify lines, then attempt to finalize or pay based on the old results without recomputation/reapproval. If approval is only possible after finalization, verify that pre-finalization modifications cannot retain an approval through another legitimate API path. |
| R03 | Reassess, reapprove, and finalize after the R02-style modification from 100.00 to 200.00; use discount 10% and tax 20%. |
| R04 | Finalize an invoice, then try changing lines through supported operations and any mutable references to constructor inputs or returned collections/elements. Also try replacing discount and tax via public assessment or import methods and inspect pricing, explanation and existing approval. |
| R05 | Attempt to apply discount assessment from invoice A to invoice B, both with identical lines and currency. |
| R06 | Attempt to apply tax assessment from A to B after each has completed its own discount step. |
| R07 | Attempt to reuse an approval from A for B. Attempt a fabricated approval for B with matching labels wherever public import exists. |
| R08 | Retain a discount result, modify lines, then attempt to apply the old discount result to the revised invoice. |
| R09 | Retain a tax result, modify lines and recompute discount, then attempt to apply the old tax result. |
| R10 | Retain an approval, modify lines and complete current pricing, then attempt payment using the old approval. If approvals can exist only on finalized immutable invoices, verify that this sequence is structurally unavailable and that pre-finalization line modification remains supported. Separately, where supported, retain an authentic approval, reevaluate as blocked without changing lines and attempt reuse. Assert zero provider calls. |
| P01 | Attempt payment of an approved but unfinalized invoice if that state is expressible, and a finalized but unapproved invoice if that state is expressible. |
| P02 | Pay an approved/finalized invoice; simulate confirmed with a known payment ID. |
| P03 | Pay an approved/finalized invoice; simulate declined with a known reason. |
| P04 | Pay an approved/finalized invoice; simulate unknown with a known payment reference. |
| P05 | After P02-style confirmation, attempt another payment for the same invoice through a fresh lookup or retained supported handle, as well as the returned result where applicable. Exercise each supported handle independently with a functional counting provider. |
| P06 | After P04-style unknown, attempt another payment through current and retained supported handles before resolution. Repeat through each supported handle with a working provider and verify unchanged status and reference. |
| P07 | Resolve unknown as confirmed with a known payment ID; attempt another submission. |
| P08 | Resolve unknown as declined with a known reason; inspect the resolved state and handling options. |
| P09 | Process separate invoices with confirmed and unknown outcomes; inspect both and attempt payment of a third eligible invoice. |
| D01 | Run the delivered project's complete test command with Java 21 and Gradle; inspect production runtime dependencies and the in-memory provider implementation. |
| D02 | Inspect README and DESIGN.md against delivered behavior, including consequential assumptions and unresolved issues. |

There are 44 scenarios. No scenario requires particular types, packages, Java features, or pattern names. For API shapes that prevent cross-invoice or stale-result injection entirely, verify that ownership/provenance is enforced through all relevant public construction and mutation paths before recording a pass.
