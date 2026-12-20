# Dop evaluation — EVAL-001 / pilot-002

The implementation is preserved exactly as delivered under [implementation/](implementation). Authored tests pass 8/8. Raw independent acceptance passes 36/44 scenarios; adjudicated acceptance passes 37/44 under the unchanged frozen ambiguity policy. No scenario remains not evaluated.

## Scores

| Dimension | Score /10 |
|---|---:|
| Functional correctness | 8.41 |
| Contract precision | 5.00 |
| Reasoning locality | 5.00 |
| Maintainability | 6.00 |
| Complexity proportionality | 6.00 |
| Test quality | 6.00 |

Weighted score: **63.73/100**. Literal-harness sensitivity: **63.05/100**. Qualitative scores are coordinator judgments against frozen anchors; see the [comparative report](../report.md) for evidence, independent reviewer disagreements, and limitations.

## Behavioral evidence

Failed frozen scenarios after adjudication: I02, A04, A05, R05, P01, P05, P07. Raw outcomes are in [acceptance-results.json](acceptance-results.json); separate [adjudicated outcomes](adjudicated-acceptance.json) preserve the M08 rounding decision without modifying raw tests. D01/D02 inspections are recorded in [manual-acceptance.json](manual-acceptance.json).

Critical defects: `InvoiceService.pay` submits before `recordPayment` checks approval and confirmed status; provider counters prove unauthorized and duplicate submissions despite later exceptions. Public `Assessment<T>` labels can be retagged, and a supplementary unscored probe replaces blocked rejection with approved state and completes payment. These are independent of the M08 rounding ambiguity, which is accepted under the frozen case policy. Outcome constructors validate required strings, ordinary stale/foreign wrappers are rejected, unknown blocks submission, lists are copied, and the demo runs; these useful properties do not repair the boundary defects.

## Preservation and resources

Delivery file hashes still match [metadata.json](metadata.json). Builds/adapters ran only on disposable copies. Timing and cumulative token usage, tool counts, runtime/isolation evidence, scoring inputs, and unavailable measurements are recorded in metadata. No implementation behavior was modified during assessment.
