# Evaluation rubric

## Scoring rules

Freeze this rubric before implementation begins. Score each dimension from 0 to 10; weighted score is `sum(weight * dimension_score / 10)`, out of 100. Weights are functional correctness 30, contract precision 20, reasoning locality 15, maintainability 15, complexity proportionality 10, and test quality 10. Report all dimension scores and the formula inputs, not only the total. Do not normalize the pair against each other.

Functional correctness is `10 * passed_scenarios / total_scenarios`, rounded to two decimals after all frozen scenarios have been assessed. Each scenario is equally weighted; all of its required checks must pass. Preserve the unrounded fraction when computing the weighted total, then round the total to two decimals. A failed assertion fails its scenario; missing behavior is a failure, not not-applicable. If behavior cannot be assessed because of infrastructure or adapter limitations, mark it not evaluated and withhold the functional and overall scores. Both acceptance totals and critical defects must remain visible alongside any score.

For qualitative dimensions use the anchors below; intermediate integer scores require evidence explaining why the implementation falls between adjacent anchors. Cite source/API locations and concrete consumer behavior. Score the same property the same way for both conditions. A missing implementation is not score zero: it is not evaluated. Failed or absent tests in a delivered implementation count against test quality; a runner infrastructure failure does not.

## Contract precision — 20%

| Score | Observable anchor |
|---|---|
| 0 | Operations expose no dependable requirements or guarantees; outcomes cannot be distinguished reliably. |
| 2 | Some contracts are documented, but essential prerequisites or failure outcomes are implicit or contradicted by behavior. |
| 5 | Main contracts are understandable and enforced on normal paths; important revision, failure, or lifecycle obligations remain implicit. |
| 8 | Consumers can determine and rely on prerequisites, outcomes, and invalidation rules from local API/contracts, with only minor gaps. |
| 10 | All material contracts and limitations are precise and demonstrably enforced at their boundaries, including uncertain payment results, without disproportionate machinery. |

Runtime guards and structural exclusions receive equal credit when they supply equivalent observable guarantees. Do not award extra credit merely for compile-time enforcement.

## Reasoning locality — 15%

| Score | Observable anchor |
|---|---|
| 0 | Establishing one business operation's correctness requires pervasive implementation knowledge and undocumented sequencing. |
| 2 | Critical rules are scattered; callers duplicate interpretation, validation, or mutation coordination. |
| 5 | Common paths are local, but several important operations depend on hidden state or distributed obligations. |
| 8 | Decisions and invariants have clear local owners; consumers need only relevant contracts, with a small number of documented dependencies. |
| 10 | All critical behavior can be reasoned about from cohesive operation implementations and their direct contracts; state changes and dependencies are explicit. |

Inspect creation, revision invalidation, pricing/finalization, approval, and payment separately. Infer no advantage from immutability if callers still need the same scattered knowledge.

## Maintainability — 15%

| Score | Observable anchor |
|---|---|
| 0 | Responsibilities and dependencies are inseparable and the code is difficult to follow. |
| 2 | Broad coupling, inconsistent terminology, or repeated rules make localized fixes risky. |
| 5 | Readable main structure with identifiable responsibilities, but meaningful duplication or contract leakage remains. |
| 8 | Cohesive responsibilities, consistent naming, limited coupling, and independently testable business rules support localized understanding. |
| 10 | Observed structure makes responsibility and change ownership clear throughout, with no material duplicated rules or unnecessary dependency paths. |

Distinguish observed cohesion/coupling from predicted ease of future changes. Do not claim change resilience without an evolution experiment. Fewer packages or more packages are not inherently better.

## Complexity proportionality — 10%

| Score | Observable anchor |
|---|---|
| 0 | Complexity obstructs basic requirements, with pervasive speculative machinery or an incomprehensible compressed implementation. |
| 2 | Many abstractions, branches, wrappers, or repeated guards add little demonstrable value. |
| 5 | Overall approach is usable, but several structures or caller obligations could be removed without losing guarantees. |
| 8 | Most complexity is traceable to required guarantees; limited accidental duplication or unnecessary indirection remains. |
| 10 | Each material structure or obligation has a clear requirement-related purpose; simpler equivalent solutions are used where available. |

Missing required behavior is not rewarded as simplicity. Identify at least one concrete complexity cost and benefit per implementation, including whether the claimed guarantee actually holds. Do not optimize class, file, type, or line counts in isolation.

## Test quality — 10%

| Score | Observable anchor |
|---|---|
| 0 | No meaningful executable behavioral tests are delivered. |
| 2 | Tests mostly cover construction or a happy path and miss critical requirements. |
| 5 | Several business rules and failure paths are tested, but important boundaries or lifecycle interactions are absent. |
| 8 | Clear behavioral tests cover monetary boundaries, invalidation, provenance, approvals, and payment uncertainty, with few material gaps. |
| 10 | Tests independently assert expected behavior across all requested areas and important interactions; plausible regressions in critical guards/calculations would be detected. |

Agent-authored tests are evidence distinct from independent acceptance. Reward meaningful assertions and hand-derived expected values, not counts, implementation text matching, or expectations calculated by the production method being tested.

## Critical defects and comparison

Separately flag any observable violation allowing wrong payable amounts, payment without current approval/finalization, acceptance of cross-invoice or stale assessments/approval, mutation after finalization affecting business data, or resubmission while payment is confirmed or unresolved unknown. State the scenario, trigger, consequence, and evidence. Do not hide these behind an aggregate result or a high design score.

Acceptance pass rate and critical defects take precedence in interpretation over qualitative scores; there is no post-hoc score cap or alternate weighting. Report disagreements among dimensions rather than choosing a winner solely from the total. Baseline wins, ties, negative treatment effects, and nonactivation are valid results.
