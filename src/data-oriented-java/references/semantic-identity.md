# Semantic Identity

## Essentials

### Problem

Using the same general-purpose type for distinct domain identifiers permits accidental substitution even when their underlying values are valid.

### Guarantees

Distinguish between:

- Structural validity: the underlying value satisfies the required representation constraints.
- Semantic identity: distinct domain identities are represented by distinct types.
- Intrinsic validity: the identity satisfies its own domain invariants.
- Referential validity: the corresponding entity exists within the relevant context.

Distinct types establish semantic separation without proving intrinsic or referential validity. Structural constraints contribute to intrinsic validity; neither establishes identifier provenance.

### Decision criteria

- Prefer dedicated identity types when accidental substitution permits invalid operations or introduces unnecessary reasoning.
- Validate each identifier's own constraints at construction; a dedicated type alone does not establish them.
- Require identity presence when composing domain data that cannot be valid without it.
- Validate constraints that depend on external state, such as existence, uniqueness, authorization, or provenance, where the required context is available.

### Verification

Try swapping two valid identifiers, then using a correctly typed identifier for a missing or unauthorized entity. Keep primitive values local when substitution is harmless.

## Detailed guidance

### Identity representation

#### Implicit identity

```java
record Invoice(String id) {}
record Customer(String id) {}
```

A more structurally constrained alternative:

```java
record Invoice(UUID id) {}
record Customer(UUID id) {}
```

UUID narrows the space of representable values but preserves semantic ambiguity. Invoice and customer identifiers remain interchangeable.

#### Explicit identity

```java
record InvoiceId(UUID value) {}
record CustomerId(UUID value) {}

record Invoice(InvoiceId id) {}
record Customer(CustomerId id) {}
```

The constructor of `Invoice` now requires `InvoiceId`; passing a `CustomerId` is a compile-time error.

Null references, null component values, and incorrect identifier provenance remain possible.

#### Validated identity

```java
record InvoiceId(UUID value) {
    InvoiceId {
        Objects.requireNonNull(value);
    }
}

record Invoice(InvoiceId id) {
    Invoice {
        Objects.requireNonNull(id);
    }
}
```

The `InvoiceId` constructor rejects a missing UUID; the `Invoice` constructor independently rejects a missing identifier. Neither check proves that an invoice exists or that the UUID came from the correct source.

See [Constrained values](constrained-values.md) for construction-time and contextual validation, and [Optionality](optionality.md) for required presence and meaningful absence.
