#!/usr/bin/env python3
"""Freeze or verify EVAL-001 inputs without third-party dependencies."""

import argparse
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CASE = ROOT / "evaluations/cases/invoice-processing"
RUN = CASE / "runs/pilot-001"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs():
    files = [ROOT / "evaluations/protocol.md", ROOT / "evaluations/rubric.md"]
    files += [CASE / name for name in ("README.md", "prompt.md", "acceptance/scenarios.md", "acceptance/expected-results.md")]
    files += sorted((ROOT / "skills/data-oriented-java").rglob("*"))
    files += sorted((CASE / "seed").rglob("*"))
    files += [CASE / "runtime.json"]
    return [p for p in files if p.is_file()]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("freeze", "verify"))
    parser.add_argument("--run", help="run identifier; defaults to pilot-001")
    parser.add_argument("--from-run", help="copy frozen inputs from an earlier run instead of current sources")
    parser.add_argument("--frozen-only", action="store_true", help="verify archived inputs without comparing current sources")
    args = parser.parse_args(argv)
    for identifier in (args.run, args.from_run):
        if identifier and (not identifier.replace("-", "").isalnum() or "/" in identifier):
            parser.error("invalid run identifier")
    run = CASE / "runs" / args.run if args.run else RUN
    run_id = args.run or "pilot-001"
    manifest = run / "frozen/manifest.json"
    if args.mode == "freeze":
        if manifest.exists():
            parser.error("already frozen; use verify or create a new run instead of overwriting")
        parent = None
        if args.from_run:
            parent_path = CASE / "runs" / args.from_run / "frozen/manifest.json"
            parent = json.loads(parent_path.read_text())
            sources = []
            for relative, expected in parent["files"].items():
                path = Path(relative)
                if path.is_absolute() or ".." in path.parts:
                    parser.error("unsafe parent manifest path")
                source = parent_path.parent / path
                if source.is_symlink() or sha256(source) != expected:
                    parser.error(f"parent snapshot differs: {relative}")
                sources.append((source, relative))
        else:
            sources = [(source, source.relative_to(ROOT).as_posix()) for source in inputs()]
        files = {}
        for source, relative in sources:
            if source.is_symlink():
                parser.error(f"symlink input is not supported: {source}")
            target = manifest.parent / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            files[relative] = sha256(target)
        data = {"experiment": "EVAL-001", "run": run_id, "frozen_at": datetime.now(timezone.utc).isoformat(), "algorithm": "sha256", "files": files}
        if parent:
            data["derived_from"] = {"run": args.from_run, "manifest_sha256": sha256(parent_path)}
        manifest.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
        print(f"Frozen {len(files)} inputs: {manifest.relative_to(ROOT)}")
        return 0
    if not manifest.exists():
        parser.error("inputs are not frozen")
    data = json.loads(manifest.read_text())
    problems = []
    actual_frozen = {p.relative_to(manifest.parent).as_posix() for p in manifest.parent.rglob('*') if (p.is_file() or p.is_symlink()) and p != manifest}
    if actual_frozen != set(data['files']):
        problems.append('frozen input file set differs from manifest')
    current = {p.relative_to(ROOT).as_posix() for p in inputs()} if not args.frozen_only else set(data["files"])
    if current != set(data["files"]):
        problems.append("current input file set differs from freeze")
    for relative, expected in data["files"].items():
        path = Path(relative)
        if path.is_absolute() or ".." in path.parts:
            parser.error("unsafe manifest path")
        bases = [("frozen", manifest.parent)] if args.frozen_only else [("source", ROOT), ("frozen", manifest.parent)]
        for label, base in bases:
            candidate = base / path
            if not candidate.is_file() or candidate.is_symlink() or sha256(candidate) != expected:
                problems.append(f"{label} mismatch: {relative}")
    for problem in problems:
        print(problem)
    if not problems:
        print(f"Verified {len(data['files'])} inputs ({'snapshot only' if args.frozen_only else 'snapshot and sources'}).")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
