# Modern Java evaluations

This directory contains case definitions, frozen evaluation criteria, execution evidence, and reports. It is not a skill source or a distribution directory.

The EVAL-001 pilot compares one independent `gpt-6-luna` execution with no Modern Java skills against one with only the distributed `data-oriented-java` skill available through native discovery. Availability, activation, and benefit are separate observations. A baseline victory, a tie, a failure to activate, and an infrastructure block are valid findings.

## Choose the evaluation cost

- [L1 review probes](probes/README.md) isolate a decision and include clean controls. Use during iteration.
- [L2 evolution tasks](evolution.md) introduce a previously undisclosed requirement after implementation.
- L3 controlled experiments use the protocol below. Keep correctness, defects, preferences, complexity, change propagation and resource use separate. The original runner compares two conditions sequentially. It cannot provide a counterbalanced three-condition trial without a new protocol and launcher.

Run `python evaluations/regressions/check.py` with JDK 21 for fixture compilation, the record copy contract and characterization of archived DOP behavior. The characterization succeeds when the historical defects are reproduced. It does not evaluate a new model.

The live invoice case is revision 2. Use fresh run IDs and new adapters for new comparisons. Historical adapters check only a subset of the revised obligations. Never apply revised success criteria to archived scores. The original subject event streams are absent from this checkout, so telemetry cannot be independently regenerated from it.

## Define a case

Create `cases/<case>/README.md`, a neutral `prompt.md`, and implementation-independent acceptance scenarios and expected results under `acceptance/`. Document ambiguities without adding business requirements. Use the shared protocol and rubric; change them only for a new experiment, before any implementation is observed.

## Prepare and freeze

Use Python 3.11 or newer. From the repository root:

```bash
python scripts/compose.py --check
python scripts/validate_skills.py
python evaluations/scripts/artifacts.py freeze --run revision-2-first
python evaluations/scripts/artifacts.py verify --run revision-2-first
```

`freeze` creates a manifest and immutable-by-convention input copies under the pilot's `frozen/` directory, including the complete distributed skill. It refuses to overwrite an existing manifest. `verify` checks both the copies and the current definitions against their recorded SHA-256 values. Hashing is for artifact integrity, not a claim of tamper-proof storage.

## Isolated execution

Read [protocol.md](protocol.md) and the pilot's `preflight.json` before any launch. Native subagents in this coordinator session share the filesystem and cannot supply the required experimental isolation. A separate working directory, a Git worktree, an empty skill list, or instructions to ignore accessible files are insufficient.

Run the local capability probe without starting an implementation:

```bash
python evaluations/scripts/preflight.py
```

The probe records CLI support, private roots, blocked reads, local native skill catalogs, skill-file readability, and disabled delegation flags when bubblewrap is supplied. With a prepared Gradle cache it also tries an isolated Java 21 JUnit smoke test. These observations do not certify every protocol gate, authentication isolation with real credentials, or provider-side model availability. There is deliberately no command that turns a successful preliminary probe into permission to launch unverified subjects.

For this host's exact frozen Nix store tool paths, reproduce dependency preparation and the full candidate probe with a new temporary directory:

```bash
python evaluations/scripts/prepare_runtime.py --directory /tmp/modern-java-eval001-reproduce
python evaluations/scripts/preflight.py --bwrap /nix/store/6ilvnj7fp3gpgsigkxa23bnvxnxbl0d9-bubblewrap-0.13.1/bin/bwrap --gradle-cache /tmp/modern-java-eval001-reproduce/cache
```

The first command requires access to Maven Central. The second needs OS namespace permissions; the managed coordinator sandbox blocked nested network namespace setup, while the approved host execution supported it. The exact runtime paths and versions are recorded in the case's `runtime.json`; these commands require those paths to exist. Other hosts must provision equivalent versions and record a new experiment configuration instead of silently substituting tools. Each probe writes a new evidence file rather than overwriting an earlier result.

Use only a verified fresh-session launcher, model `gpt-6-luna`, reasoning `low`, the same 1,200-second wall-clock limit, and the same recorded Java 21 / Gradle environment. Pass the frozen prompt bytes to each session's stdin. Do not fork this conversation or copy repository instructions. Stage only the identical neutral project inputs; mount only the frozen distributed skill into the treatment's native skill directory. Do not supply acceptance files, rubric, reports, condition labels, or implementation advice. Capture the effective instructions, tool inventory, skill catalog, filesystem negative probes, and exact launcher configuration before starting the task.

`pilot-001` preserves the original blocked candidate. `pilot-002` uses a Gradle-only Docker executor: the model's commands remain inside the Codex filesystem/network sandbox, while `gradle` forwards a structured request through a private per-session directory to a trusted coordinator process. That process can only start the fixed Gradle runtime against that session's workspace/cache. Docker is not exposed to the agent. Each build has loopback-only networking, a read-only root, no capabilities, and the same resource limits. File requests use regular-file/no-follow checks, bounded messages, and atomic response replacement; an attempted Unix-socket transport was rejected by the installed sandbox and was replaced without enabling command networking.

The host provides Docker for the coordinator and the exact Nix runtime paths recorded in the case. The Docker root filesystem is built locally from an empty tar filesystem plus public runtime symlinks; no base image is downloaded. The Docker image ID, neutral dependency cache, configuration hashes, probe evidence, and launch certificate are recorded per run. Runtime authentication is available temporarily to the trusted Codex client; tools are denied access to it and it is never collected with results.

To prepare a fresh paired run from the original frozen definitions:

```bash
python evaluations/scripts/artifacts.py freeze --run pilot-003 --from-run pilot-001
python evaluations/scripts/artifacts.py verify --run pilot-003 --frozen-only
python evaluations/scripts/prepare_runtime.py --run pilot-003 --directory /tmp/modern-java-eval003-runtime
python evaluations/scripts/gradle_runner.py build-image evaluations/cases/invoice-processing/runs/pilot-003/frozen/evaluations/cases/invoice-processing/runtime.json
python evaluations/scripts/run_pilot.py prepare --run pilot-003 --cache /tmp/modern-java-eval003-runtime/cache --image <printed-image-id>
python evaluations/scripts/run_pilot.py preflight --run pilot-003
python evaluations/scripts/run_pilot.py diagnose --run pilot-003
python evaluations/scripts/run_pilot.py certify --run pilot-003
python evaluations/scripts/run_pilot.py launch --run pilot-003 --condition baseline
python evaluations/scripts/run_pilot.py launch --run pilot-003 --condition dop
```

Replace `<printed-image-id>` with the preceding command's output; use the new run's `frozen/evaluations/cases/invoice-processing/runtime.json` for `build-image` when live runtime definitions have changed. Docker, namespace creation, dependency preparation, and authenticated CLI execution require the corresponding host permissions. On this Nix host Python is `/nix/store/phzh0ymkfypfmmcgcdmj6rhd73iypiax-python3-3.14.10/bin/python3`; substitute it for `python` if Python is absent from PATH.

An authenticated diagnostic uses a fresh session with no evaluation task and no skills, and is excluded from experimental outcomes and subject resource totals. Never reuse that diagnostic session for implementation. `certify` checks the frozen file set, both successful environment probes, configuration and seed equivalence, real credential-read denial, and the diagnostic's fresh startup context, model, effort, and disabled subagents. The certificate records evidence and script hashes; launching refuses drift. Diagnostic, certificate, and condition records cannot be overwritten. The launcher requires baseline delivery before treatment. Frozen verification can check archived snapshots alone; default verification additionally checks current live sources for drift. Native catalogs and startup instructions remain inspectable evidence; the automated certificate is not a formal proof of sandbox security.

## Collect and assess

Copy each delivered project into its condition's `implementation/` directory only after execution ends. Preserve a file manifest of the raw delivery before compilation or adapters; run builds on separate assessment copies. Keep transcripts, timing, build logs, test XML, acceptance adapters, and acceptance outcomes outside submitted implementations. Never collect authentication files, environment dumps, or personal configuration.

Run each project's documented complete test command with the frozen tool versions. Exercise every frozen acceptance scenario through an external adapter appropriate to that implementation. Use the same input values, actions, and observable assertions for both. Record each result by scenario ID as passed, failed, or not evaluated, with an evidence path. A test failure is evidence; a DESIGN.md assertion alone is not.

Apply the frozen rubric, record critical defects separately, and publish per-condition evaluations and a comparative report. Use [results/README.md](results/README.md) to locate reports and their status. The pilot has no scores unless implementations have actually been evaluated.

## Reproduce a run

Verify its frozen manifest, reproduce its recorded isolation configuration and equal initial workspace, then run fresh sessions with its frozen prompt and model settings. Record the new executions in a new run directory; do not overwrite `pilot-001` or treat stochastic re-execution as byte-identical reproduction. Reproducing the assessment uses preserved deliveries and equivalent external adapters without new agent generation.

For `pilot-002`, with its recorded Docker image and prepared cache still present:

```bash
python evaluations/scripts/artifacts.py verify --run pilot-002 --frozen-only
python evaluations/scripts/assess_pair.py --run pilot-002 --output /tmp/modern-java-assessment-reproduce
python evaluations/cases/invoice-processing/runs/pilot-002/dop/supplementary-probe/run.py /tmp/modern-java-observations-reproduce
python -B -m unittest discover -s tests -v
python scripts/compose.py --check
python scripts/validate_skills.py
```

Choose fresh output directories. Both assessment commands execute only delivered code on disposable copies and preserve original evidence. Acceptance failures are expected experimental results: `assess_pair.py` reports them in JSON/XML and returns success when assessment collection completes. It does not claim both implementations pass. `manual-acceptance.json` contains explicit coordinator decisions for dependency/provider and documentation inspection; these are not inferred from test success. The two supplementary tests record observations, not additional scored scenarios. See the report's adjudication of the frozen rounding ambiguity; raw JUnit failures are preserved.

If the temporary cache is gone, rerun `prepare_runtime.py --run pilot-002` with a fresh external directory, rebuild the image from frozen runtime definitions if necessary, and stage a new assessment configuration in a new run instead of rewriting recorded execution metadata. New generated implementations require their own equivalent API adapters and explicit manual inspections. `review_pair.py --run <new-run>` provides an optional separate read-only condition-blinded review after both deliveries; `collect_metrics.py --run <new-run>` collects equivalent descriptive counts. Both refuse to overwrite prior evidence. Do not copy pilot scores or manual verdicts onto new implementations.
