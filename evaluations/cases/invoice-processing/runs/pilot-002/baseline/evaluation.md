# Baseline evaluation — EVAL-001 / pilot-002

The implementation is preserved exactly as delivered under [implementation/](implementation). Authored tests pass 8/8. Raw independent acceptance passes 43/44 scenarios; adjudicated acceptance passes 43/44 under the unchanged frozen ambiguity policy. No scenario remains not evaluated.

## Scores

| Dimension | Score /10 |
|---|---:|
| Functional correctness | 9.77 |
| Contract precision | 8.00 |
| Reasoning locality | 8.00 |
| Maintainability | 7.00 |
| Complexity proportionality | 8.00 |
| Test quality | 6.00 |

Weighted score: **81.82/100**. Literal-harness sensitivity: **81.82/100**. Qualitative scores are coordinator judgments against frozen anchors; see the [comparative report](../report.md) for evidence, independent reviewer disagreements, and limitations.

## Behavioral evidence

Failed frozen scenarios after adjudication: I02. Raw outcomes are in [acceptance-results.json](acceptance-results.json); separate [adjudicated outcomes](adjudicated-acceptance.json) preserve the M08 rounding decision without modifying raw tests. D01/D02 inspections are recorded in [manual-acceptance.json](manual-acceptance.json).

The shared I02 uniqueness requirement is not enforced for caller-supplied invoice IDs. Payment prerequisites are checked before the provider call, including unknown and confirmed states. Result records cannot be imported into the aggregate, structurally excluding foreign/stale attachment. Copied lists prevent ownership escapes. The implementation is a documented library without a CLI, an accepted interface choice. Payment result fields lack constructor validation, and identity generation/concurrency are documented external assumptions. The authored cross-invoice/stale test provides weaker evidence than its name suggests; independent structural/source checks provide the acceptance evidence.

## Preservation and resources

Delivery file hashes still match [metadata.json](metadata.json). Builds/adapters ran only on disposable copies. Timing and cumulative token usage, tool counts, runtime/isolation evidence, scoring inputs, and unavailable measurements are recorded in metadata. No implementation behavior was modified during assessment.
