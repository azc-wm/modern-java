# Capability Boundaries

## Essentials

### Problem

Incorrect capability boundaries distribute cohesive responsibilities across unrelated components or group responsibilities that evolve independently.

Deriving architectural boundaries directly from database schemas, entities, or technical components can fragment business logic and introduce unnecessary coordination.

### Decision criteria

- Identify capabilities through business responsibilities and operations rather than persistence structures.
- Group responsibilities that share business rules, invariants, lifecycle, and reasons to change.
- Establish explicit responsibility for business decisions and state transitions.
- Keep dependent entities within the capability responsible for their lifecycle.
- Separate capabilities when their responsibilities and evolution justify independent contracts.
- Distinguish business capabilities from use cases that coordinate them.
- Evaluate boundary quality through actual change patterns and dependency relationships.
- Avoid fragmentation that requires frequent cross-boundary access to implementation details.
- Prefer coarse-grained boundaries when domain understanding is incomplete. Refine them as evidence emerges.

## Detailed guidance

### Structural alternatives

#### Entity-oriented boundaries

```text
invoice/
invoice-line/
invoice-tax/
invoice-discount/
purchase-order/
purchase-order-line/
```

Separating invoice lines, taxes, and discounts requires cross-component coordination for changes whose invariants may all belong to invoicing.

#### Capability-oriented boundaries

```text
invoicing/
├── Invoice.java
├── InvoiceLine.java
├── InvoiceTax.java
├── InvoiceDiscount.java
└── Invoices.java

purchasing/
├── PurchaseOrder.java
├── PurchaseOrderLine.java
└── PurchaseOrders.java
```

Invoice lines do not require an independent capability when their lifecycle and invariants belong to invoicing.

### Boundary assessment

Indicators that responsibilities belong together:

- Shared invariants and lifecycle.
- Frequent coordinated changes.
- Dependence on each other's implementation details.
- Limited meaningful operations in isolation.

Indicators that responsibilities justify separation:

- Distinct business responsibilities and rules.
- Independent lifecycle and evolution.
- Meaningful contracts between components.
- Limited knowledge of each other's internal state.

Treat these indicators as evidence, not absolute rules. Shared transactions or frequent interaction alone do not imply that capabilities belong together.

### Complexity accounting

- Eliminated: unnecessary coordination between artificially separated responsibilities.
- Centralized: cohesive business rules and lifecycle management.
- Displaced: legitimate cross-capability interactions to explicit contracts.
- Introduced: boundary design and potential restructuring costs.

### Recursive decomposition

Apply capability-oriented decomposition recursively when a capability contains responsibilities that justify further structural separation.

Different capabilities may justify different depths of decomposition. Package size or structural symmetry alone does not justify subcapabilities.

Preserve meaningful contracts between parent capabilities and their subcapabilities.

See [Package structure](package-structure.md) for mapping capabilities to packages and the visibility consequences of subpackages.
