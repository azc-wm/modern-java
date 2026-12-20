# Algebraic Data Types

## Table of contents

- [Essentials](#essentials)
  - [Problem](#problem)
  - [Guarantees](#guarantees)
  - [Decision criteria](#decision-criteria)
- [Detailed guidance](#detailed-guidance)
  - [Product types](#product-types)
  - [Sum types](#sum-types)
  - [Composing domain dimensions](#composing-domain-dimensions)
    - [Combinatorial enumeration](#combinatorial-enumeration)
    - [Compositional representation](#compositional-representation)
    - [Relational invariants](#relational-invariants)
  - [Heterogeneous operation outcomes](#heterogeneous-operation-outcomes)
  - [Consuming alternatives](#consuming-alternatives)
  - [Complexity accounting](#complexity-accounting)

## Essentials

### Problem

Representations that combine unrelated alternatives into a single structure admit combinations of data that have no valid domain meaning.

Consumers must interpret discriminators, nullable fields, collection cardinalities, or combinations of flags to determine what the data represents and which guarantees apply.

Conversely, representing every combination of domain properties as a distinct alternative introduces unnecessary combinatorial complexity.

### Guarantees

- Product types represent the composition of values that belong together.
- Sum types represent a set of distinct, mutually exclusive alternatives.
- Variant-specific representations establish which data and invariants belong to each alternative.
- Composed algebraic types represent multiple domain dimensions without requiring a distinct type for every combination.
- Exhaustive pattern matching provides compile-time coverage of alternatives in a closed hierarchy.

Java records and sealed hierarchies support these representations but do not automatically establish intrinsic validity, relational validity, deep immutability, or non-null guarantees.

### Decision criteria

- Use product types when multiple values jointly represent a domain concept.
- Use sum types when a concept admits distinct, mutually exclusive alternatives.
- Distinguish mutually exclusive alternatives from properties that can coexist.
- Compose independent domain dimensions rather than enumerating their combinations unnecessarily.
- Use sum types within product types to represent alternatives belonging to individual dimensions.
- Give each alternative only the data that belongs to it.
- Establish intrinsic and variant-specific invariants during construction.
- Establish relational invariants when composing independently valid components.
- Prefer sealed hierarchies when the set of alternatives is intentionally closed.
- Represent meaningful operation outcomes explicitly rather than requiring consumers to infer them from raw data.
- Preserve a common execution contract while allowing heterogeneous result structures.
- Allow subsequent operations to require specific variants or compositions when their guarantees are necessary.
- Prefer exhaustive pattern matching without catch-all branches when handling closed domain alternatives.
- Avoid abstractions that conceal control flow without reducing reasoning complexity.

## Detailed guidance

### Product types

```java
record InvoiceLine(
    ProductId productId,
    Quantity quantity,
    Money unitPrice
) {}
```

Each component contributes to the represented concept. The enclosing type establishes any invariants involving their relationship.

Product types can compose complete domain concepts, not merely primitive values or individual fields.

### Sum types

#### Discriminator-based representation

```java
record InvoiceDecision(
    Status status,
    InvoiceId invoiceId,
    RejectionReason rejectionReason,
    ReviewReason reviewReason,
    List<Evidence> evidence
) {}
```

An accepted decision can still carry rejection or review fields, leaving consumers to determine which data applies.

#### Variant-specific representation

```java
sealed interface InvoiceDecision {
    record Accepted(
        InvoiceId invoiceId
    ) implements InvoiceDecision {}

    record Rejected(
        RejectionReason reason
    ) implements InvoiceDecision {}

    record RequiresReview(
        ReviewReason reason,
        List<Evidence> evidence
    ) implements InvoiceDecision {}
}
```

`Accepted` has no rejection fields, and `RequiresReview` carries its applicable evidence. These records still require validation and protection of mutable components where their contracts demand it.

### Composing domain dimensions

#### Combinatorial enumeration

Consider an invoice that can receive a discount and can be subject to taxation.

Representing every combination as a distinct alternative may produce types such as:

- DiscountedAndTaxable
- DiscountedAndTaxExempt
- NonDiscountedAndTaxable
- NonDiscountedAndTaxExempt

Each additional alternative in either dimension potentially requires additional combined representations.

This approach confuses properties that coexist with alternatives that are mutually exclusive.

#### Compositional representation

Represent each meaningful dimension independently.

```java
sealed interface DiscountAssessment {
    record Applied(
        Money amount
    ) implements DiscountAssessment {}

    record NotApplicable()
        implements DiscountAssessment {}
}

sealed interface TaxAssessment {
    record Taxable(
        TaxBreakdown taxes
    ) implements TaxAssessment {}

    record Exempt(
        ExemptionReason reason
    ) implements TaxAssessment {}
}
```

Compose the dimensions using a product type.

```java
record AssessedInvoice(
    Invoice invoice,
    DiscountAssessment discount,
    TaxAssessment taxes
) {}
```

The representation supports all four structural combinations without introducing four distinct combined variants.

Adding an alternative to one dimension does not require enumerating its combinations with every other dimension.

Properties can coexist in a product type even when calculating one requires another first. See [Data transformations](data-transformations.md#guarantee-driven-composition) for expressing those execution dependencies and preserving guarantees across calculations.

#### Relational invariants

Independently valid components do not necessarily form a valid composite representation.

An invoice and its assessments may each be valid while referring to different invoices, revisions, currencies, or calculation contexts.

Include sufficient information to establish compatibility and validate relational invariants at the composition boundary.

When some combinations are intrinsically invalid, constrain the product representation or introduce distinct variants if they express the permitted combinations more faithfully.

Prefer compositional exhaustiveness over combinatorial enumeration.

### Heterogeneous operation outcomes

A common execution contract does not require a homogeneous result structure.

Consider an invoice lookup:

```java
List<Invoice> findInvoice(InvoiceQuery query);
```

When collection cardinality determines a business outcome, consumers must independently interpret whether the operation found no matches, exactly one match, or multiple matches.

Represent those outcomes directly:

```java
sealed interface InvoiceMatchResult {
    record Found(Invoice invoice) implements InvoiceMatchResult {
        public Found {
            Objects.requireNonNull(invoice);
        }
    }

    record NotFound() implements InvoiceMatchResult {}

    record MultipleMatches(
        List<Invoice> candidates
    ) implements InvoiceMatchResult {
        public MultipleMatches {
            candidates = List.copyOf(candidates);

            if (candidates.size() < 2) {
                throw new IllegalArgumentException(
                    "At least two candidates required"
                );
            }
        }
    }
}
```

```java
InvoiceMatchResult findInvoice(InvoiceQuery query);
```

The execution contract remains unified while each outcome carries its own data and guarantees.

See [Failure representation](failure-representation.md) when deciding which alternatives are legitimate domain outcomes and which failures should propagate as exceptions.

### Consuming alternatives

Use exhaustive pattern matching to handle outcomes explicitly.

```java
return switch (result) {
    case Found(var invoice) -> process(invoice);
    case NotFound() -> handleNotFound();
    case MultipleMatches matches -> resolveAmbiguity(matches);
};
```

Operations can require specific variants:

```java
Resolution resolveAmbiguity(MultipleMatches matches);
```

The operation receives a representation that already guarantees the required candidate cardinality.

Java overload resolution uses static types. Overloading handlers does not remove the need to narrow the result to its concrete alternative.

Distinguish eliminating semantic interpretation from eliminating control flow. Keep branching visible when it improves reasoning locality.

### Complexity accounting

- Eliminated: invalid field combinations, repeated semantic interpretation, redundant variant-specific validation, and unnecessary combinatorial type enumeration.
- Centralized: outcome classification, variant-specific invariants, and relational invariants.
- Displaced: representation conversion and explicit alternative handling to appropriate boundaries.
- Introduced: additional types, composition requirements, exhaustive handling requirements, and potential integration costs.

Prefer representations that make domain distinctions explicit while preserving their natural compositional structure.
