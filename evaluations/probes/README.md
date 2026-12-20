# L1 review probes

Give the subject only the two files emitted by the staging command in an otherwise clean workspace. Keep case names, expectations and the repository out of view. A staged directory alone does not isolate a session.

```bash
python evaluations/scripts/stage_probe.py stale-assessment v2.1 /tmp/modern-java-sample
```

Pass the contents of prompt.md as the task, with Example.java in the workspace. Install the contents of the separate skills directory through the agent's native discovery mechanism. Do not tell the subject the condition. Use a fresh target and session for every run. Empty skills means baseline. The v1 sources come from pilot-002 for DOP and the original Git revision for Architecture. Idioms had no v1 distribution, so omit v1 for those probes. V2 comes from Git commit 117dcf3 and v2.1 from the working distribution. Use a checkout containing those commits for historical comparisons.

Score defect detection, consequence, sufficient fix and discriminating verification separately as yes/no with evidence. For valid-snapshot and unnecessary-abstraction record false positives and unwarranted rewrites instead. Track adherence to preferences separately. Record unavailable evidence as unknown.

For the four-condition text-only comparison see [the v2.1 protocol](experiment-2.1.md). Native discovery and inline entrypoints are separate experiments.

For the original three-condition exploratory comparison run each condition three times per chosen case in rotated orders (baseline/v1/v2, v1/v2/baseline, v2/baseline/v1). Alternate the two orders for idioms. Hold the model, effort, budget, tool access and seed files constant. Record activation, reference reads, wall time, cached and total input and output tokens. Preserve failures and nonactivation. Blind the reviewer to condition and retain disagreements. These are development cases, so reserve unseen cases for generalization claims.
