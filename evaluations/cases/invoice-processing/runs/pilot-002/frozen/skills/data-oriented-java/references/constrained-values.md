# Constrained Values

## Essentials

### Problem

General-purpose representations admit values outside the domain's valid range. Consumers must then validate them, handle invalid possibilities, or rely on undocumented assumptions.

### Guarantees

- Intrinsic validity: the value satisfies all constraints that can be established from its own data.
- Contextual validity: the value satisfies constraints that depend on external information, system state, or a particular operation.

Intrinsic validity can be established during construction and preserved through immutable representations. Contextual validity may change independently of the value.

### Decision criteria

- Identify the valid value space of the domain concept.
- Prefer representations that exclude invalid values structurally where practical.
- Introduce dedicated types when their constraints provide meaningful guarantees to consumers.
- Establish all intrinsic invariants during construction.
- Preserve established invariants across transformations and composition.
- Validate contextual constraints where the necessary context is available.
- Convert untrusted representations into validated domain values at system boundaries.
- Avoid repeating validation for guarantees already established by the representation.
- Distinguish invalid construction from expected validation failures at external boundaries.
- Prefer the simplest representation that provides the required guarantees.

## Detailed guidance

### Construction guarantees

#### Unconstrained representation

```java
record Discount(BigDecimal percentage) {}
```

The representation admits negative percentages, percentages greater than one hundred, and null values.

#### Constrained representation

```java
record Discount(BigDecimal percentage) {
    Discount {
        Objects.requireNonNull(percentage);

        if (percentage.signum() < 0 ||
            percentage.compareTo(BigDecimal.valueOf(100)) > 0) {
            throw new IllegalArgumentException(
                "Discount must be between 0 and 100"
            );
        }
    }
}
```

The constructor rejects null percentages and values outside the inclusive range 0–100. This guarantee applies to constructed instances; the `Discount` reference can still be null, and contextual business rules remain unchecked.

### Composed invariants

Establish constraints involving multiple values within the representation that contains them.

```java
record DateRange(LocalDate start, LocalDate end) {
    DateRange {
        Objects.requireNonNull(start);
        Objects.requireNonNull(end);

        if (end.isBefore(start)) {
            throw new IllegalArgumentException(
                "End must not precede start"
            );
        }
    }
}
```

Individual dates cannot establish the validity of their relationship. The enclosing representation owns that invariant.

### Contextual constraints

A valid Discount may still exceed the maximum discount authorized for a particular customer, product, or operation.

Do not encode contextual constraints as permanent guarantees of a value unless the required context is part of its representation and remains stable.

Keep construction independent of databases, external services, and mutable system state.

### Complexity accounting

- Eliminated: redundant validation and defensive handling of excluded values.
- Centralized: intrinsic constraints and construction-time validation.
- Displaced: external input validation and contextual checks to appropriate boundaries.
- Introduced: potential dedicated types, construction failures, and representation conversion.
