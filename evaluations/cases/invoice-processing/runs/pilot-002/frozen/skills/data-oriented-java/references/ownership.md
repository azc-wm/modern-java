# Ownership

## Table of contents

- [Essentials](#essentials)
  - [Problem](#problem)
  - [Guarantees](#guarantees)
  - [Decision criteria](#decision-criteria)
- [Detailed guidance](#detailed-guidance)
  - [Implicit shared ownership](#implicit-shared-ownership)
  - [Controlled ownership](#controlled-ownership)
  - [Ownership transfer](#ownership-transfer)
  - [Shared ownership](#shared-ownership)
  - [Complexity accounting](#complexity-accounting)
  - [Architectural ownership](#architectural-ownership)

## Essentials

### Problem

When multiple components can modify the same data, no component can preserve its invariants independently. Ownership assigns responsibility and authority for those modifications.

### Guarantees

- Exclusive ownership: a single owner controls mutation of a representation.
- Shared immutable data: multiple consumers can access data without compromising its established invariants through mutation.
- Controlled access: consumers interact with owned state through operations that preserve its invariants.

Java references do not encode or enforce ownership, borrowing, or ownership transfer.

### Decision criteria

- Establish an explicit owner for mutable state.
- Distinguish access to data from authority to modify it.
- Prefer sharing immutable values over sharing mutable representations.
- Prevent mutable aliases from escaping ownership boundaries.
- Copy externally supplied mutable data when independent ownership is required.
- Expose snapshots when consumers require stable observations.
- Expose controlled operations when consumers need to request changes to owned state.
- Make ownership transfer explicit when avoiding copies is justified.
- Constrain shared mutation through appropriate coordination mechanisms.
- Prefer the simplest ownership model that preserves the required guarantees.

## Detailed guidance

### Implicit shared ownership

```java
final class InvoiceDraft {
    private final List<InvoiceLine> lines;

    InvoiceDraft(List<InvoiceLine> lines) {
        this.lines = lines;
    }

    List<InvoiceLine> lines() {
        return lines;
    }
}
```

Both the constructor caller and accessor consumers retain the ability to modify the underlying collection.

The class appears to own its state but cannot independently preserve its invariants.

### Controlled ownership

```java
final class InvoiceDraft {
    private final List<InvoiceLine> lines;

    InvoiceDraft(List<InvoiceLine> lines) {
        this.lines = new ArrayList<>(List.copyOf(lines));
    }

    void addLine(InvoiceLine line) {
        lines.add(Objects.requireNonNull(line));
    }

    List<InvoiceLine> lines() {
        return List.copyOf(lines);
    }
}
```

The constructor copies the supplied collection; `addLine` is the only exposed mutation path, and the accessor returns a structural snapshot. The owner remains mutable while consumers cannot change its collection directly.

These guarantees extend to the collection elements only when those elements are immutable or independently owned.

See [Mutability](mutability.md) for snapshot depth, live views, and copying mutable components.

### Ownership transfer

Passing a mutable reference to another component does not transfer exclusive ownership in Java.

Ownership transfer requires the previous owner and any existing aliases to relinquish mutation authority.

Use explicit transfer conventions when copying is prohibitively expensive and the lifecycle of the transferred data can be controlled. Do not treat naming conventions as compiler-enforced guarantees.

### Shared ownership

Shared mutable state requires an explicit coordination model.

Thread-safe collections protect individual collection operations but do not necessarily preserve invariants spanning multiple operations or representations.

Prefer a single authority over each mutable invariant, even when multiple components participate in its management.

### Complexity accounting

- Eliminated: reasoning about uncontrolled external mutation and accidental interference.
- Centralized: mutation authority and invariant preservation.
- Displaced: change requests and coordination to ownership boundaries.
- Introduced: copying, controlled operations, and potentially synchronization.

### Architectural ownership

At component boundaries, expose change requests through operations owned by the component responsible for the affected invariants. Exposed repositories or persistence entities can bypass that authority even when individual objects validate their inputs.
