---
name: java-idioms
description: Review or change Java collections and stream pipelines when ordering, duplicates, equality, evaluation, mutation or resource lifetime can change observable behavior.
---

# Java Idioms

## Engineering constraints

Preserve required cardinality, encounter order, key equality, null handling, mutability, termination, effects and resource lifetime. Reject invalid duplicates when required. Silent deduplication changes that contract.

## Design preferences

Prefer standard contracts and direct control flow. Use a stream for a cohesive transformation and a loop when it makes ordering, recovery or early termination clearer. Keep the existing code when a rewrite adds no useful guarantee or clarity.

## Decision process

Identify observable behavior at the call site, compare the proposed mechanism against it and check the project's Java version. Treat collectors, indexes and parallel pipelines as optional techniques with their own costs.

## Verification obligations

Compare before and after on relevant empty, repeated, unordered, null or aliased inputs. Check required effects under short-circuiting and resource cleanup on failure. Verify mutable keys and equality when changing the representation.

<!-- @include policies/context-acquisition.md -->

<!-- @include policies/context-loading.md -->

## References

- Consult [Collections](references/collections.md) for indexing, uniqueness, order, equality and live views.
- Consult [Streams](references/streams.md) for lazy evaluation, effects, reductions and resource-backed pipelines.
