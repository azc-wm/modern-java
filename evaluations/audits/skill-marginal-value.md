# Skill Marginal Value Audit

Audit date: 2026-12-20. Scope: canonical sources under `src/`, generated artifacts under `skills/`, shared policies under `policies/`, repository conventions, and available evaluation artifacts under `evaluations/`.

This report is analysis only. No skill, policy, distribution, evaluation criterion, or evaluation result was modified.

## Executive summary

No positive behavioral effect has been demonstrated for any Modern Java skill. `pilot-001` stopped at an environment gate before either subject ran. `pilot-002` completed with 43/44 acceptance scenarios passed for baseline and 37/44 adjudicated for the `data-oriented-java` condition, with coordinator scores of 81.82 and 63.73 respectively. Both authored test suites passed 8/8. This single-pair exploratory result favors baseline on the frozen task, but cannot establish that the skill caused the difference or that the result generalizes. The treatment read only `SKILL.md` (one command, no reference file), so the pilot tests the entrypoint, not any reference.

The skills contain coherent engineering positions, useful counterweights against overengineering, and a few concrete behavioral corrections. They also consume substantial context and duplicate existing Java and architecture knowledge. The largest costs are not the entrypoints but the reference corpus: all references cost roughly 13,900 estimated tokens for `data-oriented-java` and 7,820 for `java-architecture`; loading either skill with all references costs roughly 15,300 and 9,500 estimated tokens respectively. About one third of reference words are in `Essentials`; another ~1,050 words are tables of contents and repeated `Complexity accounting` blocks. Several references restate each other and the entrypoint.

The repository distribution is currently inconsistent. `python scripts/compose.py --check` fails: canonical directories are named `src/java-data-oriented` and `src/java-idioms`, while committed artifacts are `skills/data-oriented-java` and `skills/java-architecture`. `java-idioms` is not generated at all, and its entrypoint does not link its two references. `java-idioms` is also broader in its description than its content. This must be fixed before evaluating or distributing a third skill.

A competent baseline coding agent (pilot-002 baseline, no skills) already used records, a sealed payment outcome hierarchy, `List.copyOf`, constructor validation, revision invalidation, explicit exceptions, and confirmed/unknown/declined payment states. The skill-available implementation used more DOP-shaped constructs (nested records, sealed interfaces, a generic assessment wrapper, a service class) but also introduced public acceptance methods and a public assessment record that permit forged assessment values for the same invoice/revision, a `Finalized` representation without a discount amount, and a payment service that calls the provider again after a confirmed payment before rejecting the result. This does not prove the skill caused those defects, but it does show that DOP vocabulary and additional types do not by themselves establish correctness. The treatment run was also only an entrypoint run and used roughly twice the input tokens and 1.4 times the wall time of the baseline in a single unpaired sample.

Recommended direction: do not assume the planned catalog should be completed. Fix distribution and reference routing, compress entrypoints and long references aggressively into behavior-oriented or hybrid guidance, merge overlapping references (`ownership` into `mutability`, `optionality` into `constrained-values`, `capability-boundaries` into `package-structure`), restructure `java-idioms`, and run small paired evaluations of baseline versus current versus compressed guidance before preserving the larger corpus. No reference is justified for outright removal on current evidence, but several are weak as standalone references.

## Methodology

### Inspected artifacts

- Canonical skill templates and all 18 references under `src/`.
- Generated `skills/data-oriented-java` and `skills/java-architecture`; `src/java-idioms` is present but `skills/java-idioms` is absent.
- Shared policies `policies/context-acquisition.md` and `policies/context-loading.md`.
- Repository conventions in `AGENTS.md`, `README.md`, `REFERENCES.md`, and `scripts/compose.py` / `scripts/validate_skills.py`.
- Evaluation definitions, protocol, rubric, pilot-001 reports and metadata, and pilot-002 final report, acceptance results, metrics, and delivered implementations.
- Pilot-002 implementations were assessed by the recorded frozen acceptance suite and authored test runs; this audit did not execute or modify them.

### Measurement method

Lines, words, bytes, section word counts, code-block counts, link counts, and repeated blocks were measured directly from files. Token counts are estimates using `bytes / 4`, not a tokenizer measurement; they are suitable for relative comparison and cost budgeting, not exact billing. All token figures in this report are estimates unless explicitly labeled as measured bytes, words, or lines.

Three independent assessments were delegated to separate general reviewer subagents because no configured Luna implementation agent was available in this environment. Reviewers were asked for concrete evidence and were not told a preferred conclusion. Their findings were reconciled against the completed pilot-002 report and results. Reviewer observations about context-efficiency were quantified by the coordinator rather than accepted qualitatively.

### Evidence status

- Empirical effectiveness: **limited exploratory evidence only**. `pilot-001` is blocked before execution. `pilot-002` is a valid paired execution and favors baseline (43/44 versus 37/44 adjudicated), but cannot establish causation or generality.
- Technical correctness: assessed statically and against pilot-002 acceptance results; concrete defects and drift issues are confirmed below.
- Expected usefulness: an expert judgment based on content, redundancy, task specificity, and observed baseline/treatment code, not an empirical result.
- Activation evidence: `pilot-002` treatment tool usage shows `cat /home/runner/.agents/skills/data-oriented-java/SKILL.md`; no reference file was read. The skill entrypoint was discovered and activated; reference-level effectiveness remains untested.

## Skill-level findings

### `data-oriented-java`

**Engineering position.** Coherent: model domain data as precise, immutable, transparent values; make illegal states unrepresentable; separate data from operations; minimize total complexity. The entrypoint is unusually good at counterbalancing its own patterns (`src/java-data-oriented/SKILL.template.md:63-71`): type count is not complexity, mutation is allowed when justified, and simplest sufficient representation is preferred.

**Consequential decisions influenced.** Representation choice (records versus mutable aggregates), validation placement, use of distinct identity types, algebraic modeling of outcomes and states, immutability/snapshot behavior, and separation of computations from side effects. These are real decisions, but much of the advice is standard modern Java and overlaps `java-architecture` and `java-idioms`.

**Plausible failure modes corrected.** Primitive obsession, nullable fields representing mutually exclusive states, mutable aliases escaping, kitchen-sink service methods, boolean or exception-only failure reporting, and retaining stale derived results after data changes. The baseline implementation already avoids most of these without the skill, so the corrective value is unproven for a competent agent.

**Verification obligations.** Validation at construction and boundaries, relational invariants when composing independently produced results, recomputation after basis changes, exhaustive handling, confirmed versus unknown effects, and deep immutability checks. These are valuable, but they are dispersed across long references and largely stated as principles rather than executable checks.

**Cost and overlap.** Entrypoint is 94 lines / 677 words / 5,569 bytes (~1,392 estimated tokens including the loading policy). All nine references add 13,900 estimated tokens, for ~15,292 tokens if fully loaded. References share concepts heavily: `mutability` and `ownership` repeat copying/alias examples; `optionality`, `constrained-values`, and `semantic-identity` share construction and absence guidance; `algebraic-data-types`, `failure-representation`, and `state-transitions` all define outcome/state hierarchies; `data-transformations` repeats composition examples from `algebraic-data-types`. All 16 DOP/architecture references carry a `Complexity accounting` block (725 words total).

**Overengineering and combination risks.** Dedicated identity wrappers (`semantic-identity.md:22`), staged guarantee types (`data-transformations.md:99-131`), and state hierarchies (`state-transitions.md:69-120`) are presented as preferred without a concrete cost threshold. The entrypoint's transparency preference (`SKILL.template.md:33`) can appear to conflict with `java-architecture`'s narrowest-visibility and avoid-getters guidance (`java-architecture/SKILL.template.md:55-58`, `encapsulation.md:22-26`) when both skills are active. A competent agent can reconcile "transparent values" with "encapsulated implementation details", but the corpus does not state the reconciliation explicitly.

**Independent existence.** It addresses a distinct decision domain (domain data modeling) and can remain an independent skill. Its entrypoint should be compressed, its references pruned/merged, and its behavioral value evaluated before completion of the catalog.

**Skill recommendation:** COMPRESS; EVALUATE effect. The pilot-002 treatment is an entrypoint-only observation and cannot validate the references.

### `java-architecture`

**Engineering position.** Coherent and strongly anti-speculative: proportional architecture, business-capability boundaries, structural encapsulation, controlled dependency direction, infrastructure isolation, and incremental evolution (`src/java-architecture/SKILL.template.md:40-90`). The counterweights are more developed than the patterns: technical layering is allowed for small applications, and interfaces/delegation/mappers are rejected when introduced only to conform to a pattern.

**Consequential decisions influenced.** Package layout, visibility, ports/adapters, representation separation, cycle resolution, and orchestration placement. Most guidance is standard architecture knowledge and is useful mainly as a consistency check or when the project actually has multiple capabilities or external boundaries. For a small single-package application such as the invoice task, most references are inapplicable.

**Verification obligations.** Mostly structural: dependency direction, cycles, visibility leakage, public contract leakage of entities, boundary mapping ownership, and architecture tests/modules. These are actionable, though spread across references and stated more as review criteria than checks.

**Cost and overlap.** Entrypoint is 122 lines / 775 words / 6,654 bytes (~1,664 estimated tokens including both policies). Seven references add 7,820 estimated tokens. Entrypoint principles restate reference Essentials; `capability-boundaries` and `package-structure` overlap on capability layout; `composition-and-orchestration` overlaps `dependency-direction` on cycle extraction; `encapsulation`, `representation-boundaries`, and `infrastructure-isolation` overlap on contract leakage and boundaries. This skill is not exercised by any existing evaluation.

**Combination risk.** Its broad description ("Design, evaluate, implement, and evolve Java software architectures") can activate on tasks where a flat single-package design is correct. The references mitigate this by allowing simple structures, but the salience of five package layouts (`package-structure.md:45-158`) and the statement that a project "does not need to be large" (`package-structure.md:20`) create avoidable pressure toward anticipatory structure.

**Independent existence.** Architecture decisions are distinct from Java language/reference decisions and from DOP data modeling, so the skill can remain independent if compressed. It deserves evaluation on both small and multi-capability tasks to test whether it improves boundaries without increasing speculative structure.

**Skill recommendation:** COMPRESS; EVALUATE effect.

### `java-idioms`

**Engineering position.** Clear and compact: choose abstractions by semantic contract, prefer established mechanisms, preserve full API semantics, express control flow directly, and minimize implementation complexity. The compatibility constraints (check Java version, no unrequested preview features or dependencies) are useful behavioral guardrails.

**Consequential decisions influenced.** Collection/stream selection, API semantics, evaluation behavior, resource handling, and dependency/preview-feature restraint. However, the description at `src/java-idioms/SKILL.template.md:4` names collections, streams, generics, control flow, pattern matching, equality, functional interfaces, resource management, and standard library APIs. Only `collections.md` and `streams.md` exist, and the template has no `## References` section at all. The two bundled references are effectively unreachable from the skill instructions.

**Verification obligations.** Collections and streams references use a good behavior-oriented format with explicit decision criteria, failure modes, and verification obligations. The entrypoint itself does not route to them, so an agent that reads only `SKILL.md` never learns they exist.

**Cost and overlap.** Source entrypoint is 70 lines / 420 words / 3,450 bytes (~862 estimated tokens); composed with both policies it would be ~92 lines / 623 words / 4,891 bytes (~1,223 estimated tokens). References are only 931 estimated tokens combined. The content overlaps DOP mutability/ownership on collection exposure and snapshots, and overlaps `java-architecture` on dependency/proportionality. It is not present in `skills/`, and `compose.py --check` reports it missing.

**Overengineering and activation risks.** The broad description may activate on almost any Java implementation task while delivering no guidance on most named topics. The two references themselves are restrained and do not encourage overengineering. Because the skill is unwired and unpublished, its largest current risk is misleading discovery: an installed `java-idioms` directory cannot be produced consistently by the repository workflow, and a copied source template would promise more than it contains.

**Independent existence.** Java language and standard-library idiom selection is a legitimate independent trigger. The current artifact does not yet function as an independent skill. Either narrow its description to collections/streams and route them, or complete the missing topic coverage; only then is independent existence justified.

**Skill recommendation:** RESTRUCTURE; EVALUATE whether the two short references add value over baseline.

## Reference-level findings

Costs below are measured lines/words/bytes with `bytes / 4` token estimates. Evidence strength is weak/static unless noted; none of these references has an executed behavioral result.

### `algebraic-data-types.md`

- **Problem and decisions.** Addresses invalid field combinations, discriminator/patchwork records, combinatorial enumeration of independent dimensions, heterogeneous operation outcomes, and exhaustive handling. Useful decision criteria: product versus sum, variant-specific data, composing domain dimensions, relational invariants at composition boundaries, and requiring specific variants for downstream operations.
- **Prevents.** Flag soup, nullable fields, four-way combined enums for two independent properties, consumers inferring outcome cardinality, and overload-based handler confusion (`algebraic-data-types.md:200-245`).
- **Verification.** Exhaustive pattern matching without catch-all for closed alternatives, invariant establishment in constructors, and compatibility validation when composing independently valid values.
- **Duplication.** Overlaps `state-transitions.md` (state alternatives and outcomes), `failure-representation.md` (outcome hierarchies), `constrained-values.md` (construction invariants), `data-transformations.md` (composition), and `java-idioms`/entrypoint knowledge of records and sealed classes. The `DiscountAssessment`/`TaxAssessment`/`AssessedInvoice` example is repeated nearly verbatim in `data-transformations.md:122-155`.
- **Removal consequence.** Losing the product/sum/composition distinction and relational-invariant warning would remove one of the more useful DOP decision aids, especially the warning that independently valid components can still refer to different invoices/revisions/currencies.
- **Cost / value.** 259 lines, 1,075 words, 9,557 bytes, ~2,389 estimated tokens. Expected marginal value: moderate to high for complex domain modeling; low for simple data-holder tasks. Evidence strength: static only.
- **Where it can hurt.** Encourages a sealed hierarchy for every property, even when a boolean or nullable field is genuinely binary and local; "exhaustive without catch-all" creates edit friction for internal variants when a deliberate default exists; the long Java examples make the pattern more salient than the restraint.
- **Smallest effective set.** Keep decision criteria for product/sum/composition/relational invariants, one compact example of variant-specific data or composed dimensions, one sentence on heterogeneous outcomes, and the exhaustive-handling warning. Drop TOC after compression, combinatorial enumeration prose, duplicate record examples, and `Complexity accounting`. Target ~600-800 estimated tokens.
- **Recommendation:** COMPRESS.

### `constrained-values.md`

- **Problem and decisions.** Addresses invalid values admitted by general-purpose types and the distinction between intrinsic validity (constructible from the value's own data) and contextual validity (depends on external state). Decisions: establish intrinsic invariants at construction, validate contextual conditions where context exists, keep construction independent of services/database, convert untrusted input at boundaries, and avoid repeating validation for guarantees already established.
- **Prevents.** Primitive obsession, scattered defensive validation, context-dependent validation embedded in value constructors, and treating invalid construction like an expected external validation outcome.
- **Verification.** Check the valid value space, constructor invariants, composite invariants such as `DateRange`, immutable preservation, and boundary conversion.
- **Duplication.** Repeats entrypoint principle 3, `semantic-identity` validation guidance, `failure-representation`'s construction-versus-validation distinction, `optionality`'s required-value guidance, and standard Java record-constructor knowledge.
- **Removal consequence.** The intrinsic/contextual distinction and "do not check external context in constructors" rule are useful behavioral corrections; removing the reference entirely would lose a compact way to route construction-boundary decisions.
- **Cost / value.** 94 lines, 433 words, 3,624 bytes, ~906 estimated tokens. Expected marginal value: moderate; baseline already validated inputs in constructors, so the unique value is the boundary/context distinction and composition rule. Evidence strength: static only.
- **Where it can hurt.** Hardened value types for every primitive can inflate type count; unconditional constructor validation may turn expected external rejection into exceptions if the developer ignores the "distinguish invalid construction from expected validation failures" criterion.
- **Smallest effective set.** Keep the intrinsic/contextual definitions, construction/boundary rules, and one sentence on composite invariants; replace the two large `Discount` code blocks with a 4-6 line constructor snippet. Drop `Complexity accounting`. Target ~450-550 estimated tokens.
- **Recommendation:** COMPRESS (canonical target for merged optionality content).

### `optionality.md`

- **Problem and decisions.** Addresses ambiguity between required, absent, unknown, and invalid values. Decisions: require necessary values; represent legitimate absence explicitly; use `Optional` for binary absence when it improves the contract; distinguish meaningful absence alternatives; use empty collections instead of `Optional<List>`; avoid optional fields for mutually exclusive states; convert external nullability at boundaries.
- **Prevents.** Null sentinels, `Optional` fields for required data, empty-versus-unknown conflation, and modeling mutually exclusive states as a bag of optional fields.
- **Verification.** Required presence checks at construction, explicit alternatives, and collection semantics. Most of this is standard Java knowledge; the useful part is the distinction between binary absence, meaningful absence, and mutually exclusive states.
- **Duplication.** Overlaps `constrained-values` on construction/boundary rules, `algebraic-data-types` on alternatives, `failure-representation` on missing information, and Java `Optional` conventions. Baseline already rejects missing required input and models payment not-submitted/unknown explicitly without this reference.
- **Removal consequence.** Merging rather than removing loses no unique topic if its meaningful-absence and empty-collection rules are retained in the domain-values reference; a standalone route disappears.
- **Cost / value.** 91 lines, 431 words, 3,525 bytes, ~881 estimated tokens. Expected marginal value: low to moderate; largely existing knowledge with a small useful absence distinction. Evidence strength: static only.
- **Where it can hurt.** "Prefer `Optional`" can be applied indiscriminately to fields, parameters, and collections; the reference does give counter-rules, but they are scattered through prose.
- **Smallest effective set.** Keep 5-6 concise rules: required values excluded by type/construction; binary absence via `Optional`; meaningful absence via a small closed type; empty collection for zero elements; no optional fields for mutually exclusive states; boundary conversion. Drop the `Customer`/`DeliveryDate` examples and complexity accounting.
- **Recommendation:** MERGE into `constrained-values.md` (or a renamed domain-values reference).

### `semantic-identity.md`

- **Problem and decisions.** Addresses accidental substitution between domain identifiers sharing a general type. Decisions: prefer dedicated identity types when substitution permits invalid operations; validate each identifier's own constraints at construction; require presence where composition needs it; validate existence, uniqueness, authorization, and provenance only where the required context exists.
- **Prevents.** Passing a customer ID where an invoice ID is required, assuming a wrapper type proves existence/provenance, and conflating structural validity with referential validity.
- **Verification.** Separate intrinsic validation from referential validation; check construction null/shape constraints; validate external-state constraints at the right boundary.
- **Duplication.** Overlaps `constrained-values` and `optionality` validation rules; the Java wrapper/record mechanics are existing knowledge. It is distinct from those in focusing on type-level semantic separation.
- **Removal consequence.** The warning about provenance and the dedicated-type decision criterion are useful for domain-heavy work. Baseline used `String` IDs with runtime validation; a skill may shift behavior toward distinct types, but no correctness defect was demonstrated in baseline because cross-invoice application was structurally impossible.
- **Cost / value.** 86 lines, 373 words, 3,054 bytes, ~764 estimated tokens. Expected marginal value: moderate in domain modeling; low when runtime revision/identity checks already exclude misuse. Evidence strength: static + baseline code inspection.
- **Where it can hurt.** Encourages wrapper proliferation for every identifier even when no invalid substitution is possible or when mapping/serialization costs dominate; it gives no concrete threshold for "unnecessary reasoning". It also omits the option of a shared `UUID`/`String` with centralized validation when separation is not needed.
- **Smallest effective set.** Keep 4 decision criteria, a single short before/after snippet with one identity type, and the caveat that a wrapper proves separation, not existence or provenance. Drop the four incremental implicit/explicit/validated levels, complexity accounting, and TOC.
- **Recommendation:** COMPRESS.

### `state-transitions.md`

- **Problem and decisions.** Addresses the gap between valid states and valid transitions; consumers otherwise must inspect status and determine whether an operation is permitted. Decisions: use simple representations when states share structure/operations; use distinct state types when data/invariants/operations differ; express prerequisites in signatures; preserve identity/invariants; distinguish state modeling from persistence/concurrency/workflow; avoid state machines when direct operations suffice.
- **Prevents.** Status enums with nullable fields, `approve(Invoice)`/`pay(Invoice)` accepting invalid states, public constructors bypassing transition provenance, and assuming immutable snapshots are authoritative current state.
- **Verification.** Signature-level transition restrictions, invariant preservation, construction control for provenance, and explicit persistence/concurrency/staleness handling (`state-transitions.md:125-136`).
- **Duplication.** Overlaps algebraic data types (sum types/outcomes), data transformations (provenance/composition), constrained values (construction), and entrypoint principles. The baseline's mutable `Invoice` with revision guards already satisfies the task without state classes.
- **Removal consequence.** Losing the state-specific signature/provenance/staleness warnings would remove useful behavioral guidance for lifecycle domains; losing the example would lose little.
- **Cost / value.** 144 lines, 569 words, 4,811 bytes, ~1,203 estimated tokens. Expected marginal value: moderate; the parts about provenance and stale/repeated execution are the most distinctive. Evidence strength: static + baseline inspection.
- **Where it can hurt.** Pushing immutable state types onto a workflow that requires line edits, revision invalidation, and payment resolution can produce awkward return-value APIs or invalid intermediate states; "prefer simple states" mitigates this but receives less emphasis than the state-specific pattern.
- **Technical correctness issue.** The guarantee at `state-transitions.md:26` says each represented state satisfies intrinsic invariants, but the `Draft`/`Approved`/`Paid` records at lines 72-89 have no validation for null IDs/timestamps; the snippet also uses unqualified nested `Approved`/`Draft` names in `ApprovalOutcome` at lines 107-116, so the examples do not compile as one unit without qualification/imports.
- **Smallest effective set.** Keep the decision criteria, the transition-signature idea, the `ApprovalOutcome` idea, and the provenance/staleness caveats; use one small validatable example and drop the general-purpose-vs-state-specific contrast plus complexity accounting. Target ~550-650 estimated tokens.
- **Recommendation:** COMPRESS.

### `data-transformations.md`

- **Problem and decisions.** Addresses computation mixed with retrieval, mutation, persistence, notifications, and implicit ordering. Decisions: explicit inputs/outputs, pure transformations where practical, intermediate types at meaningful boundaries, sequential versus independent versus cumulative guarantees, composing assessments only for the same revision/context, separating decisions from effects, total versus partial operations, operation placement, and local mutation.
- **Prevents.** Service methods that combine lookup, mutation, save, and notification; implicit execution protocols; losing or invalidating prior guarantees; forcing an execution order that does not reflect domain dependencies; exposing local mutation.
- **Verification.** Check guarantee composition, prerequisite types, same-revision/same-context compatibility, explicit effect boundaries, and operation totality. The revision/compatibility guidance is directly relevant to invoice-style invalidation.
- **Duplication.** The `DiscountedInvoice`/`TaxedInvoice`/`AssessedInvoice` examples repeat `algebraic-data-types.md:122-155`; provenance/outcome guidance repeats state-transitions and failure-representation; pure/effect separation repeats entrypoint principle 4 and architecture composition. It is the largest DOP reference at 2,592 estimated tokens.
- **Removal consequence.** Losing the independent-versus-cumulative/sequential distinction and revision/context compatibility warning would lose useful composition guidance. Much of the rest is generic design prose and examples.
- **Cost / value.** 247 lines, 1,147 words, 10,367 bytes, ~2,592 estimated tokens. Expected marginal value: moderate; disproportionate cost. Evidence strength: static + baseline inspection.
- **Where it can hurt.** The staged `Invoice -> DiscountedInvoice -> TaxedInvoice -> PayableInvoice` pipeline encourages wrapper stacks for straightforward linear calculations; the threshold "meaningful semantic boundary" is not operational. It can also encourage over-fragmentation of cohesive operations despite its closing caveat.
- **Smallest effective set.** Keep 8-10 decision rules on explicit inputs/outputs, guarantee-driven composition (sequential/independent/cumulative), same-basis reconciliation, decision/effect separation, total/partial distinction, and local mutation allowance; include at most one short `AssessedInvoice` example. Drop TOC, coupled-service example, expanded independent-guarantee sequence, and complexity accounting. Target ~700-850 estimated tokens.
- **Recommendation:** COMPRESS.

### `failure-representation.md`

- **Problem and decisions.** Addresses ambiguous failure signals, exception-only modeling, generic result wrappers, and failure propagation/translation. Decisions: distinguish legitimate outcomes from contract failures; classify by operation responsibility, not technical origin; use exceptions when local handling is unnecessary; preserve context; distinguish invalid construction from expected input rejection; distinguish confirmed failure from unknown effect; avoid generic results unless shared composition needs them; translate failures at semantic boundaries.
- **Prevents.** Boolean failure signals, treating all failures as exceptions, hacks converting programming defects to domain outcomes, swallowing/re-logging failures at intermediates, retrying unknown effects, misleading domain translation of technical failures, and generic `Result` boilerplate without a need.
- **Verification.** Check outcome alternatives, propagation versus accumulation, confirmed-versus-unknown effect semantics, retry safety, construction/validation ownership, and translation preserving diagnostic causes.
- **Duplication.** Overlaps algebraic data types (outcomes), constrained values (construction versus validation), state-transitions (approval outcomes), architecture boundary translation, and baseline's typed payment outcomes. The generic `Result<T,E>` snippet is one of the riskier pieces of duplicated machinery.
- **Removal consequence.** The confirmed-versus-unknown effect and "handle at the narrowest sufficient boundary" rules are especially valuable for payment/external integrations; losing them would reduce a real behavioral correction. The generic result and long outcome examples are replaceable.
- **Cost / value.** 189 lines, 1,040 words, 8,746 bytes, ~2,186 estimated tokens. Expected marginal value: moderate to high on effectful/boundary-heavy tasks; lower when the task prompt explicitly defines outcomes (as the invoice task does). Evidence strength: static + baseline/treatment inspection.
- **Where it can hurt.** Encourages sealed outcome proliferation for every operation and generic `Result` wrappers despite caveats; may make simple exception paths look architecturally suspect.
- **Smallest effective set.** Keep decision criteria, typed domain outcomes, exception criteria, construction-versus-validation split, propagation/accumulation distinction, confirmed/unknown distinction and retry caution, boundary translation, and generic-result caution. Use one short `ApprovalOutcome` example and one sentence on construction validation; drop the generic `Result` code block, long inline sequences, TOC, and complexity accounting. Target ~700-850 estimated tokens.
- **Recommendation:** COMPRESS.

### `mutability.md`

- **Problem and decisions.** Addresses aliasing and change over time; distinguishes mutable data, final references, unmodifiable views, immutable snapshots, and transitively immutable values. Decisions: identify value versus live view versus evolving state; copy/convert at representation boundaries; inspect nested elements/arrays/views; use snapshots for stable observations; allow local mutation; choose withers/domain operations when meaningful.
- **Prevents.** Final field mistaken for immutable value, unmodifiable view mistaken for snapshot, exposed constructor/accessor alias, shallow copy containing mutable elements, array aliasing and content equality/hash mistakes, unnecessary defensive copying.
- **Verification.** Inspect observable object graph, snapshot depth, null rejection and copying costs (`List.copyOf` rejects null elements), array clone boundaries and equality/hash contract, and allocation impact.
- **Duplication.** Heavily overlaps `ownership.md` (same `Invoice` alias and controlled ownership examples), entrypoint principle 2, architecture encapsulation, and `java-idioms` collections' aliasing/mutability obligations. Its concrete Java pitfalls are the most valuable part.
- **Removal consequence.** Losing the unmodifiable-view versus snapshot and mutable-record-component/array pitfalls would remove concrete specialized knowledge and a common source of subtle defects. Baseline already used `List.copyOf` and immutable records, but review/refactoring tasks can benefit.
- **Cost / value.** 201 lines, 900 words, 7,374 bytes, ~1,844 estimated tokens. Expected marginal value: high among references for correctness-sensitive Java; cost can be cut substantially. Evidence strength: static; baseline already applies part of it.
- **Where it can hurt.** Encourages copying every input and constructing immutable overloads where a live view or internal mutation is justified; the "measure copying costs" caveat is late and brief. Absorbing ownership rules could increase pressure unless "one owner may mutate" remains explicit.
- **Smallest effective set.** Keep the 5-row stability guarantee table (or compact bullet list), fixed-reference/unmodifiable-view/snapshot/transitive distinction, one boundary-copy rule, array clone/accessor/equality warning, and local-mutation/live-view exceptions. Merge ownership's authority/transfer rules into a short section. Drop long `Invoice` comparisons, repeated consumer-impact example, TOC, and complexity accounting. Target ~800-950 estimated tokens for the merged reference.
- **Recommendation:** COMPRESS (canonical target for merged ownership content).

### `ownership.md`

- **Problem and decisions.** Addresses mutation authority when multiple components share mutable state. Decisions: explicit owner; separate access from authority; share immutable values; prevent mutable alias escape; copy externally supplied mutable data; expose snapshots or controlled operations; make transfer explicit; constrain shared mutation; prefer simplest ownership model.
- **Prevents.** Classes that appear to own state but cannot preserve invariants, naming-convention "ownership transfer", thread-safe collections mistaken for multi-operation invariant safety, exposed repositories bypassing capability authority.
- **Verification.** Check every constructor/accessor alias path, ownership transfer preconditions, coordination model, and component-boundary mutation paths. Most of this is already covered by `mutability` and `encapsulation`.
- **Duplication.** Very high with `mutability` (implicit/controlled ownership code is the same invoice-collection example), architecture encapsulation, and component-boundary guidance.
- **Removal consequence.** Merging retains the two distinctive contributions (authority versus access; Java does not enforce transfer; exposed repositories bypass invariants) while removing a separate file and cross-reference route. The architecture ownership paragraph belongs better in an architecture reference or in the merged mutability/ownership section.
- **Cost / value.** 117 lines, 544 words, 4,542 bytes, ~1,136 estimated tokens. Expected marginal value: low to moderate as a standalone reference; moderate as merged content. Evidence strength: static + baseline shows a single private aggregate owner.
- **Where it can hurt.** Duplicates mutability advice and may make agents treat every mutable value as needing exotic ownership conventions; Java has no compiler-enforced ownership, and the reference itself notes naming conventions are not guarantees.
- **Smallest effective set.** Preserve owner/authority definition, no mutable aliases escaping, snapshot/controlled operations rule, transfer caveat, shared-mutation/multi-operation invariant warning, and component-boundary authority rule. Drop all example classes, TOC, and complexity accounting. Target ~250-350 estimated tokens when merged.
- **Recommendation:** MERGE into `mutability.md`.

### `capability-boundaries.md`

- **Problem and decisions.** Addresses boundaries derived from schemas/technical components instead of business capabilities. Decisions: identify capabilities through responsibilities/operations; group shared rules/invariants/lifecycle/reasons to change; keep dependent entities with their lifecycle owner; separate on evolution/contract grounds; distinguish capability from use case; prefer coarse boundaries when understanding is incomplete; decompose recursively only when justified.
- **Prevents.** Entity-per-package fragmentation, cross-component coordination for one invoice's lines/tax/discount, premature subcapabilities, and package-size-driven decomposition.
- **Verification.** Use cohesion/change/dependency indicators as evidence, not rules; check cross-boundary access to internal details and recursive decomposition contracts.
- **Duplication.** Overlaps `package-structure` (mapping capabilities to packages and subpackage visibility), `java-architecture` entrypoint principle 2, and `composition-and-orchestration`.
- **Removal consequence.** Losing boundary heuristics matters for multi-capability systems; merging into package-structure keeps them while reducing a route and repeated examples. For single-capability tasks it is mostly inapplicable.
- **Cost / value.** 91 lines, 394 words, 3,463 bytes, ~866 estimated tokens. Expected marginal value: moderate for multi-capability design; low for small apps. Evidence strength: static only; no architecture execution.
- **Where it can hurt.** "Prefer coarse boundaries when domain understanding is incomplete" is useful, but the list of separation indicators plus recursive decomposition can still justify premature splitting in small systems.
- **Smallest effective set.** Keep responsibility/cohesion/lifecycle grouping rules, separation indicators, coarse-first advice, and recursive-decomposition caveat. Merge into `package-structure`; drop the two directory tree examples and complexity accounting. Target addition ~300-400 estimated tokens.
- **Recommendation:** MERGE into `package-structure.md`.

### `package-structure.md`

- **Problem and decisions.** Addresses technical-layer dispersion, access boundaries versus package layout, subpackage visibility, and proportional structure. Decisions: evaluate scope/complexity/lifecycle/growth; allow flat or layered structures for small/simple apps; prefer capability packages when justified; keep code that changes together close; favor encapsulated packages/public entrypoints; avoid gratuitous technical subpackages or added layers.
- **Prevents.** Distributed business rules across controller/service/repository packages, exposing implementation types for cross-package access, assuming subpackages inherit parent package access, and adopting vertical slicing with speculative mappers/interfaces.
- **Verification.** Check actual visibility and dependency guarantees; know that Java packages/subpackages are independent access units; add architecture tests/modules when stronger enforcement is needed.
- **Duplication.** Overlaps `capability-boundaries`, `encapsulation`, `dependency-direction`, and entrypoint principle 2. The five full directory trees (54 code lines) are mostly illustrative of one conceptual progression.
- **Removal consequence.** Losing the flat-versus-technical-versus-capability layout contrast and subpackage visibility fact would lose practical Java-specific guidance; the five diagrams are replaceable by a compact comparison.
- **Cost / value.** 170 lines, 716 words, 6,944 bytes, ~1,736 estimated tokens. Expected marginal value: moderate; cost is high due diagrams and repeated explanations. Evidence strength: static only; baseline's single flat package aligns with its small scope.
- **Where it can hurt.** The elaborate progression to structured capabilities can make a small project look under-engineered; "reasonably foreseeable" capabilities (`package-structure.md:38`) and "does not need to be large" (`:20`) encourage anticipatory structure despite the proportionality caveat.
- **Technical drift.** The Sources line (`package-structure.md:169`) cites JLS Sections 6.6 and 7 but links only to the Java 24 Section 7 page; `REFERENCES.md` uses Java 21. Update or cite both sections accurately.
- **Smallest effective set.** Merge capability-boundary heuristics, keep flat/technical/capability/encapsulated distinctions in one compact text comparison, retain subpackage visibility and public-entrypoint/no-mandatory-facade rules, and drop three redundant tree diagrams, TOC, and complexity accounting. Target ~650-800 estimated tokens total.
- **Recommendation:** COMPRESS (canonical target for merged capability-boundaries content).

### `encapsulation.md`

- **Problem and decisions.** Addresses accidental contracts created by exposed implementation details. Decisions: narrowest visibility; expose operations rather than internal components; keep types/constructors/methods/fields hidden unless justified; avoid getters/setters without consumer need; protect exposed data from mutation; do not widen visibility for tests; account for framework access without expanding API; prefer enforceable boundaries; align access with mutation authority.
- **Prevents.** Public repositories/calculators bypassing business operations, returning JPA entities from public APIs, widening for test convenience, and getter/setter leakage.
- **Verification.** Check Java visibility semantics, public contract surface, mutation guarantees, test/framework needs, and whether a facade is actually necessary (existing components may serve as entrypoints).
- **Duplication.** Overlaps entrypoint principle 3, `package-structure`, `representation-boundaries`, `data-oriented-java` transparency (tension), and standard Java accessibility knowledge. The Java visibility guarantee list is existing knowledge.
- **Removal consequence.** Losing the contract-leakage example and "do not widen for tests / no mandatory facade" reminders would reduce practical review guidance; the visibility semantics themselves are easily assumed by a competent agent.
- **Cost / value.** 95 lines, 468 words, 3,670 bytes, ~918 estimated tokens. Expected marginal value: moderate as a review checklist; low as new knowledge. Evidence strength: static only.
- **Where it can hurt.** "Default to narrowest visibility" and "avoid getters" can conflict with transparent DOP value access and framework/record access patterns; needs explicit reconciliation with public data values versus encapsulated implementation state.
- **Smallest effective set.** Keep visibility defaults, contract leakage warning, mutation protection, test/framework caveat, and no-mandatory-facade note. Use one compact public-internal contrast; drop the two full code blocks, TOC, and complexity accounting. Target ~400-500 estimated tokens.
- **Recommendation:** COMPRESS.

### `dependency-direction.md`

- **Problem and decisions.** Addresses propagative coupling, implementation knowledge, architectural cycles, and shared dependencies. Decisions: depend on exposed contracts; minimize contract dependencies; keep capabilities acyclic; resolve cycles by origin (encapsulation, extraction, inversion, boundary reconsideration); share abstractions only for shared semantics; avoid hiding cycles with interfaces/async; evaluate indirect dependencies; enforce when language is insufficient.
- **Prevents.** Circular capabilities, shared/common/utils dumping grounds, cycle concealment via interfaces or messaging, premature shared abstractions, and assuming package visibility enforces dependency direction.
- **Verification.** Determine cycle origin, check remaining capability/runtime cycles after change, inspect indirect dependencies, and use architecture tests/build modules/JPMS when justified.
- **Duplication.** Overlaps entrypoint principle 4, architecture composition, infrastructure isolation, encapsulation, and capability boundaries. Cycle-resolution patterns are the most distinctive part.
- **Removal consequence.** Losing the cycle-origin diagnosis and Java package-visibility limitation would remove concrete structural guidance; merging/compressing retains that while cutting repetition.
- **Cost / value.** 114 lines, 567 words, 5,109 bytes, ~1,277 estimated tokens. Expected marginal value: moderate for multi-module/multi-capability systems; low for single-package projects. Evidence strength: static only; baseline had one package.
- **Where it can hurt.** Can encourage premature architecture tests or shared-contract extraction; "implement enforcement proportionally" and "prefer direct dependencies" mitigate this but appear after a long list of intervention types.
- **Smallest effective set.** Keep acyclic dependency rules, shared-semantics caveat, cycle-resolution decision tree in compact bullets, and structural-enforcement caveat. Drop TOC, detailed examples, and complexity accounting. Target ~500-600 estimated tokens.
- **Recommendation:** COMPRESS.

### `composition-and-orchestration.md`

- **Problem and decisions.** Addresses cross-capability workflows and scattered coordination. Decisions: compose through exposed contracts; keep capability rules inside their owner; assign orchestration to the owner of the complete business operation or an explicit business-oriented slice; keep internal coordination within the capability; prefer direct composition; make order/condition/failure/transaction semantics explicit; avoid events/workflow engines unless justified.
- **Prevents.** Implicit orchestration hubs inside a capability, global technical orchestration packages, unnecessary async/workflow engines, and assuming composition provides atomicity.
- **Verification.** Check ownership of cross-capability sequences, transaction/retry/failure guarantees, and whether orchestration locality matches the operation.
- **Duplication.** Overlaps entrypoint principle 4, dependency-direction cycle extraction, capability boundaries, and general use-case modeling. Most content is only relevant when multiple capabilities exist.
- **Removal consequence.** Losing orchestration locality and execution-guarantee warnings would reduce architecture guidance for cross-capability systems; little is lost for single-capability tasks.
- **Cost / value.** 84 lines, 424 words, 3,769 bytes, ~942 estimated tokens. Expected marginal value: moderate in multi-capability systems; low otherwise. Evidence strength: static only.
- **Where it can hurt.** Suggesting an explicit orchestration component can add a class/package even for a simple sequence that naturally belongs to one capability; the locality rule helps, but the example foregrounds extraction.
- **Smallest effective set.** Keep ownership/locality rules, direct-composition preference, explicit execution-guarantee caution, and anti-event/workflow caveat; keep one short contrast or omit code examples. Drop complexity accounting. Target ~350-450 estimated tokens.
- **Recommendation:** COMPRESS.

### `infrastructure-isolation.md`

- **Problem and decisions.** Addresses infrastructure mechanisms dictating business logic. Decisions: express infrastructure operations in application terms; keep technical representations/protocols outside business logic; prefer concrete encapsulated components when sufficient; introduce ports for concrete dependency inversion/evolution/testability benefits; define ports from application needs; make side effects/failure/consistency explicit; assemble at composition boundaries; avoid abstractions adding no guarantees.
- **Prevents.** `EntityManager` in business services, ports added only to satisfy a pattern, infrastructure-shaped APIs, and hidden side effects/failure modes.
- **Verification.** Check boundary meaning, dependency direction, side-effect/failure/consistency contracts, and composition-boundary assembly.
- **Duplication.** Overlaps entrypoint principle 5, dependency-direction inversion, representation boundaries, and architecture encapsulation. Baseline used a concrete `PaymentProvider` boundary and in-memory implementation because the task required simulation; the task prompt already supplied the boundary.
- **Removal consequence.** Losing the "concrete encapsulation may be enough" counterweight and application-owned port criteria would remove a useful anti-overengineering rule; the three code examples add little beyond it.
- **Cost / value.** 93 lines, 394 words, 3,248 bytes, ~812 estimated tokens. Expected marginal value: moderate; compressible. Evidence strength: static only.
- **Where it can hurt.** Could make every technical dependency feel like it needs a port/adapter; the concrete-encapsulation alternative is present, but the ports-and-adapters example is longer and more memorable. "Encapsulation, dependency inversion, structural isolation are independent" is accurate but abstract.
- **Smallest effective set.** Keep the decision rules, the independence caveat, port definition, and one short before/after example or prose contrast; drop three code variations, complexity accounting. Target ~350-450 estimated tokens.
- **Recommendation:** COMPRESS.

### `representation-boundaries.md`

- **Problem and decisions.** Addresses sharing transport, domain, and persistence representations across concerns with different contracts and evolution. Decisions: separate when contracts/invariants/lifecycles/reasons to change differ; keep serialization/persistence from dictating domain; localize mapping; validate domain invariants from external data; expose only needed fields; allow reuse when contracts align; avoid redundant representations/mappers solely for pattern purity.
- **Prevents.** JPA entity as API/domain object, structural similarity mistaken for semantic equivalence, leaking persistence/transport requirements, and over-mapping small aligned systems.
- **Verification.** Check each representation's contract, boundary mapping ownership, invariant establishment from external data, and whether reuse is genuinely safe.
- **Duplication.** Overlaps entrypoint infrastructure isolation, encapsulation contract leakage, architecture dependency direction, and general DTO/entity separation knowledge. Three long code examples (58 code lines) repeat one progression.
- **Removal consequence.** Losing the "allow reuse when contracts align" and boundary mapping rules would remove useful judgment; the three-way distinction and examples are replaceable by one compact comparison.
- **Cost / value.** 146 lines, 566 words, 5,075 bytes, ~1,269 estimated tokens. Expected marginal value: moderate to high in layered applications with external interfaces; low in the single-process invoice task. Evidence strength: static only.
- **Where it can hurt.** Can prompt three representations and mapper layers for a small CRUD application; counter-caveat exists (`representation-boundaries.md:42-43`) but is one bullet after a long pattern demonstration.
- **Smallest effective set.** Keep the three concern types, separation decision criteria, reuse-when-aligned rule, boundary mapping ownership, and invariant establishment; use one short contrast instead of `Shared`/`Partial`/`Concern-specific` code blocks. Drop TOC, long snippets, and complexity accounting. Target ~500-600 estimated tokens.
- **Recommendation:** COMPRESS.

### `collections.md`

- **Problem and decisions.** Addresses collection contract selection and exposure. Decisions: choose semantics first, access patterns second; express uniqueness/ordering/association; prefer structural guarantees; distinguish validation from normalization; distinguish mutable collection/unmodifiable view/snapshot; choose by dominant access; add indexes only with justified consistency cost.
- **Prevents.** List-by-default, repeated linear searches, unspecified encounter-order dependence, exposing backing views, silently discarding duplicates or resolving key conflicts, mutating hash/order-relevant elements, unsafe implementation swaps, assuming multi-step atomicity, and custom collection abstractions without guarantees.
- **Verification.** Explicit checklist covering cardinality/duplicates, order, equality/hash, null acceptance, structural/element mutability, aliasing, key-value semantics, complexity, and shared atomicity/thread-safety.
- **Duplication.** Overlaps DOP mutability/ownership on snapshots/aliasing and entrypoint semantics; most basic collection facts are existing knowledge. The compact verification checklist is the main distinctive value.
- **Removal consequence.** Removing it loses a small, well-shaped review checklist for collection changes; functional impact is likely modest for competent agents but consistency could decline on review tasks with subtle aliasing/duplicate issues.
- **Cost / value.** 43 lines, 283 words, 2,250 bytes, ~562 estimated tokens. Expected marginal value: moderate; already one of the cheapest references and correctly behavior-oriented. Evidence strength: static only; baseline used `List.copyOf`/`List.of`/`ArrayDeque` without a keyed/uniqueness requirement.
- **Where it can hurt.** "Expose the least restrictive abstraction" (`collections.md:9`) is ambiguous between "most general API contract" and "smallest capability surface"; it could be cited to justify exposing mutable concrete collections. The closing sentence repeats the opening thesis.
- **Smallest effective set.** Keep decision criteria and failure/verification lists, clarify line 9 to "expose the narrowest contract that preserves required guarantees", drop repeated closing sentence. A compressed version is proposed below.
- **Recommendation:** COMPRESS (minor, mostly clarity).

### `streams.md`

- **Problem and decisions.** Addresses choosing streams versus explicit iteration and preserving stream contracts. Decisions: streams for cohesive transformation/selection/aggregation; explicit iteration for evolving state, ordered effects, conditional termination, or recovery; operations that express intent; don't replace imperative code without semantic clarity/complexity benefit.
- **Prevents.** Materializing collections only for existence/first lookup, external mutable accumulators, depending on intermediate side effects, stateful predicates/interference, duplicate-key resolution, unsafe parallel execution, hidden procedural complexity in lambdas.
- **Verification.** Empty input, cardinality/duplicates, encounter order, null handling, result mutability, evaluation/termination, side effects, resource lifecycle for resource-backed streams.
- **Duplication.** Overlaps generic Java knowledge and `collections` semantics; no direct DOP duplication besides general evaluation/side-effect advice. It is already behavior-oriented and concise.
- **Removal consequence.** Removing it loses a compact checklist; likely modest impact for competent agents, but context cost is low and the pipeline-specific verification points are easy to omit during review.
- **Cost / value.** 34 lines, 190 words, 1,475 bytes, ~369 estimated tokens. Expected marginal value: moderate; proportionate cost. Evidence strength: static only; baseline correctly used a stream reduction and imperative queue handling.
- **Where it can hurt.** Could be over-applied to replace clear imperative loops; its own decision criteria and final sentence explicitly resist that. It does not mention one-shot pipeline reuse or laziness pitfalls directly, though "evaluation and termination behavior" partly covers them.
- **Smallest effective set.** The current file is close to minimal; clarify one-shot/laziness under evaluation/termination and keep the rest. A tightened version is proposed below.
- **Recommendation:** KEEP.

## Content classification

Classification reflects each content cluster's primary behavioral contribution, not whether it is technically correct. Many clusters serve more than one purpose; the table names the primary class.

| Class | Representative content | Assessment |
|---|---|---|
| Existing knowledge | Java visibility rules (`encapsulation.md:13-18`), package/subpackage access (`package-structure.md:24-32`), records/sealed types syntax, `Optional` basics, collection/stream basics, standard architecture layering | Correct but largely known to a competent Java agent. Low marginal value alone; keep only when it anchors a decision or verification step. |
| Decision guidance | Product vs sum types and compositional dimensions (`algebraic-data-types.md:40-55`), intrinsic vs contextual validity (`constrained-values.md:11-27`), out-of-open vs exceptions (`failure-representation.md:36-50`), custom vs concrete infrastructure (`infrastructure-isolation.md:20-28`), collection/stream selection criteria | The strongest content in the corpus. It changes choices between legitimate alternatives rather than teaching facts. Still needs compression and empirical confirmation. |
| Behavioral correction | `mutability.md` (snapshot vs view, array aliasing), `ownership.md` (mutation authority, transfer caveat), `failure-representation.md` (unknown vs confirmed effect, no blind retry), `state-transitions.md` (provenance/stale state), `java-architecture` proportionality and no-pattern-conformance rules | Plausible reliability improvements for tendencies agents may exhibit. Strongest claims need evaluation because baseline already demonstrates many desired behaviors when prompted. |
| Verification obligation | `collections.md` and `streams.md` checklists; mutability object-graph checks; failure propagation/retry and translation checks; architecture dependency/enforcement checks; `state-transitions` persistence/staleness caveats | High actionability per token, especially in behavior-oriented references. Should be foregrounded rather than buried after prose. |
| Specialized knowledge | `List.copyOf` shallow/null behavior and unmodifiable-view aliasing (`mutability.md:89-160`), array component equality/hash and defensive copying, Java package visibility not enforcing dependency direction (`dependency-direction.md:101-105`), subpackages not inheriting package access | Non-obvious interactions worth retaining selectively. Some are embedded in otherwise verbose examples. |
| Engineering preference | Minimize total complexity, simplest sufficient representation/architecture, prefer transparency, prefer explicit representations, prefer direct composition, avoid interfaces/mappers for pattern purity | Legitimate prioritization among valid approaches. Valuable as guardrails against overengineering, but should be phrased with decision triggers and counterweights rather than absolute defaults. |
| Redundant content | 725 words of repeated `Complexity accounting` blocks across 16 references; 321 words of tables of contents; `DiscountAssessment`/`TaxAssessment` examples duplicated between algebraic and transformations; snapshot/copy examples in mutability and ownership; outcome hierarchies in algebraic/failure/state; entrypoint principles restated in reference Essentials; cross-skill overlap between mutability and collections | Redundant with each other or with entrypoints, not merely with the model's prior knowledge. Prime compression targets. |
| Counterproductive guidance | Unthresholded identity wrappers, staged guarantee-type pipelines, anticipatory "reasonably foreseeable" structure, exhaustive pattern matching without catch-all as a blanket rule, "least restrictive abstraction" ambiguity, generic `Result` example, DOP transparency versus architecture narrowest-visibility tension | Risks unnecessary types, indirection, friction, or conflicting application when multiple skills load. Counterweights exist but should be sharpened and tested. |

## Context consumption analysis

### Measured size overview

All measurements below are direct file measurements; token counts are `ceil(bytes / 4)` estimates.

| Artifact set | Lines | Words | Bytes | Est. tokens |
|---|---:|---:|---:|---:|
| `data-oriented-java` entrypoint (`skills/.../SKILL.md`, incl. policy) | 94 | 677 | 5,569 | 1,392 |
| `data-oriented-java` all 9 references | 1,428 | 6,512 | 55,600 | 13,900 |
| `data-oriented-java` entrypoint + all references | 1,522 | 7,189 | 61,169 | 15,292 |
| `java-architecture` entrypoint (`skills/.../SKILL.md`, incl. policies) | 122 | 775 | 6,654 | 1,664 |
| `java-architecture` all 7 references | 793 | 3,529 | 31,278 | 7,820 |
| `java-architecture` entrypoint + all references | 915 | 4,304 | 37,932 | 9,483 |
| `java-idioms` source entrypoint (not composed/generated) | 70 | 420 | 3,450 | 862 |
| `java-idioms` composed entrypoint (hypothetical, with policies) | 92 | 623 | 4,891 | 1,223 |
| `java-idioms` both references | 77 | 473 | 3,725 | 931 |
| All source templates + references + policies | — | 12,303 | 105,758 | 26,440 |
| Policies embedded per generated skill | context-acquisition 14 L/116 w/~219 tok; context-loading 10 L/95 w/~165 tok | | | |

Individual reference costs range from ~369 tokens (`streams.md`) to ~2,592 tokens (`data-transformations.md`). The most expensive five are `data-transformations` (~2,592), `algebraic-data-types` (~2,389), `failure-representation` (~2,186), `mutability` (~1,844), and `package-structure` (~1,736). Even a selective agent that loads 2-3 references commonly pays 3,000-6,000 estimated tokens per skill in addition to the entrypoint, before any task code.

### Progressive disclosure

- The `Essentials` / `Detailed guidance` split is structurally sound: Essentials precedes detailed examples, headings are meaningful, and references over 100 lines include a table of contents. Essentials contain ~33.3% of DOP reference words and ~36.4% of architecture reference words, so selective `Essentials` reading can save roughly two thirds of reference prose when the harness supports partial reads.
- In practice, the pilot-002 treatment read `SKILL.md` with `cat` and did not read any reference. The harness guidance says the agent can use tools to read files, but the experiment does not show whether agents actually use partial reads or follow the policy. The policy's instruction "use partial file reads when available" is therefore unvalidated in the target environment.
- The reference format is mixed. DOP/architecture references mostly use knowledge-oriented `Problem / Guarantees / Decision criteria / Detailed guidance / Complexity accounting`. `collections.md` and `streams.md` use behavior-oriented `Decision criteria / Failure modes / Verification obligations`. Neither existing split is automatically optimal.
- The `Complexity accounting` blocks total 725 words across 16 references; the nine tables of contents total 321 words. Together they are ~1,046 words (roughly 1,400 estimated tokens) of largely non-decisional structure. Once references are compressed below 100 lines, mandatory TOCs disappear naturally.
- Table of contents overhead is only one dimension. More important is that many references continue after Essentials with long `record`/`sealed` code examples that restate the same pattern. The smallest behavioral payload in several references is a handful of decision criteria plus one verification checklist; the current format obligates the agent to skim examples to find it.

### Format comparison and preferred direction

- **Knowledge-oriented** (`Problem`, `Guarantees`, `Decision criteria`, detailed explanations, examples): preserves conceptual understanding and is useful for complex domain modeling (`algebraic-data-types`, `state-transitions`, `failure-representation`). In the current corpus it is too verbose and often turns a short decision rule into 150-260 lines.
- **Behavior-oriented** (`Decision criteria`, `Failure modes`, `Verification obligations`): best when the goal is consistency on review/implementation tasks. `collections.md` and `streams.md` demonstrate this; their cost is low and their content is directly checkable. It is weaker for explaining non-obvious distinctions (e.g., intrinsic vs contextual validity, snapshot depth, unknown payment outcomes) unless paired with a concise explanation.
- **Hybrid**: preferred for most references. Use concise operational guidance (decision criteria, failure modes, verification obligations), add selective explanations only where a guarantee is non-obvious (e.g., unmodifiable view versus snapshot, array component aliasing, same-revision composition, confirmed vs unknown effects), and keep at most one small example per non-obvious distinction. A target of 300-800 estimated tokens per reference is achievable without losing the behavioral payload. Do not impose one template mechanically; `collections`/`streams` can stay behavior-oriented, while `mutability` and `failure-representation` need short explanatory distinctions.

## Redundancy and overlap analysis

| Overlap | Evidence | Consequence |
|---|---|---|
| Repeated `Complexity accounting` template across 16 references | `grep` finds it in all DOP and architecture references; total ~725 words | Restates each concern as eliminated/centralized/displaced/introduced without changing decisions; should be removed from most references or replaced with one concrete complexity trade-off where non-obvious. |
| TOCs in 9 long references | ~321 words; 8-17 links per file | Useful only when references remain long; after compression most references fall under 100 lines and TOCs can go. |
| `mutability` vs `ownership` | Both show `Invoice`/`lines` aliasing; ownership's controlled-ownership example repeats snapshot/encapsulation; cross-links at `mutability.md:87` and `ownership.md:90` | Merge ownership authority/transfer content into mutability; remove duplicate example. |
| `optionality` vs `constrained-values` vs `semantic-identity` | Construction/non-null validation repeated; optionality's closure alternatives referenced to algebraic types; semantic-identity validation caveat repeats constrained-values | Merge optionality into a domain-values reference; keep semantic-identity only if its dedicated-type heuristic earns its context. |
| `algebraic-data-types` vs `data-transformations` | `DiscountAssessment`, `TaxAssessment`, `AssessedInvoice` repeated almost verbatim; both discuss composition and relational invariants | Canonicalize one ownership of the example and cross-reference; avoid loading two copies of the same model. |
| `algebraic-data-types` vs `failure-representation` vs `state-transitions` | Outcome sealed hierarchies and exhaustive-switch guidance recur; state-transitions reuses `ApprovalOutcome` concept | Keep domain-specific distinctions in each, but use one shared minimal example pattern and remove repeated outcome basics. |
| DOP/architecture entrypoints vs reference Essentials | Core principles summarize the same rules references repeat in Problem/Guarantees/Decision criteria | Reference Essentials should add operational detail, not restate the entrypoint; compress both together. |
| `capability-boundaries` vs `package-structure` | Boundary heuristics and package layout address the same capability decomposition; cross-reference at `capability-boundaries.md:91` | Merge into one capability-structure/package reference; retain mapping and subpackage visibility in one place. |
| `composition-and-orchestration` vs `dependency-direction` | Cycle extraction and orchestration ownership overlap; dependency-direction links directly to composition | Keep distinct decision focus but remove repeated cross-capability workflow explanation. |
| `encapsulation` vs `representation-boundaries` vs `infrastructure-isolation` | Contract leakage, public entities, ports/adapters, visibility all recur | Consolidate boundary rules or cross-reference strongly; compress each to its distinctive decision criteria. |
| DOP `mutability`/`ownership` vs idioms `collections` | Snapshot/mutable/unmodifiable-view distinctions and exposed backing state obligations appear in both | Cross-reference the canonical mutability explanation from collections; keep collection-specific duplicate/semantics checklist separate. |
| Reports/READMEs stale relative to pilot-002 | `evaluations/cases/invoice-processing/README.md:5` still says pilot is `runs/pilot-001/`; `evaluations/results/README.md` lists only pilot-001 | Documentation inconsistency; not a skill-content defect, but it undermines evidence traceability until pilot-002 assessment is published. |

Shared-policy duplication (context-acquisition/loading copied into each generated skill) is justified by the repository's standalone-skill portability requirement and is small (~92-150 words per skill). It is not a priority for removal. The DOP template currently omits `context-acquisition`, unlike the other two skills; this is a policy-consistency defect to fix or explain.

## Counterproductive guidance

These are risks and technically relevant tensions, not proven harmful effects. The current corpus includes substantial counterweights, and no treatment overapplication was isolated because the treatment read only the entrypoint.

1. **Wrapper and pipeline proliferation.** `semantic-identity.md:22` recommends dedicated identity types when substitution "introduces unnecessary reasoning" without a threshold, and its examples only show wrappers. `data-transformations.md:99-131` presents a chain of guarantee-typed records (`Invoice -> DiscountedInvoice -> TaxedInvoice -> PayableInvoice`) and `state-transitions.md:69-120` adds state hierarchies and outcome hierarchies. For a linear internal computation or a small mutable aggregate, these can add types and conversion code without observable benefit. The entrypoint's "type count alone does not measure complexity" helps but does not define when to stop.
2. **Anticipatory structure.** `package-structure.md:20` says a project "does not need to be large" before capability organization is justified, and `:38` includes "reasonably foreseeable" capabilities, while `java-architecture/SKILL.template.md:44` says to defer speculative abstractions. The five package layouts escalate from flat to structured capabilities and can make elaboration feel like maturity.
3. **Blanket exhaustiveness.** `algebraic-data-types.md:54` prefers exhaustive pattern matching without catch-all branches. That is appropriate for a genuinely closed business sum, but applying it mechanically to internal evolution points creates churn or awkward defaults; the reference should distinguish domain alternatives from internal dispatch.
4. **Ambiguous API guidance.** `collections.md:9` says to expose the "least restrictive abstraction that preserves the guarantees required by consumers"; this can be read as either "most general contract" or "smallest capability surface". A sentence that can justify exposing a mutable concrete collection is risky in a reference intended to prevent aliasing.
5. **Skill overlap and conflicting defaults.** `data-oriented-java/SKILL.template.md:33` prefers transparent inspectable representations and warns against hiding data behind behavioral abstractions, while `java-architecture` recommends narrowest visibility, avoiding getters, and structural encapsulation (`SKILL.template.md:55-58`; `encapsulation.md:22-26`). The concepts are reconcilable (transparent domain values versus encapsulated implementation details), but simultaneous loading can produce mixed signals unless the corpus states the distinction.
6. **Broad activation with thin coverage.** `java-idioms` describes generics, control flow, pattern matching, equality, functional interfaces, resource management, and standard-library APIs while containing only collections/streams references and no reference routing. This can cause skill activation with no relevant guidance, or make an agent believe missing topics are covered by unread resources.
7. **Generic result/outcome machinery.** `failure-representation.md:155-180` includes a generic `Result<T,E>` example while also warning against generic wrappers. Agents may imitate the concrete code more readily than the caution; the example should be removed or replaced with a short prose criterion.
8. **Examples that undercut guarantees.** `state-transitions.md:26` claims represented states satisfy intrinsic invariants, but the state records at lines 72-89 have no validation. In `pilot-002`, the skill-available implementation's public `Assessment` record plus `acceptDiscount`/`acceptTax`/`acceptApproval` methods permits external construction of an assessment for the same invoice/revision, undermining the provenance guarantee it aimed to add; `InvoiceService.pay` calls the provider before `recordPayment` rejects a confirmed invoice. These are static observations of one unassessed treatment, not proof of causation, but they illustrate why pattern-heavy guidance must be paired with verification obligations.

## Recommended changes

### Repository and workflow changes

1. Fix distribution identity before further work. Make the source directory name equal the declared skill name (`src/data-oriented-java`) and regenerate, or change the composition convention to read the frontmatter name; then regenerate `skills/` so `compose.py --check` passes. Add `java-idioms` only after its entrypoint routes its references and its scope is consistent.
2. Add a `## References` section to `java-idioms/SKILL.template.md` routing `collections.md` and `streams.md`, or inline them if the skill is intended to stay small. Narrow the description to the topics actually covered until more references exist.
3. Include `context-acquisition.md` in the DOP template only if the shared policy is meant to apply to all skills; otherwise document why DOP is exempt. Update `evaluations/README.md` links when pilot-002 assessment is published; do not edit frozen criteria or results as part of skill work.
4. Fix technical inaccuracies in `state-transitions.md` (validate state examples or weaken the guarantee claim), qualify nested state types in examples, and update the JLS source link in `package-structure.md`.

### Reference actions summary

- **KEEP:** `streams.md` (already compact behavior-oriented checklist; minor clarification only).
- **COMPRESS:** all three entrypoints (focus on core principles, routing, and counterweights); `algebraic-data-types`, `constrained-values`, `semantic-identity`, `state-transitions`, `data-transformations`, `failure-representation`, `mutability`, `package-structure`, `encapsulation`, `dependency-direction`, `composition-and-orchestration`, `infrastructure-isolation`, `representation-boundaries`, `collections`.
- **MERGE:** `optionality.md` into `constrained-values.md`; `ownership.md` into `mutability.md`; `capability-boundaries.md` into `package-structure.md`.
- **RESTRUCTURE:** `java-idioms` skill entrypoint (currently unwired, unpublished, and overbroad).
- **EVALUATE:** the claimed behavioral benefit of the skills and of compressed behavior-oriented variants; `java-idioms` independent existence; retention of the larger reference set.
- **REMOVE:** no reference is justified for outright removal on current evidence. Remove duplicated boilerplate (`Complexity accounting`, redundant TOCs/examples) during compression instead.

### Proposed execution priorities

1. **P0 — preserve and interpret pilot-002 evidence.** The frozen acceptance results and comparative report now exist. Keep their 43/44 versus 37/44 adjudicated outcomes and 81.82 versus 63.73 coordinator scores visible, preserve the single-pair limitations, and report critical defects separately. This tests the `data-oriented-java` entrypoint only.
2. **P1 — repair distribution and routes.** Make `skills/` reproducible by `compose.py`, decide the status of `java-idioms`, add its reference routing or remove it from the source tree until complete, and fix stale evaluation index links.
3. **P2 — compress the corpus using the proposed reductions.** Start with DOP entrypoint and the three merges, then `algebraic-data-types`, `data-transformations`, `failure-representation`, `mutability`, and architecture references. Remove repeated complexity-accounting blocks and reduce examples to those demonstrating non-obvious distinctions.
4. **P3 — run targeted paired evaluations before broad adoption.** Use existing pilot infrastructure and a small set of planted-defect/code-review tasks to test the compressed behavior-oriented versions against current references and baseline; decide per reference whether to keep, extend, or remove.
5. **P4 — do not complete the planned skill catalog by default.** Only add missing idiom/architecture/data-modeling topics when a concrete tested failure mode or user need justifies the context cost.

## Representative compressed references

These are proposed revisions, not files modified by this audit. They preserve the intended behavioral contribution while reducing context cost and ambiguity.

### `collections.md` (proposed compressed form)

```markdown
# Collections

Choose collection contracts by semantics first, access patterns second, implementation details last.

## Decision criteria

- Select the contract that expresses required uniqueness, ordering, association, and lookup behavior.
- Prefer structural guarantees over repeating checks in consumers.
- Expose the narrowest contract that preserves the guarantees consumers need; do not expose a mutable concrete implementation or backing view.
- Distinguish validation from normalization: rejecting duplicates or key conflicts is not equivalent to silently discarding or resolving them.
- Distinguish a mutable collection, an unmodifiable view, and an independent snapshot.
- Choose implementations by dominant access patterns, not isolated operation costs.
- Add secondary indexes only when their access benefit justifies the consistency obligations they create.

## Failure modes

- List-by-default where set or map semantics are required; repeated linear search for membership or association.
- Relying on unspecified encounter order.
- Exposing backing collections or aliases as independent values.
- Silently discarding duplicates or resolving conflicting keys.
- Mutating elements in ways that invalidate hashing or ordering assumptions.
- Replacing an implementation without preserving observable semantics.
- Assuming compound operations are atomic.
- Adding a custom collection abstraction without new guarantees.

## Verification obligations

Before introducing, exposing, or replacing a collection, verify:

- Cardinality and duplicate/conflict handling.
- Encounter order and comparison semantics.
- Equality and hashing consistency.
- Null acceptance.
- Structural mutability, element mutability, backing aliasing, and snapshot depth.
- Key-to-value semantic consistency.
- Complexity under expected access patterns.
- Atomicity and thread safety when shared access is required.

Do not replace a collection for theoretical performance or novelty alone.
```

### `streams.md` (proposed tightened form)

```markdown
# Streams

Prefer semantic operations over incidental control flow.

## Decision criteria

- Use streams when the computation is naturally a cohesive transformation, selection, or aggregation.
- Use explicit iteration when evolving state, ordered effects, conditional termination, recovery, or checked failure dominate.
- Choose operations that express intent instead of reconstructing behavior through intermediates.
- Do not replace imperative code unless the pipeline improves semantic clarity or removes meaningful complexity.

## Failure modes

- Materializing collections only to test existence or retrieve one element.
- External mutable accumulators or stateful predicates/interference; relying on intermediate operations for required side effects.
- Silently resolving duplicate keys during collection.
- Parallel execution without establishing reduction correctness and workload suitability.
- Reusing a stream after a terminal operation or assuming laziness guarantees evaluation of side effects.

## Verification obligations

When introducing or modifying a pipeline, verify:

- Empty input behavior.
- Cardinality and duplicate handling.
- Encounter order requirements.
- Null handling and result mutability.
- Evaluation, laziness, termination, and one-shot behavior.
- Preservation of required side effects.
- Resource lifecycle for resource-backed streams.
```

### `constrained-values.md` (hybrid example, including merged optionality)

```markdown
# Constrained Values

## Decision criteria

- Model the valid value space; exclude invalid values structurally when practical.
- Establish intrinsic validity during construction and preserve it through immutable representations.
- Distinguish intrinsic validity (from the value's own data) from contextual validity (from external state or a particular operation).
- Validate contextual constraints only where the required context is available; keep construction independent of databases, services, and mutable state.
- Validate external input at system boundaries and convert it into validated domain values there.
- Do not revalidate guarantees a value representation already establishes.
- Distinguish invalid construction from expected rejection of untrusted external input.
- Require values necessary for a concept; represent binary absence explicitly (Optional) and meaningful absence with distinct alternatives when consumer behavior differs.
- Prefer empty collections to Optional around collections; do not use optional fields to encode mutually exclusive states.
- Prefer the simplest representation that provides the required guarantees.

## Example: intrinsic and contextual validity

```java
record Discount(BigDecimal percentage) {
    Discount {
        Objects.requireNonNull(percentage);
        if (percentage.signum() < 0 ||
            percentage.compareTo(BigDecimal.valueOf(100)) > 0) {
            throw new IllegalArgumentException("Discount must be 0-100");
        }
    }
}
```

A `Discount` is intrinsically valid when constructed; whether a particular customer may receive it is contextual and belongs at the operation that has the customer context. Composite invariants (for example, end not before start) belong to the enclosing representation.

## Complexity accounting

Removed from the reference: redundant examples and generic accounting prose. Retain only trade-offs that change a decision: extra boundaries add types and mapping costs; validation at boundaries adds explicit failure handling but removes repeated downstream checks.
```

### `mutability.md` and `ownership.md` (proposed merge shape)

Merge into one `Mutability and Ownership` reference with: the five stability guarantees (mutable, final reference, unmodifiable view, immutable snapshot, transitive immutable), one sentence each on `List.copyOf` snapshot/null behavior and array clone/accessor/equality pitfalls, the rule that immutable values may be shared while mutable state needs one authority, ownership transfer is not enforced by Java, shared mutable collections do not preserve multi-operation invariants, and component boundaries should expose controlled operations rather than repositories. Drop the three repeated `Invoice` implementations and all complexity-accounting prose. Target ~800-950 estimated tokens total.

## Behavioral hypotheses requiring evaluation

These hypotheses cannot be established by inspection alone.

| ID | Hypothesis | Minimal test and observable signal |
|---|---|---|
| H1 | `data-oriented-java` entrypoint alone changes engineering quality or correctness on a competent agent's work. | Compare pilot-002 baseline and treatment on the frozen 44 scenarios and rubric. Signal: acceptance pass rate, critical defects, contract precision/reasoning locality/complexity scores. The existing treatment read only `SKILL.md`, so it tests the entrypoint, not references. |
| H2 | Current `data-oriented-java` references improve behavior beyond the entrypoint. | Run a treatment that explicitly loads selected references (or compare entrypoint-only vs entrypoint+references) on the same frozen task or targeted review tasks. Signal: scenario outcomes, critical defects, number of loaded references and tokens. |
| H3 | Compressed behavior-oriented/hybrid references preserve the behavioral contribution of long knowledge-oriented references at lower context cost. | Compare current references vs proposed compressed versions on the same tasks, with identical prompts/model/effort/wall time. Signal: non-inferior correctness and rubric scores, lower estimated/measured input tokens, fewer irrelevant abstractions. |
| H4 | Dedicated identity types and guarantee-typed pipelines improve correctness on cross-entity or multi-stage workflows, rather than mainly adding types. | Use a task variant where foreign/old assessments can actually be passed through public APIs (the invoice case's structural exclusion masks ID-type benefit). Signal: prevented cross-entity misuse, code/type count, contract precision, complexity proportionality. |
| H5 | `java-architecture` improves multi-capability boundaries while not inducing speculative structure on small projects. | Run two existing-style tasks: one small single-capability app and one multi-capability workflow with external integration. Compare baseline vs compressed architecture skill. Signal: correct boundaries/cycles, no extra packages/ports/mappers without demonstrated need, rubric complexity score. |
| H6 | `collections.md` and `streams.md` reduce concrete collection/stream defects on review/refactor tasks. | Use a small code-review/refactor task with planted defects (backing-list exposure, duplicate-key silent merge, order dependence, stream stateful predicate, missing resource closure). Compare baseline vs skill. Signal: defect detection/fix rate and verification completeness. |
| H7 | Behavior-oriented checklists outperform prose-heavy Problem/Guarantees references for consistency per token. | Compare current long references vs compressed checklist/hybrid references on matching tasks, measuring both correctness and token/tool cost. Signal: higher or equal behavioral score with lower context; record variance across repeated runs. |
| H8 | Progressive disclosure is actually used and beneficial in the target harness. | Instrument reference reads and compare Essentials-only vs full-reference vs compressed entrypoint on tasks requiring detailed distinctions. Signal: read paths/percentages, correctness, token totals, and whether agents follow the loading policy. |
| H9 | Combining the three skills causes conflicting or redundant guidance rather than additive value. | Run baseline vs all three skills on a mixed domain/architecture/idiom task. Signal: unnecessary abstractions, conflict-resolution quality, token overhead, and rubric scores. |
| H10 | `java-idioms` after routing/narrowing earns independent existence. | Test discovery/activation and behavior on collections/streams tasks after restructuring; compare to baseline and to the same guidance inlined. Signal: reference activation, defect detection, token cost, and whether missing-topic confusion disappears. |

## Proposed evaluation experiments

All experiments below are proposed only; this audit does not execute them without approval.

### Experiment A: Complete and inspect the existing pilot-002 comparison

Reuse `evaluations/cases/invoice-processing/` and its frozen pilot-002 manifest. Let the existing evaluation workflow apply the 44 frozen scenarios to both delivered implementations, compute the rubric, and publish per-condition results and a comparative report. Separately record the treatment's skill loading (only `SKILL.md`) and the static code issues observed in this audit (public forged-assessment path, missing retained discount amount, duplicate provider call after confirmation if confirmed by executable probes). This is the cheapest valid comparison and must not change frozen criteria or rerun only one condition. Decision rule: treat it as exploratory entrypoint evidence only; do not generalize to references or the full catalog.

### Experiment B: Baseline vs current vs compressed `data-oriented-java`

Use the same invoice case or a small set of related domain-modeling cases. Conditions: baseline (no skill), current entrypoint + references as published, compressed entrypoint + compressed behavior-oriented/hybrid references (one merged domain-values reference, compressed algebraic/transformations/failure/state, merged mutability-ownership). Hold model (`gpt-6-luna` if available), reasoning effort, wall-clock limit, tools, seed, and environment fixed. Run multiple repetitions per condition because single-pair variance is large; record acceptance pass rate, critical defects, rubric dimensions, authored production/test nonblank lines, type/API counts as descriptive estimates, token totals, tool calls, and duration. Decision rule: adopt compressed guidance only if it is non-inferior on correctness/rubric with lower context/execution cost; remove a reference if removing it causes no measurable loss across tasks.

### Experiment C: Targeted behavioral probes for individual references

Create minimal code snippets with one planted failure mode per concern and ask for review or implementation without revealing the defect category:

- `mutability`: exposed backing list/array, unmodifiable view treated as snapshot, shallow snapshot with mutable elements.
- `collections`: duplicate keys silently collapsed, encounter-order dependence, mutable element invalidating hash.
- `streams`: stateful predicate, intermediate operation used for required side effect, one-shot stream reuse, resource leak.
- `algebraic-data-types`/`state-transitions`: nullable flag combinations, stale transition result accepted after state change, public construction bypassing provenance.
- `failure-representation`: timeout treated as confirmed failure and retried, technical persistence error translated to unrelated domain rejection.

Compare baseline, current reference, and compressed reference. Measure defect detection/fix rate and verification checklist coverage. These probes are cheap, deterministic, and more likely to isolate the reference's intended behavioral correction than a single large implementation task.

### Experiment D: Architecture proportionality tests

Run one small single-capability task and one multi-capability/integration task. Evaluate baseline vs compressed `java-architecture` vs current full skill. Measure boundary quality, dependency cycles, needless packages/ports/mappers, and the rubric's complexity proportionality score. The hypothesis is not "more architecture is better"; it is whether the skill changes structural decisions only when complexity justifies it and avoids speculative structure on the small task.

### Experiment E: Progressive-disclosure and cost measurement

For any experiment, instrument tool calls that read skill files and record bytes/tokens actually loaded, not just the theoretical size of the skill tree. Compare (1) full-file reference reads, (2) Essentials-only partial reads, and (3) compressed references. Measure correctness, tokens, tool calls, wall time, and whether agents follow `policies/context-loading.md`. This directly tests whether the `Essentials`/`Detailed` split earns its structure in the real harness.

### Experiment F: `java-idioms` restructure validation

After fixing routing/narrowing, test whether `java-idioms` is discovered and whether `collections.md`/`streams.md` are actually read. Compare its behavior contribution against baseline and against inlining both short references into the entrypoint. Include a task involving a listed-but-missing topic (e.g., pattern matching or resource management) to verify that the narrowed description no longer overpromises.

## Prioritized action plan

1. **Snapshot and assess pilot-002 without changing frozen artifacts.** Produce the missing acceptance and rubric results for both delivered conditions; preserve the single-pair limitations and report critical defects separately from scores.
2. **Repair repository integrity.** Align source directory names with frontmatter skill names (or adjust composition to use declared names), regenerate or intentionally publish `java-idioms`, add its reference routing, and ensure `python scripts/compose.py --check`, validation, and tests pass. Update stale evaluation index links separately from frozen evidence.
3. **Apply low-risk compressions first.** Remove repeated `Complexity accounting` sections and redundant/repeated examples, compress entrypoints to core principles + routing + guardrails, and clarify `collections.md:9`. Merge `ownership` into `mutability`, `optionality` into `constrained-values`, and `capability-boundaries` into `package-structure`.
4. **Run targeted evaluations before deciding on the remaining references.** Use the pilot-002 result as exploratory entrypoint evidence plus the planted-defect probes (Experiment C) and small/multi-capability architecture comparison (Experiment D). Keep only references whose compressed form produces a measurable or well-evidenced behavioral gain.
5. **Decide `java-idioms` scope.** Either narrow it to collections/streams and route two short references, or complete the promised topics only if an actual evaluation shows a need. Do not leave a broad description with two unreachable references.
6. **Do not expand the catalog by default.** Treat the catalog as an empirical question; require a concrete failure mode and a proportionate tested intervention before adding more skills or references.

## Limitations and unresolved questions

- **Empirical evidence is limited to one pair.** `pilot-001` is blocked; `pilot-002` has a completed comparison favoring baseline by acceptance (43/44 vs 37/44 adjudicated) and coordinator score (81.82 vs 63.73). This is exploratory evidence, not a causal or general claim.
- **Pilot-002 treatment is not a reference test.** Its visible tool usage reads only `SKILL.md`; no reference loading was observed. Entrypoint activation is not reference use, and static inspection of the treatment cannot isolate the skill's causal effect.
- **Single pair and model variability.** Even after pilot-002 assessment, one baseline and one treatment pair cannot separate stochastic model variation from skill effect. No repeated runs, no counterbalanced order beyond the recorded baseline-then-treatment order, and no blinded qualitative assessment were available. The treatment used roughly 227k input/8.7k output tokens and 180 seconds versus baseline ~112k input/6.2k output tokens and 127 seconds in metadata; this is descriptive only and confounded by task behavior/tool calls (treatment ran an extra `gradle run` and read the skill).
- **Independent reviewers were general subagents, not Luna agents.** No configured exact `gpt-6-luna` implementation agent was exposed in this environment. Review findings were treated as independent input and reconciled against files and direct measurements.
- **Token counts are estimates.** `bytes / 4` is not a measured tokenizer. Actual model tokenization and harness overhead (skill catalog, repeated messages, tool output formatting) will differ. Measured words/lines/bytes are exact.
- **Static code observations and scored outcomes are distinct.** The pilot-002 implementation results are available in its report; additional specific code observations in this audit remain inspection findings unless cited as acceptance failures.
- **Reference loading behavior is unknown in general.** The pilot-002 treatment shows one file-read pattern (`cat SKILL.md`), but other agents/harnesses may load references partially or fully. The value of Essentials/Detailed structure depends on actual read behavior that has not been broadly measured.
- **Domain selection.** The only existing case (invoice processing) strongly cues invariants, outcomes, immutability, and lifecycle modeling. It may favor DOP terminology and cannot establish transfer to CRUD, performance-sensitive, concurrency-heavy, persistence-heavy, or code-review tasks.
- **Technical completeness is not fully audited beyond confirmed findings.** The technical review identified the distribution mismatch, missing `java-idioms` artifact, missing DOP policy inclusion, unvalidated state examples, and a stale JLS citation. Other example snippets are illustrative and not guaranteed to be standalone compilable; a full compile test of every snippet was not performed.
- **Unresolved questions.** Is `java-idioms` intentionally unpublished or a draft? Is Java 21 the intended minimum for all skills (the DOP examples use Java 21 record patterns/switch exhaustiveness, while only `java-idioms` states a version-check obligation)? Should `context-acquisition` apply to DOP too? Which references, if any, are actually selected by agents when functioning normally? These require repository decisions and the experiments above.

## Comparison table

Costs are measured lines/words/bytes with estimated tokens (`bytes / 4`). “Evidence strength” distinguishes static inspection from empirical results. Pilot-002 provides one valid comparison of the data-oriented entrypoint only; no reference-level or architecture/idioms experiment exists.

| Skill | Reference | Current context cost | Expected behavioral value | Evidence strength | Recommendation |
|---|---|---|---|---|---|
| `data-oriented-java` | `SKILL.md` entrypoint | 94 L, 677 w, 5,569 B, ~1,392 tok (incl. policy) | Moderate: coherent DOP position and complexity counterweights; broad triggers; abstract without reference routing. Treatment read this only. | Limited: one pilot-002 pair favors baseline; no causal/general claim | COMPRESS |
| `data-oriented-java` | `semantic-identity.md` | 86 L, 373 w, 3,054 B, ~764 tok | Moderate: distinct-type behavioral correction and provenance distinction; wrapper proliferation risk; baseline used String IDs without demonstrated substitution defect. | Weak: static + baseline code inspection; no empirical test | COMPRESS |
| `data-oriented-java` | `constrained-values.md` | 94 L, 433 w, 3,624 B, ~906 tok | Moderate: intrinsic vs contextual validity and boundary validation; baseline already validates basic invariants. | Weak: static + baseline inspection | COMPRESS |
| `data-oriented-java` | `optionality.md` | 91 L, 431 w, 3,525 B, ~881 tok | Low-moderate: meaningful absence rules are useful; largely existing Java knowledge and overlaps constrained-values/algebraic types. | Weak: static + baseline inspection | MERGE into `constrained-values.md` |
| `data-oriented-java` | `algebraic-data-types.md` | 259 L, 1,075 w, 9,557 B, ~2,389 tok | Moderate-high: product/sum/composition and relational-invariant guidance; high cost and repeated examples. | Weak: static; no reference activation observed | COMPRESS |
| `data-oriented-java` | `state-transitions.md` | 144 L, 569 w, 4,811 B, ~1,203 tok | Moderate: transition signatures, provenance, and stale/current-state caveats; example lacks validation and overlaps outcome modeling. | Weak: static + baseline inspection; confirmed technical issue in example claim | COMPRESS |
| `data-oriented-java` | `data-transformations.md` | 247 L, 1,147 w, 10,367 B, ~2,592 tok | Moderate: revision/context composition and decision/effect separation; largest cost, much overlap and generic prose. | Weak: static + baseline/treatment inspection | COMPRESS |
| `data-oriented-java` | `failure-representation.md` | 189 L, 1,040 w, 8,746 B, ~2,186 tok | Moderate-high on effectful boundaries: unknown vs confirmed, propagation/translation; long and partly duplicated; prompt already cues some outcomes. | Weak: static + baseline/treatment inspection | COMPRESS |
| `data-oriented-java` | `mutability.md` | 201 L, 900 w, 7,374 B, ~1,844 tok | High for correctness-sensitive Java: concrete snapshot, aliasing, array, and equality pitfalls; high cost can be cut. | Weak: static + baseline inspection; baseline already uses `List.copyOf` | COMPRESS (canonical merged ref) |
| `data-oriented-java` | `ownership.md` | 117 L, 544 w, 4,542 B, ~1,136 tok | Low-moderate standalone: authority vs access and transfer caveats are useful; heavily overlaps mutability and encapsulation. | Weak: static + baseline inspection | MERGE into `mutability.md` |
| `java-architecture` | `SKILL.md` entrypoint | 122 L, 775 w, 6,654 B, ~1,664 tok (incl. policies) | Moderate: proportional architecture and strong anti-speculation guardrails; broad; mostly inapplicable to small single-package tasks. | None empirical; static audit only | COMPRESS |
| `java-architecture` | `capability-boundaries.md` | 91 L, 394 w, 3,463 B, ~866 tok | Moderate for multi-capability design; low for small apps; overlaps package-structure. | None empirical; static audit only | MERGE into `package-structure.md` |
| `java-architecture` | `package-structure.md` | 170 L, 716 w, 6,944 B, ~1,736 tok | Moderate: layout/visibility and subpackage rules; five diagrams add cost; anticipatory-structure risk. | None empirical; static audit only; baseline is flat single package | COMPRESS (canonical merged ref) |
| `java-architecture` | `encapsulation.md` | 95 L, 468 w, 3,670 B, ~918 tok | Moderate as review checklist; Java visibility facts are existing knowledge; contract-leakage and no-mandatory-facade rules useful. | None empirical; static audit only | COMPRESS |
| `java-architecture` | `dependency-direction.md` | 114 L, 567 w, 5,109 B, ~1,277 tok | Moderate for multi-module/capability systems; low single-package; cycle-origin and enforcement caveats are distinctive. | None empirical; static audit only | COMPRESS |
| `java-architecture` | `composition-and-orchestration.md` | 84 L, 424 w, 3,769 B, ~942 tok | Moderate for cross-capability workflows; overlaps dependency direction/capability boundaries; low for single capability. | None empirical; static audit only | COMPRESS |
| `java-architecture` | `infrastructure-isolation.md` | 93 L, 394 w, 3,248 B, ~812 tok | Moderate: concrete-encapsulation suffices and ports need justified guarantees; baseline already used a task-required payment boundary. | None empirical; static audit only; baseline inspection | COMPRESS |
| `java-architecture` | `representation-boundaries.md` | 146 L, 566 w, 5,075 B, ~1,269 tok | Moderate-high in layered apps; low in single-process task; long examples can be reduced; over-mapping risk mitigated. | None empirical; static audit only | COMPRESS |
| `java-idioms` | `SKILL.md` entrypoint | Source 70 L, 420 w, 3,450 B, ~862 tok; composed ~92 L, 623 w, 4,891 B, ~1,223 tok; not generated | Low-moderate as usable skill: good generic principles and compatibility guardrails, but unreachable references, overbroad description, missing distribution. | None empirical; static audit only; absent from `skills/` | RESTRUCTURE |
| `java-idioms` | `collections.md` | 43 L, 283 w, 2,250 B, ~562 tok | Moderate: compact behavior-oriented checklist for collection semantics/aliasing; mostly existing facts, ambiguity at line 9. | None empirical; static audit only; not routed/distributed | COMPRESS |
| `java-idioms` | `streams.md` | 34 L, 190 w, 1,475 B, ~369 tok | Moderate: compact, proportionate pipeline checklist; standard knowledge but low cost and useful verification points. | None empirical; static audit only; not routed/distributed | KEEP |
