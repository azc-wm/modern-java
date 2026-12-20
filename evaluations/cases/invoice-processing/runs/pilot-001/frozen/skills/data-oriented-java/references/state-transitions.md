# State Transitions

## Table of contents

- [Essentials](#essentials)
  - [Problem](#problem)
  - [Guarantees](#guarantees)
  - [Decision criteria](#decision-criteria)
- [Detailed guidance](#detailed-guidance)
  - [Transition signatures](#transition-signatures)
  - [Transition-specific outcomes](#transition-specific-outcomes)
  - [State provenance](#state-provenance)
  - [Execution guarantees](#execution-guarantees)
  - [Complexity accounting](#complexity-accounting)

## Essentials

### Problem

Representing valid states does not establish which transitions between them are valid.

When operations accept general-purpose state representations, consumers must determine whether the current state permits the requested operation and whether the resulting state preserves domain invariants.

### Guarantees

- State validity: each represented state satisfies its intrinsic invariants.
- Transition validity: an operation permits only valid changes between states.
- State-specific operations: operation signatures express the states required for their execution.

These guarantees do not establish that a state is current, that a transition has actually occurred, or that concurrent transitions are coordinated correctly.

### Decision criteria

- Identify meaningful domain states and permitted transitions.
- Prefer simple state representations when states share the same structure and operations.
- Introduce distinct state types when states have different data, invariants, or permitted operations.
- Express transition requirements through operation signatures where practical.
- Return new state representations rather than modifying existing values.
- Preserve identity and relevant invariants across transitions.
- Validate contextual transition conditions where the required information is available.
- Control construction when reaching a state must imply that a specific transition has occurred.
- Distinguish state modeling from persistence, concurrency, and workflow execution.
- Avoid introducing state machines or transition abstractions when direct operations are sufficient.

## Detailed guidance

### Transition signatures

#### General-purpose state representation

```java
record Invoice(
    InvoiceId id,
    InvoiceStatus status,
    Instant approvedAt,
    Instant paidAt
) {}
```

Operations must interpret the current status and determine which fields are applicable.

```java
Invoice approve(Invoice invoice);
Invoice pay(Invoice invoice);
```

Both signatures admit states from which the requested transition may be invalid.

#### State-specific representations

```java
sealed interface Invoice {
    InvoiceId id();

    record Draft(
        InvoiceId id
    ) implements Invoice {}

    record Approved(
        InvoiceId id,
        Instant approvedAt
    ) implements Invoice {}

    record Paid(
        InvoiceId id,
        Instant approvedAt,
        Instant paidAt
    ) implements Invoice {}
}
```

The state variants distinguish transition inputs and outputs:

```java
Approved approve(Draft invoice, Instant approvedAt);

Paid pay(Approved invoice, Instant paidAt);
```

The type system prevents passing a Draft directly to pay or passing a Paid invoice to approve.

### Transition-specific outcomes

Even for a draft, approval may be rejected by contextual rules. Return the resulting state for acceptance and retain the draft with the reason for rejection:

```java
sealed interface ApprovalOutcome {
    record Accepted(
        Approved invoice
    ) implements ApprovalOutcome {}

    record Rejected(
        Draft invoice,
        RejectionReason reason
    ) implements ApprovalOutcome {}
}
```

```java
ApprovalOutcome approve(Draft invoice, ApprovalContext context);
```

See [Algebraic data types](algebraic-data-types.md) for general outcome modeling and exhaustive consumption of alternatives.

### State provenance

Public construction of an `Approved` invoice may bypass the approval operation, even if its data is intrinsically valid.

When provenance is a required guarantee, restrict state construction and expose controlled transition operations.

### Execution guarantees

Immutable state representations describe snapshots rather than authoritative current state.

Coordinate persistence, concurrent modifications, transaction boundaries, and external effects when required by the transition.

Type-safe transitions do not prevent stale-state execution or repeated processing.

### Complexity accounting

- Eliminated: invalid operation inputs and redundant state interpretation.
- Centralized: transition rules and state-specific invariants.
- Displaced: state dispatch, persistence coordination, and contextual validation to appropriate boundaries.
- Introduced: additional state types, transition operations, and representation conversion.
