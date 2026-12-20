---
name: java-architecture
description: Design, review or incrementally change Java capability boundaries, package visibility, infrastructure dependencies and cross-capability workflows. Use for structural decisions, migrations and coupling problems.
---

# Java Architecture

Keep business responsibility, change ownership and dependency direction understandable to consumers.

## Engineering constraints

- Preserve business invariants and required compatibility throughout a migration. Keep prohibited dependencies and mutation paths inaccessible under the project's boundary rules.
- Keep execution order, failure handling and consistency obligations with an identifiable owner. Prevent callers from bypassing required decisions through exposed implementation details.

## Design preferences

Prefer capability-oriented packages for independently evolving responsibilities, narrow visibility, acyclic dependencies between capabilities and application-owned contracts where direction matters. Flat structures and concrete components can be sufficient.

Vertical slices, ports, adapters, modules and architecture tests are techniques. Introduce them for a specific dependency, visibility or coordination problem. Avoid speculative layers and wholesale migrations.

## Decision process

1. Trace a representative change through callers, business decisions, writes and integrations. Identify who interprets the rules and who can modify the state.
2. Check which consumers know storage details, which responsibilities change together and which can evolve independently. Use actual change history when available.
3. Separate three questions. What is hidden? Who owns the dependency contract? What enforces permitted relationships? An interface alone answers none of these reliably.
4. Choose the smallest reversible change that removes the unwanted knowledge or access. Keep direct calls when justified. Extract coordination when no participating capability owns the workflow.

## Verification obligations

- Trace the same change again. Identify which caller knowledge or access disappeared. Renaming a DAO or moving CRUD behind a facade can leave coupling intact.
- Inspect public signatures, returned mutable objects, subpackages, indirect dependencies and alternate write paths. Distinguish compiler enforcement, automated checks and conventions.
- Exercise failure between steps and verify required consistency. Check that a simple use case has gained no unjustified ports, mappings or packages.

## Project constraints

Inspect the affected callers, tests and build configuration first. Respect the configured Java release, framework contracts and dependency policy. Obtain approval before introducing preview or incubating features. Preserve observable behavior outside the requested change.

Distinguish requirements from assumptions. Ask a focused question only when missing evidence would materially change the solution. Document consequential assumptions. Keep investigation and verification proportional to risk.

## Using references

Apply the checks relevant to the change. Follow the links below when a trigger applies, starting with Essentials where present. Read detailed examples only to resolve a decision or uncertainty. Short references can be read in full.

In reviews, distinguish contract violations from design preferences. Give a concrete trigger, observable consequence and location for each defect. In implementation, test the affected behavior and report any unverified guarantees. Avoid unrelated rewrites.

## Review evidence

Before reporting a defect, give a counterexample reachable through the supported API under the declared types and project constraints. Label unresolved risks separately. Check guarantees already supplied by Java, the library and the implementation before adding validation or copies. Keep a sufficient solution intact. A review can legitimately have no findings.

## References

- Consult [Capability boundaries](references/capability-boundaries.md) when assigning business responsibilities, assessing cohesion, or decomposing capabilities.
- Consult [Package structure](references/package-structure.md) when arranging capabilities in Java packages and choosing their internal structure.
- Consult [Encapsulation](references/encapsulation.md) when restricting visibility or preventing implementation details from leaking through contracts.
- Consult [Dependency direction](references/dependency-direction.md) when diagnosing cycles, sharing contracts, or enforcing allowed dependency relationships.
- Consult [Composition and orchestration](references/composition-and-orchestration.md) when locating cross-capability workflows or establishing their execution guarantees.
- Consult [Infrastructure isolation](references/infrastructure-isolation.md) when choosing concrete boundaries, application-owned ports, or adapters around technical mechanisms.
- Consult [Representation boundaries](references/representation-boundaries.md) when separating transport, domain, and persistence data or locating conversions between them.
