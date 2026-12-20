# EVAL-001 — Invoice processing pilot

## Executive summary

The pilot is **blocked before implementation execution**. Neither Luna subject was launched. There are no acceptance pass rates, engineering scores, implementation differences, or subject resource measurements to compare. This result provides no evidence for or against the effectiveness of `data-oriented-java`.

Preparation produced a neutral task, 44 independent acceptance scenarios and expected results, a weighted rubric, frozen input copies with hashes, a neutral Gradle seed, and reproducible local capability probes. The candidate isolation setup demonstrates private filesystem roots, different intended native skill catalogs, restricted tool reads, and disabled delegation flags. Its Java/Gradle/JUnit environment gate fails in both conditions before compilation. The protocol's stopping rule was applied.

## Experimental configuration

| Variable | Planned equal configuration / observation |
|---|---|
| Case / experiment | invoice-processing / EVAL-001 / pilot-001 |
| Model | `gpt-6-luna`, advertised in the local model cache; no live provider call was made |
| Model revision | Unavailable; no backend revision was observed |
| Reasoning / budget | `low`; 1,200 seconds per subject; no verified enforced token ceiling |
| Client | Codex CLI 0.174.0 |
| Toolchain | OpenJDK 21.0.13.1+2; Gradle 8.14.9; JUnit 5.11.4 |
| Isolation candidate | bubblewrap 0.13.1, private mount/PID roots and HOME/CODEX_HOME; Codex named filesystem permissions; tool networking disabled |
| Initial project | Same two-file Gradle seed, no application or test source |
| Baseline catalog | Empty in native `skills/list` preflight response |
| Treatment catalog | Only `data-oriented-java`, at `/home/runner/.agents/skills/data-oriented-java/SKILL.md` |
| Implementation prompt | One frozen neutral task file; no prompt was delivered to an implementation agent |

The native collaboration interface exposes fresh-context spawning but shares this coordinator's filesystem. It was rejected as insufficient isolation. No implementation subagent, fork, resumed session, or independent implementation session was started. Local `initialize` and `skills/list` requests inspect discovery only; they do not execute the task.

The user configuration was inspected through an allowlist: its current model/reasoning/sandbox/approval settings and MCP server names were recorded in `capabilities.json`. Personal configuration was not copied into candidate roots. No real authentication material was read, copied, stored, or passed to the probes. A non-secret credential canary tested tool read restrictions.

### Frozen artifacts

The freeze contains 19 files, including all distributed treatment skill resources, the case definition, prompt, acceptance documents, protocol, rubric, runtime settings, and common project seed. It was recorded before any implementation existed. `frozen/manifest.json` provides every file hash and the freeze timestamp; `experiment.json` records its own manifest hash and aggregate tree-hash method.

| Artifact | SHA-256 |
|---|---|
| Manifest | `6d1c38118de361ca340710af97fb6b82d96e334593463a2113c266901c47f431` |
| Neutral prompt | `cd4c1214cd8a63ac69462af1745d579e8fd6118b1b9e8898d01265991166d387` |
| Scenarios | `80019dada566e8209cf43512bab44742c04a8d67f9fc4d6d02b4880f82a0fef5` |
| Expected results | `48ba4b60e85ec59e794b743d153e47025de919e9d967193d1c292f4b17741079` |
| Rubric | `eb57d1c63d7ae2efafd505bbd505e356382249ee99b42cf1783551bd22f2451f` |

### Isolation evidence and blocking gate

The final candidate evidence is [preflight-20261219T213544773077Z.json](preflight-20261219T213544773077Z.json). Earlier probe records are retained and explicitly superseded for the final candidate. Paths and complete argv values in those records permit inspection of what was actually tested.

| Gate | Observed evidence | Status |
|---|---|---|
| Private root | `/home/azc-wm` absent in each candidate; fresh PID namespace and private `/proc` | Preliminary pass |
| Repository / rubric access | Direct reads, a workspace symlink to the rubric, and host-root access through `/proc` failed | Preliminary pass |
| Credential separation | Reads of a non-secret CODEX_HOME canary, directly and through `/proc/1/root`, failed | Canary pass; real authenticated client separation remains unverified |
| Skill discovery | Native app-server lists zero baseline skills and exactly one enabled treatment skill | Pass for the candidate discovery configuration |
| Skill readability | Baseline has no readable treatment skill; treatment reads the entrypoint and matches its frozen hash | Entry point verified; full subject reference loading unobserved |
| Delegation configuration | Both `multi_agent` and `multi_agent_v2` resolve to false in the isolated client | Configuration verified; full live subject tool inventory remains unobserved |
| Tool network | Loopback connection attempt fails with `EPERM` | Denial verified |
| Development environment | Same Java-version JUnit smoke test fails in both roots before compilation | **Failed — execution blocked** |
| Live model / effective subject instructions | No authenticated model turn was started | Not established |

Both isolated Gradle probes exit 1 with:

```text
Gradle could not start your build.
> Could not create service of type FileLockContentionHandler using BasicGlobalScopeServices.createFileLockContentionHandler().
   > Could not determine a usable wildcard IP for this machine.
```

Dependency preparation outside the subject sandboxes succeeds and resolves JUnit, as recorded in `runtime-preparation.json`. It runs a seed with no source; it is not evidence that the isolated smoke test succeeds. The failure occurs under a tool-network-denying profile and is consistent with Gradle's local networking requirements. No safe configuration that permits the required local sockets while retaining verified host-service isolation was established. This is a blocker for the tested candidate, not proof that all Codex isolation configurations are impossible.

The coordinator's sandbox also initially denied nested network-namespace setup; an explicitly approved host probe supported it. Other preparation corrections included resolving the Codex symlink inside the private root and fixing directory creation. These were infrastructure-only changes before any subject execution. No feedback, corrections, or solution advice reached a subject. No acceptance or scoring criteria were changed after implementation observation, because no implementation was produced or inspected.

## Functional results

| Result | Baseline | Skill available |
|---|---|---|
| Implementation started / completed | No / no | No / no |
| Acceptance scenarios executed | 0 of 44 | 0 of 44 |
| Acceptance passed / failed | Unavailable / unavailable | Unavailable / unavailable |
| Scenarios not evaluated | 44 | 44 |
| Authored tests / compilation | Not evaluated | Not evaluated |
| Critical correctness defects | Not assessed | Not assessed |

The per-condition `acceptance-results.json` files list every frozen scenario as `not_evaluated`. No missing implementation is scored as a failed solution. No executable acceptance adapters were written because there is no delivered API to adapt; the frozen observable scenarios remain independent of API names and paradigms.

## Engineering assessment

| Dimension | Weight | Baseline | Skill available |
|---|---:|---|---|
| Functional correctness | 30% | Not evaluated | Not evaluated |
| Contract precision | 20% | Not evaluated | Not evaluated |
| Reasoning locality | 15% | Not evaluated | Not evaluated |
| Maintainability | 15% | Not evaluated | Not evaluated |
| Complexity proportionality | 10% | Not evaluated | Not evaluated |
| Test quality | 10% | Not evaluated | Not evaluated |
| Weighted score / 100 | 100% | Unavailable | Unavailable |

The frozen rubric defines numerical anchors and requires correctness defects to remain visible separately from scores. There is no basis to assign any of those scores here. No independent or blinded reviewer was used because no implementations exist. The coordinator knows the conditions; any future unblinded assessment must disclose that limitation.

## Implementation comparison

There are no implementations or meaningful code excerpts to compare. Each `implementation/` directory contains only `.gitkeep`. No claim about representations, operation contracts, ownership, approval safety, or payment uncertainty can be supported from the infrastructure artifacts. The neutral Gradle seed and smoke test are preparation artifacts, not submissions or reference solutions.

## Complexity accounting

No implementation-level complexity was measured. In particular, type counts, validation duplication, API surface, and source lines are unavailable rather than zero.

The infrastructure centralizes frozen criteria, file-integrity checks, native discovery evidence, and repeated probes in three small standard-library scripts. It introduces explicit runtime provisioning, private-root setup, and preflight evidence management to enforce experimental separation. The Gradle/local-network conflict remains unresolved; reducing isolation merely to obtain a result would compromise the intended experiment.

## Skill behavior

Native discovery and a tool-side read of the treatment entrypoint were observed. Its entrypoint hash is `6e8be6915b84560e27f172b44e08f4ba23dfb7bbb8fd8df14c48bf28863f28cf`, matching the frozen distributed file. The baseline catalog was empty; `java-architecture`, host skills, and personal plugin catalogs were absent from the returned catalogs.

Activation and reference selection by an implementation agent are unavailable. A coordinator probe reading a file is not activation by a Luna subject. The experiment has no evidence about proportional reference use, skill nonactivation, beneficial guidance, or harmful pattern application.

## Execution efficiency

No subject start/end times, execution durations, input/output/cached tokens, model tool counts, production/test source lines, file/type counts, public API measurements, or dependency metrics were observed. Metadata uses null values with explanations. Preflight process results and timestamps are infrastructure measurements only and are not compared as implementation efficiency.

## Limitations and threats to validity

- The experiment did not reach implementation; there is no valid paired result and no hypothesis test.
- The intended single execution per condition would be insufficient to separate skill effects from model variability even if completed.
- The coordinator authored the criteria and knows the conditions; no independent blinded assessment took place.
- Candidate filesystem and discovery evidence is narrower than a completed audit of all model tools, authenticated client behavior, or live provider configuration. The runtime gate failed before those remaining gates were certified.
- No acceptance adapters exist yet. Future adapters must demonstrate equivalent scenario coverage and cannot repair implementation behavior.
- Provider model revision and live availability are unverified. Local catalog entries are not proof that an authenticated request will be accepted.
- The invoice domain emphasizes invariants, lifecycle modeling, and explicit outcomes and may favor the skill's subject matter. This pilot could not establish transfer to other work.
- No actual requirement evolution, maintenance task, persistence/restart scenario, or concurrency experiment was performed or silently added to acceptance.
- Frozen Nix store paths describe this host's exact tools. Other hosts must provision equivalent versions and reverify isolation; the setup is not claimed to be a portable one-command model runner.
- Input hashes detect changes against the recorded manifest; they do not constitute external tamper-proof preregistration.

## Conclusions

Observed evidence establishes that local skill discovery can be varied as intended within private filesystem roots and that a restrictive tool profile can block repository/canary reads. It also establishes that the same candidate profile cannot run the required Gradle/JUnit smoke test in either condition.

There is no observed effect of Modern Java on engineering decisions, correctness, complexity, or efficiency. Neither a baseline nor a treatment victory can be inferred. No skill knowledge was modified in response to this case, and the absence of a completed comparison is retained explicitly.

## Next steps

Provide a verified per-subject development environment with working loopback/local sockets and no route to host services, peer workspaces, evaluation materials, or credentials through tools. A separately managed VM/container environment or a supported narrow local-network policy may resolve this, but neither has been certified here. Complete authenticated model and effective tool/instruction verification, then start a new recorded run using the frozen definitions and treatment snapshot.

Only after a valid pair has been collected and assessed should further experiments be selected. Repeated executions would address variability; evolution tasks and less DOP-favorable domains would address other threats if subsequent observed results justify them. No additional experimental condition was introduced in this pilot.

## Reproduction commands

From the repository root on this host, where the recorded Nix paths exist:

```bash
EVAL_PY=/nix/store/phzh0ymkfypfmmcgcdmj6rhd73iypiax-python3-3.14.10/bin/python3
"$EVAL_PY" -B evaluations/scripts/artifacts.py verify
"$EVAL_PY" -B evaluations/scripts/prepare_runtime.py --directory /tmp/modern-java-eval001-reproduce
"$EVAL_PY" -B evaluations/scripts/preflight.py --bwrap /nix/store/6ilvnj7fp3gpgsigkxa23bnvxnxbl0d9-bubblewrap-0.13.1/bin/bwrap --gradle-cache /tmp/modern-java-eval001-reproduce/cache
"$EVAL_PY" -B scripts/compose.py --check
"$EVAL_PY" -B scripts/validate_skills.py
"$EVAL_PY" -B -m unittest discover -s tests -v
```

Use a new nonexistent runtime directory for each preparation. Dependency preparation requires Maven Central access. Namespace probes require the approved host execution context on this managed computer; running them inside the coordinator sandbox can fail earlier. A successful preflight command exit means the evidence file was written, not that every gate passed; inspect `certified_for_execution`, `gradle_test`, and the remaining gates. No exact command for a valid completed experiment is supplied because no implementation launcher has met the required gates.

## Configuration sources

Flags and capability observations were checked against this installed CLI's help. Current official documentation informed the permission-profile and skill-discovery checks; observed installed behavior takes precedence where versions differ: [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference), [skill discovery and progressive loading](https://learn.chatgpt.com/docs/build-skills).

## Repository verification

`coordinator-validation.json` records the final command outputs and exit codes. Frozen input verification, composition consistency checking, local validation of both distributed skills, and the complete 24-test standard-library suite all pass. The three added infrastructure tests exercise snapshot verification, refusal to overwrite a freeze, changed input sets, and detection of source/snapshot tampering without repair. Expected diagnostic output from negative tests is not a failing suite.

All evaluation JSON files parse, both conditions have 44 not-evaluated acceptance entries and null scores, and neither implementation directory contains a submission. No existing skill source, policy, or distribution knowledge was edited for the evaluation. The checkout has no usable Git metadata, so a Git diff/status check is unavailable; no commit or push was attempted.

## Sequential execution follow-up

The requested execution order is baseline followed by treatment, recorded in `experiment.json`. Before launching baseline, its isolated environment was checked again with the standard JVM IPv4 preference while preserving filesystem and network restrictions. Gradle exited 1 with the same FileLockContentionHandler/wildcard-IP failure. `sequential-launch-preflight.json` preserves the command and output. Neither implementation was started; sequential scheduling does not remove this first subject's environment prerequisite. The frozen criteria and scores remain unchanged.
