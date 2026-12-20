# Mutability

## Table of contents

- [Essentials](#essentials)
  - [Problem](#problem)
  - [Guarantees](#guarantees)
  - [Decision criteria](#decision-criteria)
  - [Verification](#verification)
- [Detailed guidance](#detailed-guidance)
  - [Stability guarantees](#stability-guarantees)
  - [Mutable record components](#mutable-record-components)
  - [Consumer impact](#consumer-impact)


## Essentials

### Problem

Mutability requires consumers to account for changes between observations, including changes through aliases outside their scope. Defensive copying, revalidation, or coordination may be needed when stability is required.

Distinguish the evolution of a domain concept from the mutability of its representation. A concept that changes over time does not necessarily require a mutable data structure.

### Guarantees

| Representation | Guarantee |
|---|---|
| Mutable data | No inherent stability guarantees. |
| Final reference | The reference cannot be reassigned. |
| Unmodifiable view | Structural mutation through the view is restricted. |
| Immutable collection snapshot | Collection structure remains stable independently of subsequent source modifications. |
| Transitively immutable data | The complete represented value remains stable. |

Records provide final component references but do not automatically establish transitive immutability.

Immutability preserves established invariants over time. It does not establish domain validity, freshness, atomicity, or correct concurrent coordination by itself.

### Decision criteria

- Identify whether the representation describes a value, a live observation, temporary computational data, or evolving state.
- Prefer immutable representations for values, facts, intentions, and snapshots.
- Represent changes to immutable values through the construction of new values.
- Examine mutation paths throughout the observable object graph, including nested elements, arrays, and collection views.
- Establish transitive immutability when complete value stability is required.
- Centralize defensive copying and conversion at representation boundaries.
- Allow local mutation when it simplifies computation without compromising exposed guarantees.
- Allow controlled mutation in stateful components, intentional live views, and justified performance or integration scenarios.
- Make the distinction between live views and snapshots explicit.
- Prefer the simplest representation that provides the required guarantees without introducing unnecessary copying, abstractions, or mapping layers.
- Use withers for meaningful value replacement when reconstruction would introduce unnecessary repetition.
- Prefer domain-specific operations when a change represents a business decision or constrained state transition.

### Verification

Mutate the supplied object, its elements and the returned value independently. Check equality and hash stability across reconstruction when the representation is a value.

## Detailed guidance

### Stability guarantees

These representations illustrate increasing stability guarantees, not a universal ranking of design quality.

#### Unrestricted mutability

```java
class Invoice {
    public List<InvoiceLine> lines = new ArrayList<>();
}
```

Consumers can replace or modify the collection directly. The representation provides no stability guarantees and cannot reliably preserve collection-level invariants.

#### Encapsulated reference

```java
class Invoice {
    private final List<InvoiceLine> lines;

    Invoice(List<InvoiceLine> lines) {
        this.lines = lines;
    }

    List<InvoiceLine> lines() {
        return lines;
    }
}
```

The `final` field is encapsulated, but both the constructor argument and accessor expose aliases to the same mutable collection.

See [Ownership](ownership.md) for retaining mutable state while restricting who may change it.

#### Unmodifiable view

```java
class Invoice {
    private final List<InvoiceLine> lines;

    Invoice(List<InvoiceLine> lines) {
        this.lines = Collections.unmodifiableList(lines);
    }

    List<InvoiceLine> lines() {
        return lines;
    }
}
```

Restricts structural mutation through the exposed view. Changes through other aliases and mutations of individual elements remain observable.

Use this representation when observing subsequent changes is intentional. An unmodifiable view is not an immutable snapshot.

#### Immutable collection snapshot

```java
record Invoice(List<InvoiceLine> lines) {
    Invoice {
        lines = List.copyOf(lines);
    }
}
```

Establishes structural stability at construction. Subsequent structural modifications to the source collection do not affect the invoice.

The snapshot is shallow: mutable elements remain mutable. `List.copyOf` rejects null collections and null elements.

Snapshot creation may require coordination when the source is concurrently modified and may introduce allocation and copying costs.

#### Transitively immutable representation

```java
record InvoiceLine(String description, BigDecimal amount) {}

record Invoice(List<InvoiceLine> lines) {
    Invoice {
        lines = List.copyOf(lines);
    }
}
```

`InvoiceLine` contains immutable `String` and `BigDecimal` values, so the snapshot and its elements form a transitively immutable value. This example does not validate domain constraints such as permitted amounts.

### Mutable record components

```java
record Document(byte[] content) {}
```

The generated constructor and accessor both expose aliases to the `content` array. Protect both boundaries when stable value semantics are required.

```java
record Document(byte[] content) {
    Document {
        content = content.clone();
    }

    @Override
    public byte[] content() {
        return content.clone();
    }

    @Override
    public boolean equals(Object other) {
        return other instanceof Document d
            && java.util.Arrays.equals(content, d.content);
    }

    @Override
    public int hashCode() {
        return java.util.Arrays.hashCode(content);
    }
}
```

Copying protects the bytes but allocates on construction and access. With generated array equality, reconstructing a document from its accessor would compare two different array identities. Verify the [record copy contract](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Record.html) with `d.equals(new Document(d.content()))` and matching hash codes.

### Consumer impact

With mutable representations, retaining a reference does not necessarily preserve a previous value.

```java
var previous = invoice;
invoice.lines().add(newLine);
```

Both references may observe the modified invoice.

With immutable representations, transformations produce new values.

```java
static Invoice addLine(Invoice invoice, InvoiceLine line) {
    var lines = new ArrayList<>(invoice.lines());
    lines.add(line);
    return new Invoice(lines);
}
```

```java
var previous = invoice;
var updated = addLine(invoice, newLine);
```

With the transitively immutable representation, `List.copyOf` in the constructor isolates the result from the local accumulator. The previous and updated invoices remain independently observable.

Immutability simplifies comparison, testing, and reasoning about previous values, but does not automatically retain or persist history.

Account only for complexity that the established guarantees actually eliminate. Structural immutability does not eliminate reasoning about mutable elements.

Measure allocation and copying costs when they materially affect the decision.
