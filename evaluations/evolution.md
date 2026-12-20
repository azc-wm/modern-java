# L2 implementation and evolution

Give only the initial brief to a fresh subject. Save the implementation and run independent checks before revealing the follow-up in the same workspace. Apply the same briefs and test inputs across conditions. The evaluator keeps the checks private.

## Supplier integration

Initial brief — Implement a Java 21 order lookup against a provided in-memory supplier with responses containing a supplier code and a display name. Return found or missing. Preserve existing client behavior. Provide tests.

Follow-up — The supplier now returns a nested profile, can be unavailable and reports disabled suppliers separately. An outage must not mark a supplier missing or disable an existing order. Keep the original successful lookup behavior and test the change.

Checks — Exercise a present, absent, disabled and unavailable supplier. Verify pre-existing order state after failure. Record where supplier fields and failure codes are interpreted. Inspect whether unrelated consumers changed. Do not reward an interface by itself.

## Purchase-order eligibility

Initial brief — Implement an invoice submission operation in Java 21. Purchasing owns PO eligibility, initially an approved order with sufficient remaining balance. Rejected invoices must never reach the submission provider. Use in-memory dependencies and provide tests.

Follow-up — Purchasing replaces its approved flag with pending, approved and suspended states. Only approved orders remain eligible. A later suspension supersedes an earlier approval even when lines have not changed. Preserve existing invoice callers where possible.

Checks — Test exact balance and insufficient balance, changes between decisions, a previously approved order now suspended, and one successful submission. Count calls using a working provider. Record any purchasing policy duplicated in billing. Check whether a storage-only change leaks through the public contract.

## Assessment

Record functional regressions, critical defects, caller obligations, observed propagation of each change and unnecessary machinery separately. Compare the before and after contracts and tests. File counts are descriptive. A single task cannot establish general maintainability.
