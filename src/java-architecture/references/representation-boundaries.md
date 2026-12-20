# Representation Boundaries

## Table of contents

- [Essentials](#essentials)
  - [Problem](#problem)
  - [Guarantees](#guarantees)
  - [Decision criteria](#decision-criteria)
- [Detailed guidance](#detailed-guidance)
  - [Representation separation](#representation-separation)
  - [Boundary mapping](#boundary-mapping)
  - [Complexity accounting](#complexity-accounting)

## Essentials

### Problem

Representations belonging to different architectural concerns have different responsibilities, constraints, and reasons to change.

Sharing a representation across transport, domain, and persistence couples their respective contracts and allows requirements from one concern to influence unrelated concerns.

Structural similarity does not imply semantic equivalence. Two representations containing the same fields may describe different contracts.

### Guarantees

Distinguish between:

- Transport representations: communication contracts, serialization formats, and external compatibility.
- Domain representations: business meaning, intrinsic invariants, and business operations.
- Persistence representations: storage structure, persistence identity, relationships, and lifecycle requirements.

Separate representations allow each concern to establish its own guarantees and evolve independently, subject to explicit boundary mappings.

### Decision criteria

- Prefer concern-specific representations when contracts, invariants, lifecycles, or reasons to change differ.
- Keep serialization and persistence requirements from dictating domain representations.
- Restrict knowledge of multiple representations to boundary components responsible for their conversion.
- Prevent transport and persistence representations from propagating into business logic.
- Establish domain invariants when constructing domain representations from external data.
- Expose only information required by the receiving concern.
- Allow representation reuse when contracts genuinely align and independent evolution is not required.
- Do not introduce redundant representations or dedicated mapper classes solely to satisfy an architectural pattern.

## Detailed guidance

### Representation separation

#### Shared representation

```java
@Entity
class Invoice {
    @Id
    private UUID id;

    @JsonProperty("total_amount")
    private BigDecimal total;

    public void applyDiscount(BigDecimal discount) {
        total = total.subtract(discount);
    }
}
```

A single representation serves persistence, transport, and business logic.

Changes to serialization contracts, ORM requirements, or domain invariants affect the same type. Exposing the representation may also expose information or mutation capabilities unintended for external consumers.

#### Partial separation

```java
record InvoiceResponse(UUID id, BigDecimal totalAmount) {}

@Entity
class Invoice {
    @Id
    private UUID id;

    private BigDecimal total;

    public void applyDiscount(BigDecimal discount) {
        total = total.subtract(discount);
    }
}
```

Separates the external communication contract from the internal representation.

Persistence and domain concerns remain coupled. This may be sufficient for applications whose business representations closely align with their persistence requirements.

#### Concern-specific representations

```java
record InvoiceResponse(UUID id, BigDecimal totalAmount) {}

record Invoice(InvoiceId id, BigDecimal total) {
    Invoice {
        Objects.requireNonNull(id);
        Objects.requireNonNull(total);

        if (total.signum() < 0) {
            throw new IllegalArgumentException("Negative total");
        }
    }
}

@Entity
class InvoiceEntity {
    @Id
    UUID id;

    BigDecimal total;
}
```

`InvoiceResponse` owns the external field names, `InvoiceEntity` owns ORM identity and storage fields, and `Invoice` checks the non-negative total. A change to one contract requires reviewing its mapping without automatically changing the other two types.

### Boundary mapping

```java
static InvoiceResponse toResponse(Invoice invoice) {
    return new InvoiceResponse(
        invoice.id().value(),
        invoice.total()
    );
}

static Invoice toDomain(InvoiceEntity entity) {
    return new Invoice(
        new InvoiceId(entity.id),
        entity.total
    );
}
```

Transport components may know transport and domain representations. Persistence components may know persistence and domain representations. Domain components should not depend on transport or persistence representations.

Keep mapping logic local when conversion is simple. Extract dedicated mapping components when complexity, reuse, or testing requirements justify them.

### Complexity accounting

- Eliminated: cross-concern representation coupling and business logic reasoning about unrelated technical constraints.
- Centralized: representation conversion and boundary-specific adaptation.
- Displaced: compatibility management and structural transformations to concern boundaries.
- Introduced: additional types, mapping operations, and potential allocation costs.
