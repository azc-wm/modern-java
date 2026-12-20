# Dependency Direction

## Table of contents

- [Essentials](#essentials)
  - [Problem](#problem)
  - [Guarantees](#guarantees)
  - [Decision criteria](#decision-criteria)
- [Detailed guidance](#detailed-guidance)
  - [Resolving circular dependencies](#resolving-circular-dependencies)
  - [Shared dependencies](#shared-dependencies)
  - [Structural enforcement](#structural-enforcement)
  - [Complexity accounting](#complexity-accounting)

## Essentials

### Problem

Dependencies constrain how independently components can evolve. Uncontrolled dependencies propagate changes, distribute implementation knowledge, and create architectural cycles.

Structural separation alone does not establish meaningful independence.

### Guarantees

- Acyclic dependencies allow components to be ordered without circular structural dependencies.
- Explicit contracts limit the implementation knowledge required by consumers.
- Enforced dependency rules prevent prohibited relationships from being introduced unnoticed.

These guarantees do not eliminate runtime, semantic, or operational coupling.

### Decision criteria

- Establish dependency direction according to business responsibilities and architectural boundaries.
- Depend on exposed contracts rather than implementation details.
- Keep public contracts independent of their implementations and minimize dependencies between contracts belonging to different capabilities.
- Allow internal implementations to consume other capabilities through their exposed contracts.
- Keep dependencies between independent capabilities acyclic.
- Prefer direct dependencies when their direction and coupling are justified.
- Resolve cycles by refining encapsulation, extracting coordination, inverting dependencies, or reconsidering capability boundaries according to the origin of the cycle.
- Avoid introducing interfaces or asynchronous communication merely to conceal dependency cycles.
- Extract shared abstractions only when consumers genuinely share semantics and reasons to change.
- Evaluate indirect dependencies as well as direct dependencies.
- Enforce architectural dependency rules when language-level restrictions are insufficient.

## Detailed guidance

### Resolving circular dependencies

Determine the origin and nature of a dependency cycle before selecting a solution.

#### Refine encapsulation

When cycles originate from dependencies between exposed implementation components, separate public contracts from internal implementations.

This can eliminate circular type dependencies without introducing additional orchestration or changing business responsibilities.

Verify whether capability-level and runtime cycles remain.

See [Encapsulation](encapsulation.md) for visibility and contract leakage.

#### Extract coordination

When cycles originate from a shared business workflow involving independent capabilities:

```text
invoicing --> purchasing
purchasing --> invoicing
```

Assign coordination to the component responsible for the complete operation:

```text
orderbilling --> invoicing
orderbilling --> purchasing
```

See [Composition and orchestration](composition-and-orchestration.md) for choosing the coordinator's location and execution guarantees.

#### Invert dependencies

When cycles originate from inappropriate dependency direction, consider introducing a consumer-owned contract that provides meaningful independence.

See [Infrastructure isolation](infrastructure-isolation.md) for application-owned ports around technical implementations.

#### Reconsider boundaries

When cycles reflect inseparable business responsibilities, reconsider whether the capability boundary is justified.

See [Capability boundaries](capability-boundaries.md) for evidence that responsibilities belong together.

Prefer the least invasive solution that resolves the underlying coupling rather than merely removing the visible cycle.

### Shared dependencies

For example, a monetary value representation may be shared across capabilities when its semantics are consistent.

Identical implementations do not necessarily represent shared responsibilities. Prefer limited duplication over coupling independently evolving concepts through premature abstractions.

Keep shared components cohesive. Avoid generic common, shared, or utils packages becoming unrestricted dependency targets.

### Structural enforcement

Java package visibility restricts accessibility but does not enforce dependency direction between accessible types.

Use architecture tests, build-module dependencies, or Java module boundaries when architectural constraints require stronger enforcement.

Introduce enforcement mechanisms proportionally to the consequences and likelihood of boundary violations.

### Complexity accounting

- Eliminated: prohibited dependencies and unnecessary circular reasoning.
- Centralized: responsibility for shared contracts and dependency decisions.
- Displaced: coordination or implementation dependencies to appropriate architectural boundaries.
- Introduced: potential abstractions, dependency configuration, and architectural verification.
