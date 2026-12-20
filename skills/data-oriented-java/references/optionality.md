# Optionality

## Essentials

### Problem

Implicit optionality introduces ambiguity about whether a value is required, absent, unknown, or invalid.

Nullable representations allow absence even when the domain requires presence, forcing consumers to establish guarantees that the representation does not provide.

### Guarantees

- Required value: absence is excluded from valid constructed instances.
- Optional value: presence and absence are explicitly represented.
- Meaningful absence: distinct reasons for absence remain distinguishable when required by the domain.

Java reference types remain nullable unless additional constraints or tooling establish otherwise. Optional makes absence explicit but does not prevent the Optional reference itself from being null.

### Decision criteria

- Require values that are necessary for the represented concept to be valid.
- Represent legitimate absence explicitly.
- Establish non-null guarantees during construction.
- Prefer Optional for binary presence or absence when it improves the contract.
- Distinguish different absence semantics when they require different consumer behavior.
- Prefer empty collections when absence and emptiness are semantically equivalent.
- Avoid sentinel values that overload otherwise meaningful representations.
- Avoid introducing optional fields to accommodate mutually exclusive domain states.
- Convert external nullability into appropriate domain representations at system boundaries.
- Account for serialization, persistence, and framework constraints without unnecessarily weakening domain guarantees.

## Detailed guidance

### Presence and absence

#### Implicit optionality

```java
record Customer(CustomerId id, Email secondaryEmail) {}
```

The representation does not communicate whether secondaryEmail is required or whether null represents legitimate absence.

#### Explicit optionality

```java
record Customer(CustomerId id, Optional<Email> secondaryEmail) {
    Customer {
        Objects.requireNonNull(id);
        Objects.requireNonNull(secondaryEmail);
    }
}
```

The representation establishes that a customer requires an identity but may legitimately lack a secondary email.

### Meaningful absence

An unscheduled delivery and a delivery for which scheduling is inapplicable require different decisions:

```java
sealed interface DeliveryDate {
    record Scheduled(LocalDate date) implements DeliveryDate {
        public Scheduled {
            Objects.requireNonNull(date);
        }
    }

    record NotScheduled() implements DeliveryDate {}
    record NotApplicable() implements DeliveryDate {}
}
```

Each alternative communicates a distinct domain meaning without overloading null or sentinel values.

See [Algebraic data types](algebraic-data-types.md) for closed alternatives and exhaustive handling beyond absence modeling.

### Collection semantics

Prefer an empty collection when the domain represents zero elements.

Distinguish an empty collection from unavailable or unknown collection contents when consumers require that distinction.

Do not introduce Optional around collections solely to represent emptiness.

### Complexity accounting

- Eliminated: ambiguous null handling, sentinel interpretation, and redundant presence checks for required values.
- Centralized: presence guarantees and absence semantics.
- Displaced: external null handling and representation conversion to system boundaries.
- Introduced: potential wrapper types, explicit alternative handling, and integration costs.
