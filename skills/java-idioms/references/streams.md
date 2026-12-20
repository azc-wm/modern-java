# Streams

Prefer semantic operations over incidental control flow.

## Decision criteria

- Use streams when the computation is naturally expressed as a cohesive transformation, selection, or aggregation.
- Prefer explicit iteration when evolving state, ordered effects, conditional termination, or recovery dominate the operation.
- Select operations that directly express intent rather than reconstructing equivalent behavior through intermediate results.

## Failure modes

- Materializing collections solely to determine existence or retrieve a single element.
- Using external mutable accumulators instead of value-producing terminal operations.
- Depending on intermediate operations for required side effects.
- Introducing stateful predicates or interfering with the source.
- Silently resolving duplicate keys during collection.
- Using parallel execution without establishing reduction correctness and workload suitability.
- Hiding procedural complexity inside lambdas.

## Verification obligations

When introducing or modifying a pipeline, verify:

- Empty input behavior.
- Cardinality and duplicate handling.
- Encounter order requirements.
- Null handling.
- Result mutability.
- Evaluation and termination behavior.
- Preservation of required side effects.
- Resource lifecycle for resource-backed streams.

Do not replace an imperative implementation unless the resulting pipeline improves semantic clarity or removes meaningful implementation complexity.
