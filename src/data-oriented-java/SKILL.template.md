---
name: data-oriented-java
description: Design, implement, review or evolve Java domain values, states, transformations and business outcomes. Use when correctness depends on representation, ownership, validation, provenance or operation order.
---

# Data-Oriented Java

Model domain distinctions faithfully and minimize the knowledge a caller needs to preserve them.

## Engineering constraints

- Preserve required invariants across construction, composition, mutation and deserialization. Check contextual rules where the current facts and authority are available.
- Keep evidence of a decision distinct from a request or description. Prevent bypass through public construction, import or reuse when the operation requires trusted evidence.
- Enforce prerequisites before the first effect they govern. Preserve outcome distinctions that change recovery or retry behavior.

## Design preferences

Prefer transparent immutable values, distinct identities when substitution matters, and structural exclusions when practical. Separate independent computations from effects. Keep cohesive operations with the owner of the invariant, including mutable aggregates where appropriate.

Records, sealed alternatives and staged types are techniques. Choose the simplest contract that meets the requirements, including integration and caller costs. A runtime guard can be sufficient.

## Decision process

1. Trace one affected operation from input to observable result. Identify its valid inputs, forbidden combinations and externally visible effects.
2. Locate who establishes each guarantee, which inputs it depends on and what invalidates it. Check construction and transition paths before adding types.
3. Choose a representation and a place to enforce each rule. Compare the obligations removed with any new mapping, coordination or public construction paths.

## Verification obligations

- For imported or reused decisions, check identity, issuer, calculation basis and freshness separately. Try a fabricated result and an authentic result superseded without an entity revision change.
- For snapshots, mutate retained inputs and returned values, including mutable elements. Verify equality when value semantics matter.
- For prohibited operations, provide a working collaborator and assert zero forbidden effects as well as the intended rejection. Check the positive path too.
- After an ambiguous outcome, verify what happened before allowing repetition. Check state and external observations after failure.

<!-- @include policies/context-acquisition.md -->

<!-- @include policies/context-loading.md -->

## References

- Consult [Semantic identity](references/semantic-identity.md) when preventing accidental substitution between domain identifiers or evaluating identifier provenance and referential validity.
- Consult [Constrained values](references/constrained-values.md) when establishing construction-time invariants, composing validated values, or distinguishing intrinsic from contextual constraints.
- Consult [Optionality](references/optionality.md) when deciding whether data is required or absent and whether different reasons for absence need distinct representations.
- Consult [Algebraic data types](references/algebraic-data-types.md) when modeling products, mutually exclusive alternatives, heterogeneous outcomes, or exhaustive handling.
- Consult [State transitions](references/state-transitions.md) when expressing permitted operations on states, transition outcomes, or evidence that a transition occurred.
- Consult [Data transformations](references/data-transformations.md) when separating computations from effects, composing operations, or choosing meaningful intermediate results.
- Consult [Failure representation](references/failure-representation.md) when choosing between domain outcomes and exceptions, handling validation failures, or propagating and translating failures across boundaries.
- Consult [Mutability](references/mutability.md) when evaluating stability guarantees, live views, snapshots, or defensive copying of mutable components.
- Consult [Ownership](references/ownership.md) when assigning mutation authority, controlling mutable aliases, or transferring ownership.
