---
name: data-oriented-java
description: >
  Apply data-oriented programming principles to Java
  software design, implementation, review and refactoring.
  Reduce accidental complexity through precise data
  representations, explicit invariants, immutable data,
  algebraic data types, and the separation of data
  from operations.

  Use when modeling domain concepts, representing
  identities and states, designing data transformations,
  implementing business logic, or evaluating complexity
  caused by existing data representations.

  Evaluate guarantees, trade-offs and integration costs
  rather than applying patterns mechanically.
---
# Data-Oriented Java

Data-oriented programming is an approach to software design that organizes programs around the data they manage, rather than the behavior that manipulates it.

Treat data as meaningful values, independent of the operations performed on them.

Model the domain through precise, transparent and immutable representations. Let the meaning and structure of data guide the design of the program.

Use the type system to express semantics, preserve invariants and make illegal states unrepresentable.

Separate data from operations while using object orientation where encapsulation, identity, state management or side effects require it.

The objective is to reduce accidental complexity and improve correctness, readability and maintainability through better data modeling.

Prefer transparent representations whose relevant structure and contents are explicit and inspectable. Avoid hiding data behind behavioral abstractions without a concrete need for encapsulation.

## Core principles

### 1. Model data faithfully

Represent the meaning and structure of the domain. Preserve relevant distinctions between concepts, even when they share the same underlying representation.

### 2. Make data immutable and transparent

Prefer immutable representations for data that describes values, facts, intentions, or snapshots.

Represent changes to values as new values rather than modifications to existing ones.

Distinguish data from stateful components that manage identity, lifecycle, resources, or evolving state.

Allow mutation when it serves a legitimate purpose, but constrain it through explicit ownership, encapsulation, and well-defined state transitions.

Prevent mutable implementation details from compromising the guarantees of exposed data.

### 3. Make illegal states unrepresentable

Encode domain invariants in the type system whenever practical. Validate external data at system boundaries and preserve established guarantees internally.

### 4. Separate data from operations

Keep data independent of the operations that consume, transform, and interpret it.

Prefer pure transformations where practical and make side effects explicit.

### 5. Minimize total complexity

Prefer the simplest representation that provides the guarantees required by the domain.

Account for complexity eliminated, introduced, centralized, or displaced by each design decision.

Evaluate additional types by the domain distinctions they make explicit and the invalid possibilities they eliminate. Type count alone does not measure complexity.

Compose independent dimensions rather than enumerating their combinations unnecessarily.

## Progressive disclosure

Load knowledge proportionally to the scope and complexity of the current task.

- Consult only references relevant to the problem being addressed.
- Read the `Essentials` section of each selected reference first, using partial file reads when available.
- Expand into `Detailed guidance` only when additional examples, reasoning, guarantees, or trade-off analysis are required.
- Use the table of contents to identify relevant detailed sections without loading unrelated content.
- If partial file reads are unavailable, read the complete relevant reference.
- Do not omit necessary information solely to reduce context consumption.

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
