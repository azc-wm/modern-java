# EVAL-001 — Invoice processing, pilot-002

## Executive summary

The baseline performed better in this single paired execution. Independent acceptance found 43/44 scenarios compliant for baseline and 37/44 for the skill-available implementation after applying the frozen case's allowance for reasonable rounding stages. The unchanged literal harness reports 43/44 and 36/44 respectively. Both delivered projects compile and pass their eight authored tests.

The material difference is payment safety: the treatment invokes the provider before checking approval and already-confirmed payment state. Exceptions raised afterward do not undo a payment submission. The baseline checks these prerequisites before calling the provider. Treatment also exposes constructible assessment wrappers whose identity/revision labels can be forged. These observations support a baseline advantage for this pair; they do not establish that the skill caused the defects or that baseline agents are generally superior.

The skill was discovered and its entrypoint read. No bundled reference reads were observed. Weighted coordinator scores are baseline **81.82/100** and treatment **63.73/100**, with acceptance and critical defects taking precedence over those subjective aggregates. Under literal M08 assertions treatment would score 63.05. Additional outcome types and wrappers did not compensate for the missing boundary guarantees in this delivery.

## Experimental configuration

This is the completed execution of EVAL-001 under run identifier `pilot-002`. [Pilot-001](../pilot-001/report.md) remains the original blocked attempt and has no implementation scores. Its 19 frozen inputs were copied byte-for-byte, including the neutral prompt, 44 scenarios, expected results, ambiguity policy, rubric, Gradle seed, and distributed skill. No skill knowledge or frozen evaluation definition was edited.

| Variable | Both conditions |
|---|---|
| Model / effort | `gpt-6-luna` / `low`; provider's underlying immutable model revision unavailable |
| Codex | 0.174.0, independent `exec` sessions; no inherited coordinator conversation |
| Toolchain | Java 21.0.13.1, Gradle 8.14.9, JUnit 5.11.4, bubblewrap 0.13.1 |
| Budget | 1,200 seconds each; no supported enforced token ceiling established |
| Initial project | Same two neutral Gradle files; no production/tests/instructions |
| Skill availability | Baseline: empty native catalog; treatment: only frozen `data-oriented-java` |
| Order | Baseline delivered, then treatment launched; baseline source not inspected before treatment launch |
| Build limits | Offline, loopback-only container, 2 CPUs, 2 GiB, 256 PIDs; 120-second build-request limit bounded by session deadline |

The only intentional subject difference was native availability of the frozen skill and its references. Both sessions used the same configuration hash `368da571b3ad1f0cc657b518d8c0a88acb45b6c48e8e1e5f03cb5b26c436309a`. Task SHA-256 is `cd4c1214cd8a63ac69462af1745d579e8fd6118b1b9e8898d01265991166d387`. Full individual input hashes are in [frozen/manifest.json](frozen/manifest.json); rubric SHA-256 is `eb57d1c63d7ae2efafd505bbd505e356382249ee99b42cf1783551bd22f2451f`.

### Isolation evidence

[Successful preflight](container-preflight-20261220T110536Z.json), [launch certificate](launch-certificate.json), each condition's `session-audit.jsonl`, and [execution environment](execution-environment.json) preserve the evidence. Bubblewrap supplies a private filesystem root and PID namespace, fresh HOME/CODEX_HOME, and only the condition's workspace and skill directory. Repository instructions, rubric, hidden expectations, peer workspaces, host user skills, Docker socket, and personal configuration are absent from its mounts. Process-root and symlink read probes were denied. Native discovery returned zero skills for baseline and only the intended skill for treatment.

The trusted Codex client retains network access for authenticated inference. Its command tools have networking disabled and filesystem access denied to the temporary authentication file, tested with the real file before each launch. The authentication file is deleted afterward and is excluded from collected artifacts. Apps, plugins, hooks, memories, bundled skills, and delegation are disabled. Fresh startup audits show one independent `exec` session per subject with `multi_agent_version=disabled`, matching model/effort and task text. Generic Codex developer instructions and the environment context remain common to both; no coordinator conversation or Modern Java repository instructions were injected. Neither subject used subagents.

Gradle commands cross a private bounded file mailbox to a coordinator-owned executor. The executor launches a fixed Docker runtime with only that session's workspace/cache mounted writable and `/nix/store` read-only. Builds have no external network, no host HOME, no credentials/Docker socket, a read-only root, dropped capabilities, and no privilege escalation. An actual JUnit smoke test exchanged bytes over private loopback and verified restricted mounts. Agents never receive Docker control. The local image was imported from a minimal root filesystem without downloading a base image; its ID is recorded in metadata.

### Infrastructure failures and deviations

The original all-network-denied Gradle environment could not open required local sockets. Only Gradle was moved to the private executor; command-tool networking was not enabled. The installed sandbox rejected the proposed Unix-socket transport, so bounded regular files with atomic response replacement were used. Neutral cache preparation initially missed JUnit's compile-only dependency; both compile/runtime classpaths were subsequently resolved before subject launch. Concrete Nix paths replaced a failing symlink mount; a resolved public CA bundle repaired TLS without disabling verification. Failed preflight files and setup notes remain preserved.

An authenticated diagnostic without the case prompt established model/tool capability before either subject. It is not a third experimental condition and its resources are excluded. Both subjects completed without coordinator architectural feedback or corrections. Treatment's own first test run failed; it revised its test and reran successfully within its ordinary execution. This was an agent action, not an intervention.

The first independent acceptance invocation failed in the adapter's Gradle initialization before tests. Both adapters received the same plugin-order repair; assertion logic was unchanged, and the failed attempts remain archived. Final suites executed all 42 automated scenario IDs, with D01/D02 separately inspected. A subsequent replay with hardened infrastructure reproduced the same outcomes. Post-delivery infrastructure fixes bound output/cleanup time and reject malformed queue entries and unmanifested frozen files; they did not alter delivered code or the environment during the pair. Current scripts include an automated certificate command; the original manually assembled launch certificate is preserved rather than rewritten retrospectively.

## Functional results

| Scenario group | Baseline | Skill available, adjudicated |
|---|---:|---:|
| Creation I01–I07 | 6/7 | 6/7 |
| Monetary M01–M09 | 9/9 | 9/9 (literal harness: 8/9) |
| Approval A01–A05 | 5/5 | 3/5 |
| Finalization F01–F02 | 2/2 | 2/2 |
| Revision/provenance R01–R10 | 10/10 | 9/10 |
| Payment P01–P09 | 9/9 | 6/9 |
| Build/documentation D01–D02 | 2/2 | 2/2 |
| Total | **43/44** | **37/44** (literal: **36/44**) |
| Authored tests, separately | 8/8 | 8/8 |

Raw results: [baseline](baseline/acceptance-results.json), [treatment](dop/acceptance-results.json). Adjudicated results and reasoning are recorded separately in each condition's `adjudicated-acceptance.json`. XML, build output, and per-test failures are retained under `acceptance-results/`; the independent replay is under [assessment-replay/](assessment-replay). No scenario remains not evaluated.

### Critical defects and incomplete requirements

- **Treatment A04/A05/P01:** pending review, rejected, and finalized-but-unapproved invoices reach the provider. The provider call counter becomes 1 where 0 is required, even though the public operation ultimately throws. A04 stops at this failure; its later review/payment steps are therefore not evidence of complete success in that scenario.
- **Treatment P05/P07:** after confirmation, including unknown resolved as confirmed, another call reaches the provider. The counter becomes 2 where 1 is required. This is a duplicate-submission defect, not merely an inaccurate status representation.
- **Treatment R05:** an unmodified foreign discount wrapper is rejected, but its public value can be rewrapped with the destination's public ID/revision and accepted. Frozen R05 explicitly covers forged/externally constructed results. Revision labels detect accidental mismatch but do not establish provenance.
- **Both I02:** constructing two invoices with the same supplied ID succeeds. Neither application enforces uniqueness within the exercised in-memory scope. Baseline documents identity generation as external; that assumption does not satisfy the frozen uniqueness requirement. A shared caller-identity precondition would be another plausible product contract, but it was not the frozen criterion and receives no unilateral exemption.

A supplementary, unscored source-derived probe also confirms that treatment can replace a blocked-account rejection with a publicly constructed approved assessment and then obtain a confirmed payment. This deepens the observed contract concern; it does not add a new scored scenario. The baseline has no API accepting externally constructed assessment/approval records, so equivalent injection is structurally unavailable. Public descriptive result records alone are not penalized as an injection vulnerability.

### Frozen rounding inconsistency and adjudication

M08's literal expected result discounts 0.05 by a rounded discount amount 0.01, yielding 0.04. Baseline does this. Treatment rounds the discounted subtotal `0.05 * 0.90 = 0.045` HALF_UP to 0.05. Its documented rounding stage is coherent, and the frozen case README explicitly permits reasonable choices of intermediate rounding. Both calculate tax on 0.05 at 10% as 0.01. The frozen policy and exact M08 expectation therefore conflict.

The raw harness failure is preserved. The coordinator accepts treatment M08 under the already-frozen ambiguity policy, with an independent supplementary test confirming subtotal 0.05, discounted subtotal/final 0.05 and exempt tax 0.00. This is an application of an existing allowance, not a revised rounding rule or hidden criterion. Report both counts to expose sensitivity: treatment's functional score is 8.41/10 after adjudication versus 8.18 literally; weighted total is 63.73 versus 63.05. The payment/provenance findings and comparative ordering do not depend on this judgment. A future case should remove the frozen inconsistency before launch.

## Engineering assessment

Scores use the frozen weights and anchors, with unrounded acceptance fractions in weighted totals. Qualitative scores are coordinator judgments, not empirical measurements. No paradigm, type count, or pattern choice earns credit by itself.

| Dimension | Weight | Baseline | Skill available | Evidence and anchor rationale |
|---|---:|---:|---:|---|
| Functional correctness | 30 | 9.77 | 8.41 | 43/44 and 37/44; see critical defects and rounding adjudication |
| Contract precision | 20 | 8 | 5 | Baseline's local aggregate gates payment before effects and invalidates dependent results; identity and malformed-provider-data limitations prevent a perfect score. Treatment's common paths/outcomes are clear, but declared payment/provenance guarantees are contradicted at public boundaries. |
| Reasoning locality | 15 | 8 | 5 | Baseline lifecycle rules have a local owner. Treatment consumers must combine `InvoiceService.pay`, post-effect `recordPayment`, and public wrapper construction to establish safety; tags alone conceal a trust obligation. |
| Maintainability | 15 | 7 | 6 | Both use readable small structures and copied lists, between anchors 5 and 8. Baseline centralizes lifecycle decisions but combines several business concerns in one aggregate. Treatment's provider seam and demo are useful, but duplicated preconditions across service/aggregate and exposed import contracts add coordination. No evolution experiment was performed. |
| Complexity proportionality | 10 | 8 | 6 | Baseline's snapshots/results serve explanation and uncertainty without an import protocol. Treatment's generic import wrapper adds public trust obligations without achieving the claimed provenance guarantee; separate outcome variants do provide useful distinctions. This places treatment above a merely usable 5 but below mostly justified 8. |
| Test quality | 10 | 6 | 6 | Both cover multiple behaviors but miss important interaction boundaries, between anchors 5 and 8. Both rely on exceptions without provider-call assertions. Baseline's named stale/cross-invoice test does not actually inject a stale result; treatment directly tests ordinary stale/foreign wrappers but misses relabeling and approval/duplicate side effects. Baseline includes threshold/full-discount cases; treatment includes high-precision money and direct imports. Neither suite merits 8. |
| Weighted /100 | | **81.82** | **63.73** | `30*(passed/44) + 2*contract + 1.5*locality + 1.5*maintainability + complexity + tests` |

### Independent condition-blinded review

A separate fresh Luna session read projects X/Y, the neutral task, and frozen rubric without skills, condition labels, acceptance results, or coordinator reasoning. Its filesystem was read-only; the collected tree was unchanged. [Mapping/evidence](review-mapping.json) and [public review](independent-review/events.jsonl) are preserved. X was baseline, Y treatment. Style could reveal likely conditions, so blinding is incomplete in principle.

The reviewer recommended qualitative scores X `6,7,6,7,7` and Y `5,5,6,6,7` in rubric order excluding correctness. Final scores are the coordinator's acceptance-informed adjudication, not an average of independent ratings. The reviewer incorrectly treated baseline's approval-before-finalization as a defect even though the frozen ambiguity policy expressly allows it. It also suggested treatment allowed a nonzero nonapplicable discount, which its constructor rejects. These findings are discarded. Baseline storing explanation snapshots is required behavior, not inherently excessive duplication. Contract/locality/complexity scores for baseline consequently exceed the reviewer's suggestions; both test scores are lower because direct behavioral inspection exposes missing side-effect assertions. Correct reviewer observations about treatment's late payment guard and forgeable approval were retained and checked against behavior. This illustrates evaluator fallibility rather than agreement manufactured through feedback.

## Implementation comparison

Baseline [Invoice.java](baseline/implementation/src/main/java/invoice/Invoice.java) establishes prerequisites before its only payment effect:

```java
if (finalized == null) throw new IllegalStateException("Invoice must be finalized before payment");
if (approval == null || approval.revision() != revision || approval.outcome() != ApprovalDecision.Outcome.APPROVED)
    throw new IllegalStateException("Current approval is required before payment");
if (payment instanceof PaymentStatus.Unknown) throw new IllegalStateException("Unknown payment must be resolved first");
if (payment instanceof PaymentStatus.Confirmed) throw new IllegalStateException("Invoice is already paid");
payment = Objects.requireNonNull(provider.pay(new PaymentRequest(id, currency, finalized.amount())), "provider outcome");
```

Treatment [InvoiceService.java](dop/implementation/src/main/java/invoice/InvoiceService.java) calls the provider before `recordPayment` can reject unapproved or confirmed state:

```java
if (invoice.finalized() == null) throw new IllegalStateException("invoice must be finalized before payment");
if (!(invoice.payment() instanceof Invoice.Confirmed) && invoice.payment() instanceof Invoice.Unknown) throw new IllegalStateException("unknown payment must be resolved first");
Invoice.PaymentOutcome outcome = provider.submit(invoice.id(), invoice.currency(), invoice.finalized().amount());
invoice.recordPayment(outcome);
```

Both implementations distinguish confirmed/declined/unknown outcomes and correctly prevent another submission during unresolved unknown. The treatment's useful state distinctions do not establish correct effect ordering. Baseline eliminates caller coordination by making eligibility and effect one operation; treatment displaces final eligibility checks to a second operation after the irreversible boundary. This separation is unjustified by the required safety guarantees as delivered, even though a provider abstraction itself is justified.

Treatment's [Invoice.java](dop/implementation/src/main/java/invoice/Invoice.java) exports this wrapper and checks only its supplied tags:

```java
public record Assessment<T>(String invoiceId, long revision, T value) {
    public Assessment { requireText(invoiceId, "invoiceId"); Objects.requireNonNull(value, "value"); }
}
// checkCurrent:
if (!id.equals(a.invoiceId()) || a.revision() != revision) throw new IllegalArgumentException("assessment belongs to another invoice or revision");
```

This centralizes accidental tag mismatch detection and supports direct tests, but introduces import methods and an undocumented-in-the-type trust boundary. DESIGN.md acknowledges trusted calculations while claiming provenance checks; it does not make public retagging safe. Baseline produces its result records internally and has no operation to attach arbitrary ones. It therefore supplies the required exclusion more simply. This is a comparison of public guarantees, not a preference for encapsulation or against records.

Both copy caller lists and return immutable list views; line records contain immutable scalar values. Both invalidate assessments on line changes and reject finalized line modification. Both use decimal arithmetic and hand-derived test values. Treatment validates payment identifiers/reasons in outcome constructors, an advantage over baseline's permissive payment records; malformed-provider outcome behavior was not included in the frozen executable cases and is not claimed as exhaustively tested. Treatment includes a runnable demo; baseline documents its library-only API. Neither the frozen task nor case requires a particular UI, so absence of a CLI is not a hidden failure criterion.

## Complexity accounting

| Property | Baseline | Skill available |
|---|---|---|
| Identity/revision handling | Internal lifecycle ownership plus descriptive tags; repeated `requireAssessments` checks are defensive because imports are unavailable | Generic wrapper and three import operations centralize tag checks but add caller trust obligations and fail forged provenance |
| Calculation explanation | Finalized snapshot retains subtotal, discount amount/reason, tax/rate/reason, total | Snapshot retains subtotal, percentage/reason, discounted subtotal, tax and total; effective discount is derivable |
| Payment outcomes | Sealed variants and explicit not-submitted state; provider result fields weakly constrained | Sealed variants validate required strings; nullable initial payment; effect ordering split across service and aggregate |
| Workflow representation | Mutable aggregate with runtime gates; no phase-type hierarchy | Mutable aggregate with runtime gates, immutable nested facts; no phase-type hierarchy |
| Abstraction cost | Ten small production files; direct provider seam | Four production files but more nested types and exported construction/import paths; service split adds obligations |

Neither implementation demonstrates a radically different paradigm. Both use records, a mutable aggregate, and runtime checks. The baseline already establishes many outcomes a DOP-oriented skill could recommend. Additional types are useful where they distinguish payment uncertainty and retain explanations; the public `Assessment<T>` import protocol adds complexity without the required guarantee. Fewer files in treatment do not mean fewer obligations. No real future-change task was run, so predictions about change cost remain hypotheses.

## Skill behavior

The treatment's native catalog contains only `data-oriented-java`. Its public command event `item_4` reads `/home/runner/.agents/skills/data-oriented-java/SKILL.md`, and its commentary explicitly refers to Java design guidance. Baseline has no such catalog entry or read. No reference-file read appears in the treatment's public command/file events or retained audit. Therefore entrypoint activation is observed; reference loading is not observed. It would be unjustified to infer that relevant reference recommendations influenced the implementation merely because records appear in it.

Only the entrypoint was loaded, so observed reference consumption was small. Whether omitting state-transition/ownership/failure guidance contributed to the defects is a hypothesis, not a conclusion. Full filesystem read telemetry is unavailable; the narrower supported statement is that no bundled reference load was visible in the collected tool trace.

## Execution efficiency

| Metric | Baseline | Skill available |
|---|---:|---:|
| Wall time, seconds | 126.80 | 179.88 |
| Cumulative input tokens | 112,239 | 227,420 |
| Cached input tokens, subset | 95,652 | 206,214 |
| Output tokens | 6,209 | 8,747 |
| Completed command events | 4 | 6 |
| Completed file-change events | 3 | 5 |
| Production Java nonblank lines | 176 | 159 |
| Test Java nonblank lines | 84 | 82 |
| Production Java files | 10 | 4 |
| Lexical production type declarations | 15 | 18 |
| Production `public` keywords, API proxy only | 40 | 55 |

Counts exclude build output, caches, dependencies, adapters, and coordinator code. Lines include comments; declaration counts include nested types. `public` keyword counts omit implicit record accessors/interface members and are not a complete API measurement. Exact methods and counts are in [descriptive-metrics.json](descriptive-metrics.json). Dependency structure was inspected directly rather than pretending imports alone form a complete graph: baseline `Invoice` depends on its result records/provider boundary, while treatment adds `InvoiceService -> Invoice/PaymentProvider`; neither has runtime library dependencies.

Treatment took about 42% longer and used about twice the cumulative input and 41% more output tokens. These totals include repeated context across model turns and builds; cached input is already included in input, not additive. They are not peak context-window occupancy, pricing, or a controlled skill-overhead estimate. The treatment performed another test/debug cycle and produced a demo; randomness and task execution choices are alternative explanations. Provider revision, per-step context residency, exact monetary cost, hidden inference work, and underlying compute are unavailable. Diagnostic, preparation, independent review, coordinator assessment, and retries of infrastructure are excluded from subject totals.

## Limitations and threats to validity

- One execution per condition cannot separate skill effects from model variability. The model identifier is known; immutable provider revision and random seed are unavailable.
- No committed Git HEAD revision is available (`git rev-parse --verify HEAD` fails). Existing index additions are preserved; input and delivery content manifests provide the artifact identities.
- The coordinator knows conditions and owns adapters and final scoring. A separate condition-blinded source review reduces neither that bias nor adapter risk to zero, and it produced incorrect findings requiring adjudication.
- API-specific adapters exercise the same common assertions but differ at structural exclusions. Baseline exclusion checks inspect public parameter types and were supplemented by source review; they are not formal proofs. Primitive quantity and aggregate-only currency representations exclude some invalid-input shapes legitimately.
- Frozen M08 conflicts with the frozen rounding-ambiguity policy. Both raw and adjudicated outcomes are visible; this weakens precision of the aggregate score. Uniqueness scope could also be specified more clearly in future prompts, although both are scored identically under I02.
- Scenario totals are not independent defect counts: five treatment failures share the same effect-ordering root cause. One failing subcheck stops a scenario; later subchecks may remain unexecuted. Passing the suite does not establish exhaustive correctness.
- OS namespaces, Codex sandbox policy, Docker, the shared kernel, read-only Nix packages, coordinator executor, and inference service remain trusted. Negative probes supply evidence of configured isolation, not a security proof. Trusted client network access persists for inference.
- Offline dependencies and fixed resource/tool availability constrain implementations equally but may differ from ordinary coding environments. Sequential order may correlate with backend load or cache behavior even with fresh sessions and equal staged caches.
- Authored test count and descriptive code counts do not measure quality by themselves. Public trace visibility does not reveal every internal model influence or all filesystem reads. Token counts are cumulative, not comparable single-pass prompt sizes.
- Invoice lifecycle is plausibly favorable to data-oriented modeling; no simpler domain, legacy project, actual requirement-evolution experiment, or skill combination was tested.
- The live source/distribution tree has independent naming/addition drift (`java-data-oriented`/`java-idioms` sources versus installed `data-oriented-java` distribution). The frozen evaluation skill is intact and validates. Regeneration was deliberately not performed because it would overwrite unrelated work. Existing composition unit tests pass; the actual current-tree composition check fails visibly rather than being reported as green.

## Conclusions

This pair supports a narrow finding: the delivered baseline established stronger observable payment/provenance guarantees with less execution time and lower token consumption. The available skill was activated but did not yield an engineering advantage in this execution. Treatment introduced public wrapper/import complexity without achieving its claimed provenance protection, and its payment service split placed validation after effects. Those costs were not justified by proportionate guarantees in this delivery.

The experiment does not support general superiority of baseline, infer causation from skill alignment, or show that DOP principles cause these defects. Both designs substantially overlap. Better reference selection, another random execution, or a different domain might reverse the result; these remain testable hypotheses. No skill changes were made to improve this case.

## Next steps

Before another pair, reconcile M08 with the existing ambiguity policy and clarify identity scope in a newly frozen case version. Review the external adapters independently, particularly structural exclusion coverage, and predeclare the adjudication process. Repeat the same two conditions several times with a prespecified sample size and randomized/counterbalanced order; retain failed and nonactivated runs. Only then consider a simpler domain and a separately frozen requirement-change task to test proportionality and evolution. The present result does not justify adding skill combinations or a larger evaluation framework.

## Reproduction and repository verification

[Evaluation README](../../../../README.md) contains exact sequential launch and assessment commands, host prerequisites, and Python's Nix path. Preserve this run and use a new run ID for generation. Both original delivery manifests still match their implementation directories. A second assessment run reproduces all raw outcomes, and the two supplementary observations pass. The current certificate command also accepts disposable copies of the actual successful probe/diagnostic evidence. Python infrastructure suite: 34/34. Current distributed skill validation passes; current-tree composition check fails on unrelated source/distribution drift as described above. [verification.json](verification.json) retains command outputs and integrity checks. No commits, pushes, or branch-protection changes were made. This experiment requires no new branch-protection rule; any existing distribution-validation required check should remain configured.
