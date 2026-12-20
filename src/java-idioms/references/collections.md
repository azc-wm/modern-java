# Collections

Choose collections by semantics first, access patterns second, and implementation details last.

## Decision criteria

- Select collection contracts that directly express required uniqueness, ordering, association, and retrieval semantics.
- Prefer structural guarantees over repeatedly establishing equivalent guarantees through consumer logic.
- Expose the least restrictive abstraction that preserves the guarantees required by consumers.
- Distinguish validation from normalization: removing duplicates is not equivalent to rejecting them.
- Distinguish mutable collections, unmodifiable views, and independent snapshots.
- Select implementations according to dominant access patterns rather than isolated operation costs.
- Introduce additional indexes only when their benefits justify the resulting consistency obligations.

## Failure modes

- Using lists by default when uniqueness or key-based association better expresses the required semantics.
- Repeatedly searching sequences to establish associations or membership.
- Depending on unspecified encounter order.
- Exposing backing collection views as independent values.
- Silently discarding duplicates or resolving conflicting keys.
- Mutating elements in ways that invalidate hashing or comparison assumptions.
- Replacing collection implementations without preserving observable behavior.
- Assuming compound collection operations provide atomicity.
- Introducing custom collection abstractions without additional semantic guarantees or capabilities.

## Verification obligations

When introducing, exposing, or replacing a collection, verify:

- Cardinality and duplicate handling.
- Encounter order and comparison semantics.
- Equality and hashing consistency.
- Null acceptance.
- Structural mutability and element mutability.
- Backing collection relationships and aliasing.
- Key-to-value semantic consistency.
- Operation complexity under expected access patterns.
- Atomicity and thread safety when shared access is required.

Do not replace a collection solely because another implementation offers better theoretical performance or newer APIs.

Prefer collections that establish required guarantees over collections that require consumers to reconstruct them.
