# Composition and Orchestration

## Essentials

### Problem

Embedding cross-capability workflows inside individual capabilities can couple otherwise independent business responsibilities and distribute orchestration across multiple components.

Consumers must understand implicit interactions, side effects, and execution order when coordination is not localized.

### Decision criteria

- Compose capabilities through their exposed contracts.
- Keep capability-specific business rules within the responsible capability.
- Assign orchestration to the component responsible for the overall business operation.
- Extract cross-capability orchestration when no individual capability naturally owns the operation.
- Prefer direct composition over unnecessary intermediary services.
- Make execution order, conditional steps, failure handling, and consistency requirements explicit.
- Establish transaction boundaries according to the guarantees required by the complete operation.
- Avoid introducing events, asynchronous messaging, or workflow engines solely to eliminate direct dependencies.
- Introduce orchestration abstractions only when coordination complexity justifies them.

### Verification

Fail each external step in turn. Verify which writes and calls already occurred, what is safe to repeat and who owns recovery.

## Detailed guidance

### Structural alternatives

#### Implicit orchestration

```java
final class InvoiceService {
    Invoice createFromPurchaseOrder(PurchaseOrderId id) {
        var order = purchaseOrderService.find(id);
        var invoice = create(order);
        purchaseOrderService.markAsInvoiced(id);
        return invoice;
    }
}
```

The invoicing capability assumes responsibility for a workflow involving purchasing. This is appropriate only when the complete operation genuinely belongs to invoicing.

As cross-capability workflows accumulate, individual services can become implicit orchestration hubs.

#### Explicit orchestration

```java
final class CreateInvoiceFromPurchaseOrder {
    Invoice execute(PurchaseOrderId id) {
        var order = purchaseOrders.getInvoiceableOrder(id);
        var invoice = invoices.create(order.toInvoiceCommand());
        purchaseOrders.markAsInvoiced(id);
        return invoice;
    }
}
```

`CreateInvoiceFromPurchaseOrder` owns the sequence of lookup, invoice creation, and purchase-order update. Each capability validates its own operation through its exposed contract.

#### Orchestration locality

Place orchestration within the narrowest architectural scope that owns the complete business operation.

- Keep internal coordination within the responsible capability.
- Coordinate subcapabilities within their common parent when the operation belongs to that parent.
- Represent cross-capability operations without a natural owner as independent business-oriented slices.
- Organize orchestration by business responsibility rather than by its technical role.
- Allow composition-only slices without introducing unnecessary domain models, repositories, or infrastructure.

Avoid global orchestration packages that recreate horizontal technical layering.

### Execution guarantees

Composition does not automatically provide atomicity, isolation, or reliable execution.

When operations span multiple state changes, establish the required transaction, concurrency, retry, and failure semantics explicitly.

Use synchronous composition when sufficient. Introduce asynchronous coordination or compensation only when required by the execution model.


A workflow that calls `PurchaseOrders.findById` and reconstructs eligibility from persistence flags still owns purchasing knowledge. If purchasing owns that policy, ask it for the decision and the facts the workflow needs. Test a policy change without changing the caller.
