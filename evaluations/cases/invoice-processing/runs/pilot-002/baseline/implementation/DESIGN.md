# Design

## Representations and structure

The `invoice` package contains a small, dependency-free domain API. `Invoice` is the lifecycle aggregate. `InvoiceLine`, `DiscountAssessment`, `TaxAssessment`, `ApprovalDecision`, and `FinalizedInvoice` are records. Currency is represented by `java.util.Currency`; amounts and percentages use `BigDecimal`. Lines are copied on construction and modification so callers cannot mutate the aggregate through a supplied list.

`PaymentProvider` is the boundary for payment execution, `PaymentRequest` describes the request, and `PaymentStatus` is a sealed set of confirmed, declined, unknown, and not-submitted outcomes. `InMemoryPaymentProvider` consumes configured outcomes for deterministic simulation.

## Contracts and invariants

Construction requires nonblank identifiers, a currency, and at least one valid line. Each line requires a nonblank product ID, positive integer quantity, and nonnegative price. Unit prices are normalized to two decimal places using HALF_UP. All line values inherit the invoice currency, avoiding mixed-currency line data.

Discount percentage and tax rate are each constrained to 0–100 inclusive. Discount amount is calculated from original subtotal; tax is calculated on subtotal less discount. Monetary calculations round to two decimals using HALF_UP. An exemption has zero tax and retains its reason. A zero discount uses a fixed no-discount reason; a positive discount requires a reason.

Assessments and approval decisions carry invoice ID and revision. Invoice operations create and consume them internally, and require the current revision. Editing lines increments revision and clears all assessments and approval. Reassessment also clears downstream tax or approval where needed. Finalization requires current discount and tax assessments and records the original subtotal, both assessments, and final amount. Finalized invoices reject line edits and reassessment.

Approval checks blocked account first, then whether final amount is strictly greater than 10,000, then approves. A review decision must be explicitly converted to approval with a nonblank reviewer before payment. Rejected decisions cannot be overridden through the review operation.

Payment requires finalization and a current approved decision. Declined outcomes may be retried. Unknown outcomes prohibit a new attempt until explicitly resolved as confirmed or declined. Confirmed outcomes prohibit all further attempts. This resolution API models an operator/provider reconciliation decision; it does not itself contact a provider.

## Failure and operation sequence

Invalid external values fail with `IllegalArgumentException` (or `NullPointerException` for required Java references); invalid lifecycle calls fail with `IllegalStateException`. This keeps the API lightweight while preserving actionable messages. Legal sequencing is: construct, assess discount, assess tax, evaluate approval, optionally resolve review approval, finalize, then pay. The implementation prevents skipping required steps; finalization itself does not require approval because the requirements only gate payment on approval.

## Trade-offs and assumptions

The aggregate is intentionally in-memory and not thread-safe. Persistence, concurrency control, identity generation, currency conversion, provider idempotency, and an external review workflow are outside scope. One `InvoiceLine` price is rounded to two decimals at input, matching ordinary currency minor units; percentage values retain caller precision. The in-memory provider accepts configured outcomes rather than inventing payment behavior. An empty outcome queue is a configuration error and throws before a result is produced.

Assessment and decision records are descriptive values; callers cannot attach arbitrary records to the aggregate. Package-private construction was not used because records remain convenient public result types, while aggregate methods maintain association and revision checks. There is no runnable CLI because the requested application has no specified user interface; the API is runnable through a Java caller and fully exercised by the test suite.
