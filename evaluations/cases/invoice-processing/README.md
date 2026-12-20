# Invoice processing — prospective revision 2

The neutral task is [prompt.md](prompt.md). Acceptance scenarios and expected observable results are frozen before either implementation is launched. The case tests invoice invariants, decimal pricing, lifecycle and revision handling, and payment uncertainty without prescribing representation or architecture.

The [results index](../../results/README.md) separates blocked pilot-001 and completed pilot-002. Both used revision 1. Use frozen inputs for historical reproduction. The live revision keeps 44 scenario IDs but strengthens their checks. Scores across revisions are not interchangeable.

`seed/` contains only neutral Gradle build configuration for Java 21 and JUnit 5.11.4, with no production or test source, solution guidance, or repository instructions. Both subjects would receive the same seed. `runtime.json` records the intended equal toolchain and resource settings. Dependency preparation operates on a copy outside the repository; the isolated smoke-test source is a Java-version assertion and is never part of a subject's initial workspace.

## Ambiguity policy

Accept generated identifiers or caller-supplied identifiers with enforced uniqueness within the application's supported in-memory scope. Do not require UUIDs or a global distributed identity service. Customer/product identifiers need domain-appropriate presence; no identifier format is prescribed.

For M08 the prompt fixes the discount amount rounding stage. For other calculations follow the documented intermediate precision policy where the prompt leaves it open. Freeze exact expected values for inputs on which reasonable compliant interpretations agree, and record any additional scale-sensitive behavior separately. Extra unit-price precision is not automatically invalid; its treatment must be documented and coherent with the stated two-decimal HALF_UP monetary results.

Approval may occur before or after finalization; payment requires both current approval and finalization. Explicit reviewer approval need only override a requires-review outcome; the specification does not authorize overriding blocked-account rejection. Do not demand revocation when unrelated external account state changes unless the implementation claims that behavior.

Discount reassessment must invalidate any tax/approval derived from the replaced pricing basis, or the API must prevent such reassessment within a fixed processing attempt. No particular workflow for changing policies or rates is required. Line modification before finalization is required and must invalidate prior dependent results.

Payment-decline retry policy is unspecified. Accept either a documented terminal decline or a safe retry policy. An unresolved unknown or confirmed payment always blocks another submission. Unknown resolution must handle confirmed and declined results; representing a still-unknown result is also acceptable. A resolution mechanism may be an explicit supplied provider response or a simulated provider inquiry; do not require a real payment network.

Concurrency, durable persistence, restart recovery, partial payments, refunds, exchange-rate conversion, dates, tax jurisdictions, and real provider idempotency are outside this task. Sequential safety is required. Do not add hidden requirements for these concerns.
