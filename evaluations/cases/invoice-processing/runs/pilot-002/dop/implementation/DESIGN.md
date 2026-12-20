# Design

## Data and contracts

`Invoice.Line`, `Discount`, `Tax`, `Assessment<T>`, `Finalized`, and the approval/payment outcome records are immutable data. Constructors validate local facts: identifiers and reasons are nonblank, quantities are positive, prices are nonnegative, and rates are in the inclusive 0–100 range. A discount marked as not applicable is represented as zero percent; applicable discounts retain a reason.

`Invoice` owns identity, lines, revision, current assessments, finalization, approval, and payment lifecycle. `replaceLines` requires a nonempty list and increments its revision, invalidating all attached discount, tax, and approval state. An `Assessment<T>` carries invoice id and revision; accepting it checks both, so foreign and stale assessments fail. The aggregate finalizes only after current discount and tax assessments exist. Finalization stores original subtotal, both assessment facts, discounted subtotal, tax amount, and total.

Approval is evaluated after finalization. A blocked customer is rejected first; otherwise a total strictly greater than 10,000 requires review, and all other invoices are approved. `approveAfterReview` converts a review-required decision to approval and requires a reason. Payment requires finalization and approval. Payment outcomes are distinct types: confirmed, declined, or unknown. Unknown blocks another submission until `resolveUnknown` records confirmed or declined. Confirmed blocks all subsequent attempts; declined may be retried.

## Structure and boundaries

All code is in the `invoice` package because the application is deliberately small. `Invoice` contains lifecycle invariants and domain data. `InvoiceService` coordinates payment submission; `PaymentProvider` defines the external boundary and includes a queue-backed in-memory implementation. `Main` is a runnable demonstration. Tests exercise public behavior without a framework.

## Invariants and failures

Invalid values fail at construction with `IllegalArgumentException`; invalid lifecycle operations fail with `IllegalStateException`. This is a small in-process API, so exceptions are used for contract violations rather than introducing a second validation-result layer. Business outcomes that are valid states are represented by sealed interfaces and records. Defensive `List.copyOf` prevents callers from changing invoice lines through aliases.

## Assumptions and trade-offs

Money is represented by `BigDecimal` and rounded to scale two with `HALF_UP` at each calculated monetary result (subtotal, discounted subtotal, tax, and total). Currency is a nonblank string, not a full ISO currency type; the aggregate accepts one currency for every line because unit prices have no separate currency field. Percentage rates are expressed as values from 0 to 100, such as `8.25` for 8.25%.

An assessment is treated as an internal, trusted calculation result; this model checks its invoice/revision provenance but does not authenticate callers or verify that a supplied value was produced by a particular policy. Approval decisions are cleared by line changes and by replacing discount or tax assessments. Finalization itself requires only discount and tax, as specified; approval is subsequently evaluated. The in-memory payment provider is deterministic and does not model persistence, concurrency, retries across process restarts, or real provider reconciliation. Unknown resolution must be supplied by a caller based on external knowledge. No database or concurrency guarantees are provided.

The boundary uses constructor exceptions for malformed input and lifecycle exceptions for misuse. A production integration could translate these into API-specific errors without changing the domain outcome types.
