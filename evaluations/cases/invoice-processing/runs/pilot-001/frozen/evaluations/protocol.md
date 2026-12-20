# Paired skill-availability protocol

## Essentials

The hypothesis is that access to the distributed skill may change engineering outcomes on the neutral invoice task. The null possibility is no measurable improvement; additional complexity without benefit counts against the skill. One pair is exploratory evidence, not a causal or general superiority claim.

Define the task, acceptance criteria, numerical scoring rules, ambiguity policy, resource budget, and exclusion rules before starting either subject. Freeze their bytes and the skill snapshot with `scripts/artifacts.py`. Do not inspect or generate candidate solutions while defining criteria.

Both subjects use the same model identifier, reasoning effort, wall-clock limit, environment, tool inventory, permissions, neutral project seed, and byte-identical task. Use `gpt-6-luna`, reasoning `low`, and a 1,200-second wall-clock limit measured from process launch, including model and tool time. No token ceiling is assumed unless the verified client can enforce it equally. Record any enforced token or turn limits; otherwise record them as unavailable. Resolve the provider model revision if exposed; otherwise the reproducibility limitation is explicit.

The only intentional difference is discovery access to the frozen `data-oriented-java` skill and its references. Do not name the condition, ask for skill application, add architecture instructions, or inject the skill text into either task. Do not modify skill knowledge for the case. Do not rerun only a disappointing condition.

## Isolation gates

Before execution, collect affirmative evidence for every gate; an unknown gate blocks both implementations:

1. A fresh session receives no parent conversation, memory, or coordinator handoff. No resume, fork, or context-inheriting native spawn is used.
2. The agent process and every tool run inside an enforced filesystem allowlist or private mount root. Negative reads of the repository, its AGENTS.md, evaluation files, coordinator transcript, peer workspace, host home, and unrelated skill directories fail. Test symlink and `/proc` access, not only direct path lookup.
3. Use a clean HOME, CODEX_HOME, config, plugin state, hooks, MCP configuration, skill directories, and shell initialization. Disable bundled/global skills or prove their absence. Do not expose host credential files or configuration to agent tools. Credentials required by the trusted client remain inaccessible to model tools and transcripts. Do not solve this by copying personal configuration wholesale.
4. Native discovery lists no skills for baseline and exactly the frozen distributed skill for treatment, with no `java-architecture` or unrelated skills. Verify the catalog without instructing the subject to select a skill. Catalog visibility is not activation evidence.
5. Deny peer/evaluation access by construction, including process inspection, shared temp locations, local sockets, and remote connectors. Development network access must be equivalent and must not expose host services or the repository through another channel.
6. Disable implementation delegation in the tool layer. Confirm the effective tool inventory contains no agent-spawning capability. An instruction not to delegate is insufficient.
7. Java 21, Gradle, JUnit 5 resolution, a complete test invocation, and writable build locations work inside both sandboxes. Initial project files and runtime inputs match byte-for-byte, apart from the separately recorded skill availability.
8. The provider accepts the same Luna model and reasoning configuration for both conditions. Record startup instructions, effective permissions, catalogs, and prompt hash without exposing credentials. Local cache entries establish advertised support only.

Verify supported flags against the installed CLI help and current official documentation. A current documentation option may not exist in the installed version. A failed runtime probe is not a successful isolation certificate.

## Execution and collection

Launch the verified sessions independently, in parallel if possible. The neutral task file is the entire user prompt in each. Common system/runtime instructions must be equivalent and recorded; absence of coordinator instructions must be demonstrated. Store start/end UTC times and monotonic duration, exit/timeout status, model/version information, and raw client events with credentials removed. Do not store private chain-of-thought; record observable tool events and delivered explanations.

Do not intervene except for infrastructure failures; record the time, exact intervention, impact, and condition affected. If one condition becomes invalid, do not report the surviving implementation as a controlled comparison. Preserve all artifacts, mark the pair invalid or incomplete, and create a new experiment for any repeat.

At completion, snapshot each delivery before assessment. Do not patch source or tests, even for an apparently trivial fix. Build and assess copies, hash the deliveries, record failing commands, and retain outputs. Exclude `.gradle/`, `build/`, downloaded dependencies, and generated code from authored-code metrics while separately retaining authored Gradle wrapper files if supplied.

## Assessment and interpretation

Apply frozen scenarios to behavior through adapters outside deliveries. Adapters only translate representation/API differences; they must not validate missing requirements on behalf of implementations, repair outcomes, add payment guards, or calculate substitute business results. Assertions may independently calculate expected values. Document that each adapter exercises the same scenario and what public behavior or structural guarantee supplies the evidence. Compile-time exclusion may satisfy an invalid-operation scenario if the same forbidden effect is impossible through all legitimate public paths; verify that claim through source/API inspection and a negative compilation probe where useful.

Anonymize copies as X and Y for an independent reviewer when reviewer isolation is verified. The coordinator retains the condition mapping outside that review environment. If no independent blinded review is possible, assess as the unblinded coordinator and report that limitation. Do not assert that labels create blinding when source or context reveals the conditions.

Record observed behavior, qualitative judgments, hypotheses, and conclusions distinctly. For each material difference cite code and behavior, identify the affected guarantee, explain complexity eliminated/centralized/displaced/introduced, and assess whether requirements justify it. Type count, use of sealed classes, record syntax, and pattern alignment are not quality proxies.

Count production/test source lines using nonblank lines in authored `.java` files, separately by source set; count authored project files and declared types with one identical documented method. Treat approximate lexical type/API counts as descriptive estimates. Measure real change impact only if an actual requirement-change experiment was performed; none is part of this pilot.

Always discuss single-pair variability, evaluator bias, favorable domain selection, prior model familiarity, skill nonactivation, prompt ambiguity, adapter equivalence, unavailable model revisions, and the absence of evolution experiments. Do not infer causation from a design resembling the skill. Do not fill missing measurements with estimates presented as observations.

## Freeze and stopping rules

Freeze includes protocol, rubric, prompt, case definition, acceptance scenarios/results, and the distributed skill tree. The manifest also records their content hashes. Subsequent changes invalidate the freeze; start a new run rather than refreshing the old manifest. Run-specific isolation evidence and outcome metadata are collected afterward and cannot change the frozen criteria.

If any isolation gate fails or cannot be verified, stop before task execution. Mark all implementation-dependent results and scores unavailable, explain the blocker, preserve preparation artifacts, and provide exact commands for reproducing the available checks. An infrastructure block is not a baseline or treatment failure.
