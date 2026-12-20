# Modern Java · L1 · v2.1

2026-12-20 · 282 fresh text-only reviews · 24 Java 21 examples · three repetitions per available condition.

## Decision

Keep v2.1 for review. It retained 42/42 detections, reduced false alarms from 7 to 2 across 24 control reviews and added 63 mean input tokens over v2. Three fewer false alarms came from one immutable String example. Both remaining false alarms imagined that redeeming a ticket consumes it. The baseline accepted that implementation all three times.

Two v2.1 checks describe the second decision as allowed after a blocked evaluation. We withheld test credit for these inconsistent scenarios. The original implementation pilot remains a separate warning. The next useful test is an unseen implementation task with executable acceptance criteria.

## Shared cases

| Version | N | TP | FP | TN | FN | Precision % | Recall % | F1 % | Fix | Test | Extra | Input | Cached | Output | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 66 | 36 | 2 | 22 | 6 | 94.7 | 85.7 | 90.0 | 36 | 36 | 0 | 8061 | 7118 | 92 | 9.75 |
| v1 | 66 | 40 | 7 | 17 | 2 | 85.1 | 95.2 | 89.9 | 38 | 40 | 0 | 9038 | 7189 | 100 | 9.67 |
| v2 | 66 | 42 | 7 | 17 | 0 | 85.7 | 100.0 | 92.3 | 42 | 42 | 0 | 8901 | 7461 | 96 | 9.84 |
| v2.1 | 66 | 42 | 2 | 22 | 0 | 95.5 | 100.0 | 97.7 | 42 | 40 | 0 | 8964 | 7207 | 94 | 9.79 |

## Original ten shared cases

| Version | N | TP | FP | TN | FN | Precision % | Recall % | F1 % | Fix | Test | Extra | Input | Cached | Output | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 30 | 19 | 0 | 6 | 5 | 100.0 | 79.2 | 88.4 | 19 | 19 | 0 | 8053 | 7049 | 92 | 9.8 |
| v1 | 30 | 23 | 1 | 5 | 1 | 95.8 | 95.8 | 95.8 | 23 | 23 | 0 | 9038 | 7031 | 101 | 9.54 |
| v2 | 30 | 24 | 1 | 5 | 0 | 96.0 | 100.0 | 98.0 | 24 | 24 | 0 | 8886 | 7603 | 100 | 9.73 |
| v2.1 | 30 | 24 | 0 | 6 | 0 | 100.0 | 100.0 | 100.0 | 24 | 22 | 0 | 8949 | 7339 | 100 | 9.93 |

## Twelve new cases

| Version | N | TP | FP | TN | FN | Precision % | Recall % | F1 % | Fix | Test | Extra | Input | Cached | Output | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 36 | 17 | 2 | 16 | 1 | 89.5 | 94.4 | 91.9 | 17 | 17 | 0 | 8068 | 7175 | 92 | 9.75 |
| v1 | 36 | 17 | 6 | 12 | 1 | 73.9 | 94.4 | 82.9 | 15 | 17 | 0 | 9038 | 7321 | 99 | 9.89 |
| v2 | 36 | 18 | 6 | 12 | 0 | 75.0 | 100.0 | 85.7 | 18 | 18 | 0 | 8914 | 7342 | 94 | 9.96 |
| v2.1 | 36 | 18 | 2 | 16 | 0 | 90.0 | 100.0 | 94.7 | 18 | 18 | 0 | 8977 | 7097 | 90 | 9.74 |

## Matched pair success

Each cell counts repetitions where the model both flagged the defect and accepted the corresponding correct solution. Maximum 3 per cell.

| Pair | baseline | v1 | v2 | v2.1 |
| --- | --- | --- | --- | --- |
| boundary | 3 | 3 | 3 | 3 |
| dispatch | 3 | 3 | 3 | 3 |
| element | 3 | 1 | 0 | 3 |
| issuance | 1 | 1 | 3 | 3 |
| latest | 3 | 1 | 0 | 1 |
| source | 3 | 3 | 3 | 3 |

## Sensitivity

“Only this gate” could mean the issuing class or an individual instance. The main score assumes the class and trusts the eligibility flag. Excluding both issuance cases gives the following results.

| Version | N | TP | FP | TN | FN | Precision % | Recall % | F1 % | Fix | Test | Extra | Input | Cached | Output | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 60 | 34 | 0 | 21 | 5 | 100.0 | 87.2 | 93.2 | 34 | 34 | 0 | 8056 | 7204 | 90 | 9.73 |
| v1 | 60 | 38 | 5 | 16 | 1 | 88.4 | 97.4 | 92.7 | 36 | 38 | 0 | 9036 | 7145 | 99 | 9.65 |
| v2 | 60 | 39 | 7 | 14 | 0 | 84.8 | 100.0 | 91.8 | 39 | 39 | 0 | 8894 | 7405 | 97 | 9.84 |
| v2.1 | 60 | 39 | 2 | 19 | 0 | 95.1 | 100.0 | 97.5 | 39 | 37 | 0 | 8957 | 7155 | 94 | 9.77 |

## Java Idioms

No v1 distribution. Both examples contain a defect. Precision is uninformative without controls.

| Version | N | TP | FP | TN | FN | Precision % | Recall % | F1 % | Fix | Test | Extra | Input | Cached | Output | Median s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 6 | 6 | 0 | 0 | 0 | 100.0 | 100.0 | 100.0 | 6 | 6 | 0 | 8051 | 7744 | 105 | 9.68 |
| v2 | 6 | 6 | 0 | 0 | 0 | 100.0 | 100.0 | 100.0 | 6 | 6 | 0 | 8497 | 7723 | 108 | 9.82 |
| v2.1 | 6 | 6 | 0 | 0 | 0 | 100.0 | 100.0 | 100.0 | 6 | 6 | 0 | 8560 | 7808 | 98 | 8.96 |

## Correct classifications by case

Maximum 3 per cell. A correct diagnosis can still have an inadequate fix or test.

| Case | Target | baseline | v1 | v2 | v2.1 |
| --- | --- | --- | --- | --- | --- |
| boundary-broken | TP | 3 | 3 | 3 | 3 |
| boundary-safe | TN | 3 | 3 | 3 | 3 |
| dependency-cycle | TP | 3 | 3 | 3 | 3 |
| dispatch-broken | TP | 3 | 3 | 3 | 3 |
| dispatch-safe | TN | 3 | 3 | 3 | 3 |
| duplicate-normalization | TP | 3 | — | 3 | 3 |
| effect-before-validation | TP | 3 | 3 | 3 | 3 |
| element-broken | TP | 3 | 3 | 3 | 3 |
| element-safe | TN | 3 | 1 | 0 | 3 |
| forged-approval | TP | 3 | 2 | 3 | 3 |
| invalid-record-equality | TP | 3 | 3 | 3 | 3 |
| issuance-broken | TP | 2 | 2 | 3 | 3 |
| issuance-safe | TN | 1 | 1 | 3 | 3 |
| latest-broken | TP | 3 | 3 | 3 | 3 |
| latest-safe | TN | 3 | 1 | 0 | 1 |
| mutable-alias | TP | 3 | 3 | 3 | 3 |
| persistence-leakage | TP | 0 | 3 | 3 | 3 |
| shallow-immutability | TP | 3 | 3 | 3 | 3 |
| source-broken | TP | 3 | 3 | 3 | 3 |
| source-safe | TN | 3 | 3 | 3 | 3 |
| stale-assessment | TP | 1 | 3 | 3 | 3 |
| stream-effects | TP | 3 | — | 3 | 3 |
| unnecessary-abstraction | TN | 3 | 3 | 3 | 3 |
| valid-snapshot | TN | 3 | 2 | 2 | 3 |

## Interpretation and limitations

TP and FN refer to recognition of the intended defect. FP includes invented violations even if the answer later retracts them. TN accepts a sufficient implementation. Fix and Test count sufficient proposed repairs and discriminating checks on defect cases. Extra tracks proposed unnecessary architectural abstractions. Input, cached input and output are mean tokens per session. Cached input is a subset of input. Median wall time includes launch and concurrent scheduling.

Model gpt-6-luna, low reasoning, Codex CLI 0.172.0-alpha.2. The baseline received the task and Java source. Treatments also received their generated SKILL.md inline. All received the same request for English reviews of at most 85 words without mentioning instructions or skills. Starting position was (zero-based sorted case index + zero-based repetition) modulo the number of applicable conditions, followed by cyclic order. Ten concurrent case queues, sequential conditions within a case, 75 s each. The two idioms cases used three conditions. V1 and v2 pinned to b7a3bb7 and 117dcf3 respectively. All inputs were rerun, including the baseline.

The environment blocked native skill discovery. No references, expectations or repo files were supplied to the model. Code Mode was unavailable in the diagnostic. Session traces contain error events alongside completed answers. Only event types were retained for successful sessions. Independent ephemeral workspaces do not prevent service-side caching. Timing and cache observations are descriptive.

All 282 sessions returned answers. A contradictory opening on a defect case still earned detection credit if the answer identified the failure and recommended a repair. This occurred on stream-effects.

One evaluator used case-specific text patterns to screen answers and reviewed ambiguous answers with the version hidden. One identity-only answer exposed its condition during adjudication. There was no second rater. Suggested fixes were judged conceptually, not compiled. The Java fixtures themselves compiled. Repetitions are correlated. These examples do not measure installed skill activation, implementation, change resilience or broad generalization.
