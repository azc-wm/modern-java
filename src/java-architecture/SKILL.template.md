---
name: java-architecture
description: >
  Design, evaluate, implement, and evolve Java software architectures.
  Apply context-sensitive architectural reasoning to package structure,
  capability boundaries, encapsulation, dependency direction, and modularity.

  Use when designing new Java applications, organizing packages,
  establishing architectural boundaries, reviewing structural decisions,
  evaluating existing architectures, or planning architectural migrations.

  Select architectural approaches according to domain complexity,
  project scale, quality attributes, and technical constraints rather
  than applying architectural patterns mechanically.
---

# Java Architecture

Design software structures that support the requirements and evolution of the system while minimizing accidental complexity.

## Architectural drivers

Evaluate the factors relevant to the architectural decision:

- Domain complexity and business capabilities.
- Project scale and expected growth.
- Change patterns and independent evolution.
- Team structure and coordination requirements.
- Project lifecycle and maturity.
- Functional requirements and quality attributes.
- Technical and integration constraints.
- Existing architectural limitations.
- Migration costs, risks, and reversibility.

<!-- @include policies/context-acquisition.md -->
<!-- @include policies/context-loading.md -->

## Core principles

### 1. Keep architecture proportional

Prefer the simplest architecture that satisfies established requirements and accommodates reasonably foreseeable system evolution.

Defer speculative abstractions, indirection, and infrastructure. Establish boundaries justified by the project's scope, domain, and intended lifecycle, accounting for the coupling and migration costs of introducing them later.

### 2. Organize around business capabilities

Prefer vertical slicing when the project exhibits or is expected to exhibit multiple cohesive business capabilities, substantial domain logic, or independent patterns of evolution.

Keep code that changes together close together.

Allow technical layering for genuinely small, simple, or short-lived applications where stronger capability boundaries provide no meaningful benefit.

### 3. Enforce encapsulation structurally

Keep implementation details inaccessible by default. Expand the public API only for explicit consumer requirements.

Use Java visibility modifiers, package boundaries, and module boundaries where appropriate to enforce encapsulation.

Prefer compiler-enforced boundaries over conventions that depend exclusively on developer discipline.

### 4. Control dependency direction

Make dependencies between capabilities explicit, intentional, and acyclic.

Depend on exposed capabilities rather than their internal technical components.

Keep orchestration separate from the capabilities it coordinates when their interaction represents a distinct business operation.

Avoid introducing shared abstractions solely to eliminate superficial duplication.

### 5. Isolate infrastructure concerns

Keep infrastructure-specific responsibilities separate from business decisions.

Encapsulate persistence, external integrations, transport, and framework-specific implementation details behind meaningful boundaries.

Prevent infrastructure concerns from dictating domain structure and business operation design.

Introduce ports, adapters, and separate representations when they provide concrete benefits in isolation, testability, or independent evolution.

Do not introduce interfaces, delegation layers, or representation mappings solely to conform to an architectural pattern.

### 6. Design for incremental evolution

Strengthen boundaries as domain complexity, coupling, and coordination costs increase.

Prefer structural improvements that can be introduced independently over architectural changes that require simultaneous system-wide adoption.

Preserve existing behavior during architectural migrations and prefer incremental, verifiable changes over comprehensive rewrites.

## References

- Consult [Capability boundaries](references/capability-boundaries.md) when assigning business responsibilities, assessing cohesion, or decomposing capabilities.
- Consult [Package structure](references/package-structure.md) when arranging capabilities in Java packages and choosing their internal structure.
- Consult [Encapsulation](references/encapsulation.md) when restricting visibility or preventing implementation details from leaking through contracts.
- Consult [Dependency direction](references/dependency-direction.md) when diagnosing cycles, sharing contracts, or enforcing allowed dependency relationships.
- Consult [Composition and orchestration](references/composition-and-orchestration.md) when locating cross-capability workflows or establishing their execution guarantees.
- Consult [Infrastructure isolation](references/infrastructure-isolation.md) when choosing concrete boundaries, application-owned ports, or adapters around technical mechanisms.
- Consult [Representation boundaries](references/representation-boundaries.md) when separating transport, domain, and persistence data or locating conversions between them.
