# Package Structure

## Table of contents

- [Essentials](#essentials)
  - [Problem](#problem)
  - [Guarantees](#guarantees)
  - [Decision criteria](#decision-criteria)
- [Detailed guidance](#detailed-guidance)
  - [Package layouts](#package-layouts)
  - [Complexity accounting](#complexity-accounting)
  - [Sources](#sources)

## Essentials

### Problem

Organizing code exclusively by technical responsibility disperses changes within a business capability across packages and may require exposing implementation details for cross-package access.

The cost of restructuring increases when unrestricted dependencies become established. A project does not need to be large before capability-oriented organization becomes justified.

### Guarantees

Distinguish between:

- Organizational cohesion: related code is grouped according to business meaning or change patterns.
- Access boundaries: visibility determines which package contents consumers can access.
- Dependency boundaries: additional architectural constraints restrict relationships between capabilities.

Package organization alone does not establish access or dependency boundaries.

Java packages provide package-level visibility. Subpackages are independent packages and do not inherit access privileges from their parent package.

### Decision criteria

- Evaluate intended project scope, domain complexity, lifecycle, and foreseeable growth rather than current codebase size alone.
- Allow flat or technically layered structures for genuinely small, simple, or short-lived applications.
- Prefer capability-oriented packages when multiple business capabilities or substantial domain logic are established or reasonably foreseeable.
- Keep code that changes together close together.
- Prefer encapsulated capability packages over unrestricted public implementation types.
- Avoid introducing technical subpackages unless they provide meaningful organizational benefits.
- Do not introduce additional layers, interfaces, or mappings merely to adopt vertical slicing.
- Strengthen structural boundaries when existing package-level guarantees become insufficient.

## Detailed guidance

### Package layouts

These structures illustrate different organizational and encapsulation properties, not mandatory stages of architectural maturity.

#### Flat structure

```text
application/
├── Application.java
├── Invoice.java
├── InvoiceService.java
└── InvoiceRepository.java
```

Suitable for small applications with limited responsibilities. Additional package boundaries may provide little value.

As responsibilities grow, the package becomes less effective as a meaningful unit of cohesion and encapsulation.

#### Technical layering

```text
application/
├── controller/
│   ├── InvoiceController.java
│   └── CustomerController.java
├── service/
│   ├── InvoiceService.java
│   └── CustomerService.java
├── repository/
│   ├── InvoiceRepository.java
│   └── CustomerRepository.java
└── model/
    ├── Invoice.java
    └── Customer.java
```

Groups code by technical responsibility and makes technical roles discoverable.

Business capabilities are distributed across packages. Cross-package access commonly requires exposing implementation types, making unintended dependencies easier to introduce.

Suitable when technical responsibilities provide more useful organization than business capabilities.

Avoid this structure when established requirements already justify capability boundaries.

#### Capability-oriented structure

```text
application/
├── invoice/
│   ├── InvoiceController.java
│   ├── InvoiceService.java
│   ├── InvoiceRepository.java
│   └── Invoice.java
└── customer/
    ├── CustomerController.java
    ├── CustomerService.java
    ├── CustomerRepository.java
    └── Customer.java
```

Groups technical responsibilities within their respective business capabilities.

Improves locality of change and discoverability without necessarily introducing additional classes, interfaces, or abstractions.

Does not automatically prevent dependencies on another capability's implementation details.

#### Encapsulated capabilities

```text
application/
├── invoice/
│   ├── Invoices.java              [public]
│   ├── Invoice.java               [public if required]
│   ├── InvoiceController.java     [package-private]
│   ├── InvoiceService.java        [package-private]
│   └── InvoiceRepository.java     [package-private]
└── customer/
    ├── Customers.java             [public]
    ├── Customer.java              [public if required]
    ├── CustomerController.java    [package-private]
    ├── CustomerService.java       [package-private]
    └── CustomerRepository.java    [package-private]
```

The public `Invoices` and `Customers` entrypoints share a package with their hidden collaborators; cross-capability calls go through those entrypoints.

Use package-level visibility where supported by integration and framework requirements. Public entrypoints may be existing components; dedicated facade classes are not mandatory.

#### Structured capabilities

```text
application/
├── invoice/
│   ├── Invoices.java
│   ├── Invoice.java
│   ├── internal/
│   │   ├── InvoiceService.java
│   │   └── InvoiceCalculator.java
│   └── infrastructure/
│       ├── InvoiceRepository.java
│       └── InvoicePersistence.java
└── customer/
    └── ...
```

Introduce internal package structure when a capability's complexity justifies further organization.

Subpackages do not share package-level visibility. Types exposed for internal cross-package collaboration may also become accessible to external capabilities.

Use architecture verification or module boundaries when stronger enforcement is required.

See [Encapsulation](encapsulation.md) for visibility and contract leakage, and [Dependency direction](dependency-direction.md) for enforcement of allowed relationships. Use [Capability boundaries](capability-boundaries.md) when deciding which responsibilities belong in a capability.

### Complexity accounting

- Eliminated: some navigation overhead, change dispersion, and unintended access to encapsulated implementation details.
- Centralized: capability-specific behavior, technical components, and exposed contracts.
- Displaced: cross-capability coordination and explicit integration responsibilities.
- Introduced: potential API design, boundary enforcement, and migration costs.

### Sources

- Java Language Specification, Sections 6.6 and 7: https://docs.oracle.com/javase/specs/jls/se24/html/jls-7.html
- Spring Modulith Fundamentals: https://docs.spring.io/spring-modulith/reference/fundamentals.html
