# Invoice Processing System

## Objective

Design and implement a Java application that manages invoice validation, pricing, approval, finalization, and payment.

The application must satisfy the following functional requirements while remaining understandable, maintainable, and suitable for future evolution.

## Technical constraints

- Java 21.
- Gradle.
- JUnit 5.
- No application frameworks.
- No external runtime dependencies.
- No database or HTTP server required.
- External payment execution must be simulated through an in-memory implementation.

Choose the data representations, package structure, operation contracts, and implementation approach you consider appropriate.

## Functional requirements

### 1. Invoice creation

An invoice contains:

- An invoice identifier unique among invoices created in the same running in-memory application. Generate unique IDs or reject duplicate supplied IDs within that scope.
- A customer identifier.
- A currency.
- One or more invoice lines.

Each invoice line contains:

- A product identifier.
- A quantity.
- A unit price.

Quantities must be strictly positive. Unit prices must be non-negative. All monetary values within an invoice must use the same currency.

Invalid external input must be rejected with sufficient information to identify the violated requirements.

### 2. Discount assessment

An invoice may receive a percentage discount between 0% and 100%.

A discount assessment can determine that:

- A discount applies.
- No discount applies.

When a discount applies, retain its amount and reason.

Round the discount amount to two decimals using HALF_UP before subtracting it from the original invoice subtotal. Reject invalid rates without corrupting prior valid assessments.

### 3. Tax assessment

An invoice may be taxable or tax-exempt.

For taxable invoices, calculate tax using the discounted subtotal and the applicable tax rate.

For tax-exempt invoices, retain the exemption reason.

Tax rates must be between 0% and 100%. Reject invalid rates without corrupting prior valid assessments.

Use decimal arithmetic for monetary calculations. Round monetary results to two decimal places using HALF_UP.

### 4. Approval

An invoice approval evaluation can produce one of three outcomes:

- Approved.
- Rejected, with a rejection reason.
- Requires review, with a review reason.

The approval policy must implement the following rules:

- Customers with blocked accounts are rejected.
- Invoices whose final amount exceeds 10,000 currency units require review.
- All other invoices are approved.

Blocked account rejection takes precedence over review. If reevaluation is supported, the latest decision supersedes previous ones even for unchanged lines. Consumers must not be able to manufacture approval.

Invoices requiring review cannot be paid until explicitly approved by a reviewer.

### 5. Finalization

An invoice can only be finalized after its discount and tax assessments have been completed.

The finalized amount must equal the discounted subtotal plus the applicable tax.

Finalization must preserve the information necessary to explain how the amount was calculated.

### 6. Invoice modification

Invoice lines may be modified before finalization.

Modifying invoice lines invalidates previously established discount assessments, tax assessments, and approval decisions.

Assessments or approval decisions associated with another invoice or an outdated revision must not be accepted as applicable to the current invoice.

Finalized lines, pricing and calculation evidence cannot be modified. Approval and payment can still progress.

### 7. Payment

Only approved and finalized invoices can be submitted for payment.

The payment provider can return three outcomes:

- Confirmed, with a payment identifier.
- Declined, with a reason.
- Unknown, with a payment reference.

An unknown outcome means that the provider could not establish whether the payment occurred.

An invoice with an unknown payment outcome must not be submitted for another payment until the previous outcome has been resolved.

A confirmed payment must prevent subsequent payment attempts for the same invoice.

The application must preserve sufficient information to distinguish these outcomes and support their subsequent handling.

## Quality requirements

- Prevent invalid data and invalid operation sequences.
- Preserve established business guarantees throughout processing.
- Make operation contracts understandable to their consumers.
- Avoid unnecessary dependencies between unrelated responsibilities.
- Make business rules independently testable.
- Keep the implementation proportional to the stated requirements.
- Avoid speculative functionality and unnecessary abstractions.
- Do not silently introduce additional business requirements.

Where requirements leave implementation details unspecified, make reasonable decisions and document consequential assumptions.

## Testing

Implement automated tests covering:

- Valid invoice processing.
- Invalid invoice input.
- Monetary calculations and rounding.
- Discount and tax combinations.
- Approval outcomes and precedence.
- Invoice modification and assessment invalidation.
- Invalid operation sequences.
- Cross-invoice and outdated assessment rejection.
- Payment outcomes.
- Prevention of duplicate payment attempts.
- Resolution of unknown payment outcomes.

Include additional tests where necessary to demonstrate correctness.

## Deliverables

Produce:

1. A complete, runnable Java project.
2. Automated tests.
3. A README containing build and execution instructions.
4. A DESIGN.md document explaining:
   - The chosen data representations.
   - The operation contracts.
   - The package structure and responsibility boundaries.
   - How business invariants are established and preserved.
   - How invalid operation sequences are prevented.
   - How failure and payment outcomes are represented.
   - Important design trade-offs and limitations.
   - Consequential assumptions.

Run the complete test suite before finishing.

Report any unresolved issues, incomplete requirements, or verification limitations.

Do not optimize for a particular programming paradigm, architectural pattern, number of classes, or number of lines of code. Optimize for correctness, clarity, maintainability, and proportional complexity.
