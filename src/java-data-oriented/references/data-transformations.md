# Data Transformations

## Table of contents

- [Essentials](#essentials)
  - [Problem](#problem)
  - [Guarantees](#guarantees)
  - [Decision criteria](#decision-criteria)
- [Detailed guidance](#detailed-guidance)
  - [Coupled computation and execution](#coupled-computation-and-execution)
  - [Explicit data transformations](#explicit-data-transformations)
  - [Guarantee-driven composition](#guarantee-driven-composition)
    - [Sequential composition](#sequential-composition)
    - [Cumulative guarantees](#cumulative-guarantees)
    - [Independent guarantees](#independent-guarantees)
    - [Composition boundaries](#composition-boundaries)
  - [Separating decisions from effects](#separating-decisions-from-effects)
  - [Total and partial transformations](#total-and-partial-transformations)
  - [Operation placement](#operation-placement)
  - [Local mutation](#local-mutation)
  - [Complexity accounting](#complexity-accounting)

## Essentials

### Problem

When data processing combines computation, mutation, external dependencies, and side effects, consumers must reason about more than the relationship between inputs and outputs.

Implicit dependencies and intermediate mutations make operations harder to understand, compose, verify, and reuse independently.

When operation contracts do not express their prerequisites, valid execution sequences depend on conventions and knowledge external to the type system.

### Guarantees

- Pure transformations produce results determined by their inputs without observable side effects.
- Explicit inputs expose the information required to perform an operation.
- Precise output representations communicate the guarantees established by an operation.
- Composable transformations allow subsequent operations to rely on previously established guarantees.
- Type-level prerequisites restrict the ways in which operations can be composed.

Purity does not imply correctness, totality, or computational efficiency. A representation communicates only those guarantees that its construction and implementation actually establish.

### Decision criteria

- Separate data representation from the operations that interpret and transform it.
- Prefer pure transformations for computations and business decisions.
- Express operation requirements through precise input types.
- Return representations that preserve or strengthen established guarantees.
- Make contextual dependencies explicit through inputs.
- Introduce intermediate types at meaningful semantic boundaries rather than at every computational step.
- Distinguish sequential dependencies from independent and cumulative guarantees.
- Compose independent guarantees using product types rather than enumerating their combinations.
- Preserve previously established guarantees when they remain relevant and valid.
- Establish relational invariants when composing independently produced results.
- Avoid imposing execution sequences that do not reflect actual domain dependencies.
- Distinguish operations that are defined for every valid input from operations that may fail for some inputs.
- Represent meaningful alternative outcomes explicitly.
- Separate decisions about effects from their execution when this improves reasoning or verification.
- Allow local mutation when it remains an unobservable implementation detail.
- Prefer direct composition over unnecessary transformation abstractions.
- Choose operation placement according to semantic responsibility, cohesion, and dependency requirements.

## Detailed guidance

### Coupled computation and execution

```java
void applyDiscount(InvoiceId id) {
    var invoice = repository.findRequired(id);
    var discount = discountService.currentDiscount(invoice.customerId());

    invoice.setTotal(calculateDiscountedTotal(invoice, discount));

    repository.save(invoice);
    notifications.sendDiscountApplied(invoice);
}
```

Retrieval, business computation, mutation, persistence, and notification are combined in a single operation.

Evaluating the business calculation independently requires extracting it or reproducing its execution context.

### Explicit data transformations

```java
Invoice applyDiscount(Invoice invoice, Discount discount);
```

The operation receives the information required for its computation and returns a new representation.

Its result can be evaluated independently of persistence, notification, or the mechanism used to determine the applicable discount.

### Guarantee-driven composition

Compose operations through the guarantees established by their results rather than through implicit execution protocols.

#### Sequential composition

When an operation requires a guarantee established by another operation, express that dependency through its input type.

```java
DiscountedInvoice applyDiscount(Invoice invoice, Discount discount);

TaxedInvoice calculateTaxes(DiscountedInvoice invoice, TaxPolicy policy);

PayableInvoice finalizeInvoice(TaxedInvoice invoice);
```

```java
var discounted = applyDiscount(invoice, discount);
var taxed = calculateTaxes(discounted, taxPolicy);
var payable = finalizeInvoice(taxed);
```

The signatures restrict invalid operation sequences by requiring representations that communicate the necessary prerequisites.

#### Cumulative guarantees

When a transformation establishes an additional guarantee without invalidating previous guarantees, preserve the relevant information through composition.

```java
record DiscountedInvoice(
    Invoice invoice,
    DiscountAssessment discount
) {}

record TaxedInvoice(
    DiscountedInvoice discounted,
    TaxAssessment taxes
) {}
```

The resulting representation contains both assessments without requiring a separate hierarchy of combined states.

Do not preserve guarantees mechanically. A transformation that changes the underlying data may invalidate previously established assessments and require their recalculation.

#### Independent guarantees

When operations establish independent guarantees, represent their results separately.

```java
DiscountAssessment assessDiscount(Invoice invoice, DiscountPolicy policy);

TaxAssessment assessTaxes(Invoice invoice, TaxPolicy policy);
```

Compose the results using a product type that expresses the prerequisites of a subsequent operation.

```java
record AssessedInvoice(
    Invoice invoice,
    DiscountAssessment discount,
    TaxAssessment taxes
) {}
```

```java
PayableInvoice finalizeInvoice(AssessedInvoice invoice);
```

```java
var discount = assessDiscount(invoice, discountPolicy);
var taxes = assessTaxes(invoice, taxPolicy);

var assessed = new AssessedInvoice(invoice, discount, taxes);
var payable = finalizeInvoice(assessed);
```

Neither assessment consumes the other, so callers can calculate them in either order before calling `finalizeInvoice`.

Independence must reflect actual domain rules. If taxes depend on the discounted amount, require the discount assessment or discounted representation as an input to tax assessment.

#### Composition boundaries

Compose assessments calculated for the same invoice revision and context. If a transformation changes that basis, recalculate the affected assessments before finalization. See [Algebraic data types](algebraic-data-types.md#relational-invariants) for the compatibility constraints of the composite representation.

When subsequent operations require evidence that a specific computation occurred, control construction of the resulting representation accordingly.

See [State transitions](state-transitions.md#state-provenance) when construction must also prove that a lifecycle transition occurred.

### Separating decisions from effects

Represent decisions as data when their interpretation or execution benefits from independent reasoning.

```java
record DiscountDecision(
    DiscountedInvoice invoice,
    DiscountApplied notification
) {}
```

```java
DiscountDecision decideDiscount(Invoice invoice, Discount discount);
```

An effectful component can obtain the required inputs, evaluate the decision, persist its result, and arrange notification delivery.

Separating decisions from execution does not establish transactional consistency or reliable effect delivery.

### Total and partial transformations

Prefer operations defined for every valid value admitted by their input contract.

When an operation cannot produce its intended result for every valid input, either strengthen its input representation or represent the additional outcomes explicitly.

Do not conceal legitimate domain alternatives behind undocumented preconditions or incidental exceptions.

See [Failure representation](failure-representation.md#failure-propagation) for propagating unsuccessful prerequisites and accumulating independent validation failures.

### Operation placement

Keep operations close to the semantic responsibility they implement.

Use instance methods for intrinsic, cohesive operations on a value. Use static functions for independent transformations that require no managed state. Use operational components when dependencies, configuration, lifecycle, or effects require them.

Method placement alone does not determine purity or data orientation.

### Local mutation

A transformation may use mutable intermediate representations without exposing mutation to its consumers.

```java
List<InvoiceLine> taxableLines(Invoice invoice) {
    var result = new ArrayList<InvoiceLine>();

    for (var line : invoice.lines()) {
        if (isTaxable(line)) {
            result.add(line);
        }
    }

    return List.copyOf(result);
}
```

Local mutation is compatible with pure transformations when it remains confined to the computation and does not compromise the guarantees of its inputs or outputs.

### Complexity accounting

- Eliminated: hidden computational dependencies, observable intermediate mutation, implicit execution protocols, and unnecessary execution context.
- Centralized: business computations, decisions, and composition invariants.
- Displaced: external data acquisition, effect execution, and coordination to appropriate boundaries.
- Introduced: explicit inputs, intermediate representations, compatibility validation, and composition requirements.

Make computations independently understandable without fragmenting cohesive operations unnecessarily.

Compose operations through guarantees, not assumptions.
