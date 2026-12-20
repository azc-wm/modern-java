---
name: java-idioms
description: >
  Apply idiomatic Java language features and standard library abstractions to express implementation intent directly and preserve semantic correctness. Use when implementing, reviewing, refactoring, or modernizing Java code involving collections, streams, generics, control flow, pattern matching, equality, functional interfaces, resource management, or standard library APIs. Select abstractions according to their contracts and operational requirements rather than syntactic novelty. Respect the project's Java version and compatibility constraints.
---

# Java Idioms

Idiomatic Java expresses implementation intent through the semantic contracts of the language and its standard library.

Select abstractions by semantics first, operational requirements second, and implementation details last.

Prefer established mechanisms over custom implementation machinery when they provide equivalent guarantees.

Use modern Java features when they improve correctness, expressiveness, or reasoning locality.

The objective is to minimize the distance between intended behavior and its implementation.

## Core principles

### 1. Select abstractions by semantics

Identify the guarantees required by the operation before selecting language constructs, library abstractions, or implementations.

Prefer abstractions whose contracts directly express the intended behavior rather than reconstructing those guarantees through additional logic.

### 2. Prefer established contracts

Use standard language constructs and library APIs when their semantics satisfy the requirements.

Introduce custom abstractions only when they provide meaningful additional guarantees, capabilities, or domain-specific clarity.

Do not recreate established mechanisms without a concrete reason.

### 3. Preserve semantic correctness

Account for the complete contracts of language features and library APIs, including equality, ordering, mutability, evaluation, failure behavior, and resource lifecycle.

Do not infer guarantees that an abstraction does not establish.

Preserve observable behavior when replacing implementation mechanisms unless a behavioral change is explicitly intended.

### 4. Express control flow directly

Choose control structures that communicate decisions, transformations, termination conditions, and side effects clearly.

Prefer functional or imperative constructs according to the behavior being expressed.

Avoid unnecessary intermediate state, hidden control flow, and excessive composition.

### 5. Minimize implementation complexity

Prefer the simplest implementation that preserves the required behavior and guarantees.

Account for complexity eliminated, introduced, centralized, or displaced by implementation decisions.

Do not equate syntactic compression, newer language features, or greater abstraction with better code.

Prefer semantic expressiveness over syntactic compression.

## Compatibility constraints

- Establish the project's configured Java version before selecting language features or library APIs.
- Respect existing runtime, build, and integration constraints.
- Do not introduce preview or incubating features without explicit justification and approval.
- Do not introduce external dependencies when established language or library mechanisms adequately satisfy the requirements.

<!-- @include policies/context-acquisition.md -->

<!-- @include policies/context-loading.md -->
