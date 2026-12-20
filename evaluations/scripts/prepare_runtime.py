#!/usr/bin/env python3
"""Prepare an isolated Gradle dependency cache from the neutral seed only."""

import argparse
import json
import os
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CASE = ROOT / "evaluations/cases/invoice-processing"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", required=True, type=Path, help="new directory outside the repository")
    parser.add_argument("--run", help="use a run's frozen seed and toolchain")
    args = parser.parse_args(argv)
    directory = args.directory.resolve()
    if directory == ROOT or ROOT in directory.parents:
        parser.error("runtime preparation must be outside the repository")
    if directory.exists():
        parser.error("refusing to overwrite an existing runtime directory")
    source = CASE / "runs" / args.run / "frozen/evaluations/cases/invoice-processing" if args.run else CASE
    runtime = json.loads((source / "runtime.json").read_text())
    directory.mkdir(parents=True)
    shutil.copytree(source / "seed", directory / "seed")
    resolver = directory / "resolve.gradle"
    resolver.write_text("allprojects { tasks.register('resolveEvalDependencies') { doLast { [configurations.testCompileClasspath, configurations.testRuntimeClasspath].each { it.files.each { println it.name } } } } }\n")
    smoke = directory / 'seed/src/test/java/EnvironmentTest.java'
    smoke.parent.mkdir(parents=True)
    smoke.write_text('import org.junit.jupiter.api.Test; import static org.junit.jupiter.api.Assertions.assertEquals; class EnvironmentTest { @Test void java21() { assertEquals(21, Runtime.version().feature()); } }\n')
    env = dict(os.environ, JAVA_HOME=runtime["java_home"], GRADLE_USER_HOME=str(directory / "cache"))
    command = [runtime["gradle_home"] + "/bin/gradle", "--no-daemon", "-p", str(directory / "seed"), "-I", str(resolver), "resolveEvalDependencies", "test"]
    result = subprocess.run(command, env=env, capture_output=True, text=True, timeout=180)
    (directory / "prepare.stdout.log").write_text(result.stdout)
    (directory / "prepare.stderr.log").write_text(result.stderr)
    metadata = {"recorded_at": datetime.now(timezone.utc).isoformat(), "directory": str(directory), "command": command, "returncode": result.returncode, "stdout": result.stdout, "stderr": result.stderr, "note": "Neutral dependency preparation and Java-version JUnit smoke test outside the agent sandbox. Smoke source is not part of subject seed."}
    (directory / "preparation.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(directory / "preparation.json")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
