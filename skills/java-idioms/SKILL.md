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

## Project constraints

Inspect the affected callers, tests and build configuration first. Respect the configured Java release, framework contracts and dependency policy. Obtain approval before introducing preview or incubating features. Preserve observable behavior outside the requested change.

Distinguish requirements from assumptions. Ask a focused question only when missing evidence would materially change the solution. Document consequential assumptions. Keep investigation and verification proportional to risk.

## Using references

Apply the checks relevant to the change. Follow the links below when a trigger applies, starting with Essentials where present. Read detailed examples only to resolve a decision or uncertainty. Short references can be read in full.

In reviews, distinguish contract violations from design preferences. Give a concrete trigger, observable consequence and location for each defect. In implementation, test the affected behavior and report any unverified guarantees. Avoid unrelated rewrites.

## Review evidence

Before reporting a defect, give a counterexample reachable through the supported API under the declared types and project constraints. Label unresolved risks separately. Check guarantees already supplied by Java, the library and the implementation before adding validation or copies. Keep a sufficient solution intact. A review can legitimately have no findings.

## References

- Consult [Collections](references/collections.md) for indexing, uniqueness, order, equality and live views.
- Consult [Streams](references/streams.md) for lazy evaluation, effects, reductions and resource-backed pipelines.
