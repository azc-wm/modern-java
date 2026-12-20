# Invoice Processing

A Java 21 invoice lifecycle library with no runtime dependencies. It validates invoice input, assesses discounts and taxes, evaluates approvals, finalizes totals, and simulates payment outcomes in memory.

## Build and run

Requires a JDK 21 and Gradle 8. `gradle test` compiles the application and runs all JUnit 5 tests. There is no server or executable demo; the public entry point is the `invoice.Invoice` API, and `InMemoryPaymentProvider` provides deterministic payment simulation.

## Example

```java
Invoice invoice = new Invoice("inv-1", "customer-1", Currency.getInstance("USD"),
    List.of(new InvoiceLine("sku-1", 2, new BigDecimal("25.00"))));
invoice.assessDiscount(new BigDecimal("10"), "Contract discount");
invoice.assessTax(true, new BigDecimal("8.25"), null);
invoice.evaluateApproval(false);
FinalizedInvoice result = invoice.finalizeInvoice();
```

See [DESIGN.md](DESIGN.md) for lifecycle contracts and assumptions.
