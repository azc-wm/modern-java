# Setup and execution notes

This run copies all 19 frozen inputs from `pilot-001` without modifying the task, acceptance criteria, rubric, seed, or distributed skill. The blocked run remains preserved. The implementation order is baseline, then treatment; baseline source was not opened before treatment was launched.

## Infrastructure decisions before subject execution

- The native sandbox rejected the proposed Unix-socket transport with EPERM. The coordinator service now exchanges bounded regular-file requests and atomic responses through one private directory per session. Tool IP networking remains disabled.
- Gradle runs in a locally imported minimal Docker image, using the same fixed Nix Java/Gradle paths, no external network, a private loopback interface, a read-only root, no capabilities, and per-build CPU/memory/PID limits.
- The old dependency-preparation task resolved only runtime dependencies. A JUnit compile-only dependency was missing offline; preparation now resolves compile and runtime classpaths and executes a Java-version smoke test. Both subject caches are fresh copies of the same prepared cache.
- A native instruction-reader mount failed on `/run/current-system/sw`, a Nix symlink. The client now uses concrete package paths rather than that symlinked mount.
- The certificate-directory mount retained links through `/etc/static`, which does not exist inside the private root. Mounting the resolved public CA bundle at its canonical location restored verified TLS; certificate checks were never disabled.
- Native apps and agents are disabled explicitly in addition to the prior plugin/memory/hook/delegation flags. A fresh diagnostic confirmed the requested model and effort and reported no subagent tools. The diagnostic received no evaluation task and is excluded from subject outcomes and usage.

The launch certificate references successful probes and configuration/script hashes. The probes verify denied repository, credential, symlink, process-root, and Docker-socket access; treatment discovery/readability; disabled delegation flags; and a passing JUnit test with functional private loopback and no host/credential/Docker mounts in the build container. The real temporary authentication file is checked for tool-read denial before each client starts and is deleted afterward.

## Collection and assessment method

The launcher snapshots each delivered workspace before assessment and retains the raw archive. The `implementation/` copy excludes only generated build/cache/Git directories and preserves symlinks. No delivered source or authored tests are modified. Builds and external acceptance adapters run on assessment copies.

Use the 44 frozen scenario IDs unchanged. Keep structural exclusions and runtime rejections equally eligible when they enforce the same guarantee. Any adapter limitation must remain not evaluated rather than silently counting as a pass. Report documentation claims separately from observed behavior.

Count nonblank authored Java lines separately under production/test source roots, excluding generated build/cache output. Report declared-type counts as lexical estimates, not measures of complexity or correctness. Subject token totals come from client completion events and are cumulative across model turns; cached tokens are a subset of input tokens, not additional input. Diagnostic and infrastructure-review usage are excluded.

An independent read-only infrastructure review identified bounded-output, cleanup-deadline, malformed-request-directory, and unexpected-frozen-file handling improvements. Runtime code is kept identical for both subjects while the pair runs; fixes and regression tests follow delivery. An exact-set integrity check confirmed that the frozen snapshot actually used contains no unmanifested input files. No credential read or Docker-option injection path was established by that review. It is not a blinded qualitative review of the implementations.

## Post-delivery assessment and preservation

Both sessions delivered successfully, sequentially, with no coordinator implementation feedback. The original delivery manifests and raw archives remain preserved. A separate condition-blinded read-only Luna review was subsequently performed; its mapping and unchanged-workspace check are recorded in `review-mapping.json`. Source-only findings were independently checked; incorrect reviewer claims are explicitly rejected in the comparative report.

The first acceptance build failed for both subjects because the external Gradle initialization accessed `sourceSets` before the Java plugin was applied. Both adapters received the same `plugins.withId('java')` infrastructure correction; no assertion or delivered application code was changed. The failed attempt artifacts remain alongside final results. A complete second assessment with the hardened executor reproduced the raw outcomes. Its collected artifacts are in `assessment-replay/`.

The raw harness records treatment M08 as failed, but the frozen case's rounding policy permits its documented rounding stage. `adjudicated-acceptance.json` applies that existing allowance without changing frozen files, raw results, or the implementation. A separate, unscored supplementary probe confirms the actual rounding values and a publicly forged approval replacing a blocked rejection. The probe runner first had an incorrect repository-relative import path and stopped before running any build; the corrected runner and successful results are preserved. The report shows literal and adjudicated totals and does not infer a skill effect from one execution pair.

The automated `certify` command, overwrite guards, and evidence/script drift checks were added after delivery. They support future paired runs; the original manually assembled launch certificate is retained as historical evidence, including its original script hashes. Early diagnostic mount/TLS failures are summarized here; not every failed diagnostic transcript was retained before the successful diagnostic. The preflight attempts and the successful diagnostic/subject audit records are retained. The final script hashes are separately recorded in `experiment.json`.
