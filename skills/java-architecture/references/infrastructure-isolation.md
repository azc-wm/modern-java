# Infrastructure Isolation

## Essentials

### Problem

Infrastructure introduces technical constraints, external dependencies, side effects, and failure modes that should not dictate business logic.

Localize these concerns to prevent technical changes from propagating into unrelated business operations.

### Guarantees

- Encapsulation: infrastructure details remain behind a meaningful API.
- Dependency inversion: infrastructure implementations depend on application-defined contracts.
- Structural isolation: prohibited dependencies are prevented by enforceable boundaries.

These guarantees are independent. An interface alone does not establish architectural isolation.

### Decision criteria

- Express infrastructure operations in terms meaningful to the application.
- Keep technical representations, protocols, and implementation details outside business logic.
- Prefer concrete encapsulated components when they provide sufficient isolation.
- Introduce ports when dependency inversion, independent evolution, testability, or implementation substitution justifies them.
- Define ports according to application needs, not infrastructure APIs.
- Make relevant side effects, failure semantics, and consistency guarantees explicit.
- Assemble implementations at composition boundaries.
- Avoid abstractions that introduce no additional guarantees.

## Detailed guidance

### Isolation mechanisms

#### Embedded infrastructure

```java
final class InvoiceService {
    private final EntityManager entityManager;
}
```

Business operations directly depend on infrastructure mechanisms. Technical changes can propagate throughout business logic.

#### Encapsulated infrastructure

```java
final class InvoiceRepository {
    private final EntityManager entityManager;

    Optional<Invoice> find(InvoiceId id) { /* ... */ }
}

final class InvoiceService {
    private final InvoiceRepository repository;
}
```

Localizes persistence mechanisms behind a meaningful API. Consumers remain coupled to a concrete component but not its internal implementation.

#### Ports and adapters

```java
interface InvoiceStore {
    Optional<Invoice> find(InvoiceId id);
    void save(Invoice invoice);
}

final class JpaInvoiceStore implements InvoiceStore {
    // Infrastructure implementation.
}

final class InvoiceService {
    private final InvoiceStore store;
}
```

Inverts the dependency by making the contract application-owned. A single implementation can justify a port when dependency direction matters.

### Ports and adapters

- Inbound port: an operation exposed by the application.
- Inbound adapter: translates external interactions into application operations.
- Outbound port: a capability required by the application.
- Outbound adapter: implements that capability using external infrastructure.

A port does not necessarily require a Java interface. An adapter must bridge a meaningful boundary rather than merely introduce delegation.

### Complexity accounting

- Eliminated: direct coupling to isolated infrastructure mechanisms.
- Centralized: technical interactions and adaptation.
- Displaced: dependency composition and contract translation.
- Introduced: potential interfaces, adapters, configuration, and contract testing.
