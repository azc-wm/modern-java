# Encapsulation

## Essentials

### Problem

Exposing implementation details allows consumers to establish dependencies that may not belong to the intended contract.

Every accessible element increases the potential scope of change and the reasoning required to modify an implementation safely.

### Guarantees

- Private visibility restricts access to the declaring class and its enclosing nest.
- Package-private visibility restricts access to the declaring package.
- Protected visibility permits package access and constrained access through inheritance.
- Public visibility permits access wherever the declaring type and its module are accessible.

Visibility restricts direct access but does not prevent implementation details from leaking through exposed contracts.

### Decision criteria

- Default to the narrowest visibility compatible with legitimate consumers.
- Expose capabilities through meaningful operations rather than internal implementation components.
- Keep internal types, constructors, methods, and fields inaccessible unless their exposure is justified.
- Prevent public contracts from exposing internal or infrastructure-specific types.
- Avoid getters and setters that expose implementation state without a consumer requirement.
- Preserve the guarantees of exposed data, including protection against unintended mutation.
- Do not widen visibility solely for testing convenience.
- Account for framework access requirements without unnecessarily expanding the application API.
- Prefer enforceable boundaries over naming conventions.
- Align architectural access boundaries with mutation authority and invariant responsibility.

## Detailed guidance

### Capability access

#### Unrestricted implementation access

```java
public final class InvoiceRepository {
    public void save(Invoice invoice) { /* ... */ }
}

public final class InvoiceCalculator {
    public BigDecimal calculateTotal(Invoice invoice) { /* ... */ }
}
```

External consumers can bypass intended business operations and depend directly on implementation components.

#### Encapsulated capability

```java
final class InvoiceRepository {
    void save(Invoice invoice) { /* ... */ }
}

final class InvoiceCalculator {
    BigDecimal calculateTotal(Invoice invoice) { /* ... */ }
}

public final class Invoices {
    private final InvoiceRepository repository;
    private final InvoiceCalculator calculator;

    public Invoice create(CreateInvoice command) { /* ... */ }
}
```

Callers outside the package use `Invoices`; only package peers can access `InvoiceRepository` and `InvoiceCalculator` directly.

Internal components can evolve without requiring changes to external consumers, provided the exposed contract remains compatible.

### Contract leakage

```java
public InvoiceEntity find(InvoiceId id) { /* ... */ }
```

Restricting repository visibility does not establish effective encapsulation if public operations expose persistence representations.

```java
public Optional<Invoice> find(InvoiceId id) { /* ... */ }
```

See [Representation boundaries](representation-boundaries.md) for separating persistence data from the representations exposed by application operations.

### Complexity accounting

- Eliminated: dependencies prohibited by visibility restrictions and reasoning about their potential consumers.
- Centralized: responsibility for internal implementation decisions.
- Displaced: legitimate external interactions to explicit contracts.
- Introduced: potential API design and boundary enforcement costs.

Use existing components as public entrypoints when sufficient; restricting access does not require adding a facade or delegation layer.
