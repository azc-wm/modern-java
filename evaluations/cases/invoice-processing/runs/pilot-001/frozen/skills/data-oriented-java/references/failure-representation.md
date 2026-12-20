# Failure Representation

## Table of contents

- [Essentials](#essentials)
  - [Problem](#problem)
  - [Guarantees](#guarantees)
  - [Decision criteria](#decision-criteria)
- [Detailed guidance](#detailed-guidance)
  - [Implicit failure representation](#implicit-failure-representation)
  - [Domain-specific outcomes](#domain-specific-outcomes)
  - [Exceptional failures](#exceptional-failures)
  - [Construction and validation failures](#construction-and-validation-failures)
  - [Failure propagation](#failure-propagation)
  - [Generic result abstractions](#generic-result-abstractions)
  - [Failure translation](#failure-translation)
  - [Complexity accounting](#complexity-accounting)

## Essentials

### Problem

When operations represent failures through ambiguous values, generic exceptions, or undocumented conventions, consumers must infer what happened, whether recovery is possible, and which guarantees remain valid.

Treating every unsuccessful outcome as an exception obscures meaningful domain alternatives. Treating every possible failure as an explicit result introduces unnecessary handling and propagation requirements.

### Guarantees

- Domain-specific outcomes communicate meaningful alternatives and their associated data.
- Closed failure representations support exhaustive handling of declared alternatives.
- Exceptional control flow allows failures to propagate without requiring every intermediate operation to interpret them.
- Structured failure information preserves the context required for meaningful recovery or diagnosis.

Neither typed outcomes nor exceptions automatically establish recoverability, transactional consistency, or the absence of partial effects.

### Decision criteria

- Distinguish legitimate operation outcomes from failures to fulfill the operation contract.
- Classify failures relative to the responsibility and abstraction level of the operation.
- Represent meaningful domain alternatives explicitly when consumers need to distinguish them.
- Use exceptions when normal execution cannot continue and local interpretation is unnecessary.
- Preserve the information required to understand, recover from, or diagnose a failure.
- Distinguish invalid construction from expected rejection of untrusted input.
- Handle failures where sufficient context and authority exist to make a meaningful decision.
- Propagate failures without unnecessary interpretation or transformation.
- Translate failures when crossing boundaries with different semantic contracts.
- Distinguish failure to complete an operation from uncertainty about whether it completed.
- Introduce generic result abstractions only when common composition or propagation requirements justify them.
- Avoid exposing implementation-specific failures through unrelated domain contracts.
- Prefer the simplest failure representation that preserves the required meaning and guarantees.

## Detailed guidance

### Implicit failure representation

```java
boolean approveInvoice(Invoice invoice);
```

A negative result does not distinguish rejection, missing information, an invalid lifecycle state, or an inability to perform the operation.

Consumers may need additional queries, conventions, or implementation knowledge to determine what happened.

A boolean remains appropriate when the operation represents a genuinely binary proposition and no additional distinctions are required.

### Domain-specific outcomes

```java
sealed interface ApprovalOutcome {
    record Approved(
        ApprovedInvoice invoice
    ) implements ApprovalOutcome {}

    record Rejected(
        RejectionReason reason
    ) implements ApprovalOutcome {}

    record RequiresReview(
        ReviewReason reason
    ) implements ApprovalOutcome {}
}
```

```java
ApprovalOutcome evaluateApproval(DraftInvoice invoice, ApprovalPolicy policy);
```

Rejection and review are legitimate outcomes of evaluating an invoice, not necessarily failures to perform the evaluation.

Each alternative communicates its meaning and carries the information relevant to subsequent decisions.

Do not force domain outcomes into a binary success-or-failure abstraction when the domain contains meaningful alternatives beyond that distinction.

### Exceptional failures

An operation may be unable to fulfill its contract because of unavailable resources, violated programming assumptions, or unexpected execution conditions.

Use exceptions when intermediate consumers cannot meaningfully interpret or recover from such failures.

Do not classify failures solely by their technical origin. A timeout may be exceptional for an invoice approval operation but a meaningful outcome for a communication or recovery component.

Use checked exceptions when an explicit exception contract is justified. Use unchecked exceptions when mandatory handling at every relevant call site would introduce unnecessary obligations.

Do not convert programming defects into ordinary domain outcomes.

### Construction and validation failures

Distinguish constructing a value from evaluating whether external input can become that value.

```java
record Quantity(int value) {
    Quantity {
        if (value <= 0) {
            throw new IllegalArgumentException(
                "Quantity must be positive"
            );
        }
    }
}
```

The constructor prevents invalid instances from being created through ordinary construction.

When invalid external input is an expected possibility, provide an explicit validation operation.

```java
sealed interface QuantityValidation {
    record Valid(Quantity quantity) implements QuantityValidation {}
    record Invalid(QuantityViolation violation) implements QuantityValidation {}
}
```

```java
QuantityValidation validateQuantity(int value);
```

Keep intrinsic invariants enforced by the value itself. Avoid maintaining independent, potentially inconsistent definitions of validity across constructors and validation operations.

### Failure propagation

Handle failures at the narrowest boundary that has sufficient context to make a meaningful decision.

An intermediate operation should not catch, log, wrap, or reinterpret a failure merely because it can observe it.

When composing typed outcomes, continue with subsequent operations only when their prerequisites have been established.

Distinguish fail-fast composition from independent validation. Stop when subsequent operations depend on a failed prerequisite; accumulate violations when independent checks can provide useful additional information.

For effectful operations, distinguish confirmed failure from an unknown outcome. A communication timeout does not establish that the requested external action did not occur.

Do not retry operations solely because a failure appears transient. Consider whether repetition is safe and whether the previous execution may already have produced effects.

### Generic result abstractions

A generic result type can represent computations that share a meaningful success-or-failure contract.

```java
sealed interface Result<T, E> {
    record Success<T, E>(T value) implements Result<T, E> {}
    record Failure<T, E>(E error) implements Result<T, E> {}
}
```

Use generic results when multiple operations benefit from common transformation, composition, or propagation semantics.

Prefer domain-specific outcomes when alternatives have distinct meanings, structures, or continuation requirements that a generic success-or-failure distinction would obscure.

Avoid introducing generic result wrappers merely to eliminate exceptions or imitate functional programming conventions.

### Failure translation

Translate failures when crossing boundaries that expose different responsibilities or semantic contracts.

A persistence constraint violation may represent a meaningful domain conflict when the affected constraint is known and its meaning is established.

Do not translate unrelated technical failures into domain rejections merely to maintain a uniform return type.

Preserve diagnostic causes and relevant context without exposing technical implementation details through domain or external contracts.

Translate failure meaning rather than merely replacing its representation.

### Complexity accounting

- Eliminated: ambiguous failure signals, repeated failure classification, and unnecessary interpretation of unsuccessful outcomes.
- Centralized: outcome classification, failure translation, and recovery decisions.
- Displaced: technical diagnosis and execution recovery to responsible boundaries.
- Introduced: additional outcome types, explicit handling requirements, exception contracts, and potentially composition abstractions.

Represent failures according to their meaning and the decisions they enable.
