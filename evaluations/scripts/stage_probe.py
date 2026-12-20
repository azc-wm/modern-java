"""Stage a neutral task and a separate native skill catalog. Does not launch agents."""
import argparse
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]
EVAL = ROOT / "evaluations"
PROBES = EVAL / "probes"
V1 = "b7a3bb76a56acb56d72179ed8d9a1b15b1d18095"
V2 = "117dcf378b17b634d744501893fdf80519b3e093"
ARCH = {"boundary-safe", "boundary-broken", "dependency-cycle", "persistence-leakage", "unnecessary-abstraction"}
IDIOMS = {"duplicate-normalization", "stream-effects"}


def stage(case, condition, target):
    skill = ("java-architecture" if case in ARCH else
             "java-idioms" if case in IDIOMS else "data-oriented-java")
    source = ROOT / "skills" / skill
    revision = None
    if condition == "v1" and case in IDIOMS:
        raise ValueError("No published v1 for java-idioms")
    if condition == "v1" and case not in ARCH:
        source = EVAL / "cases/invoice-processing/runs/pilot-002/frozen/skills" / skill
    elif condition in ("v1", "v2"):
        revision = V1 if condition == "v1" else V2
        subprocess.run(["git", "cat-file", "-e", f"{revision}:skills/{skill}"], cwd=ROOT, check=True)
    elif condition not in ("baseline", "v2.1"):
        raise ValueError("Unknown condition")
    target.mkdir(parents=True, exist_ok=False)
    try:
        workspace = target / "workspace"
        workspace.mkdir()
        for name in ("Example.java", "prompt.md"):
            shutil.copyfile(PROBES / case / name, workspace / name)
        catalog = target / "skills"
        catalog.mkdir()
        if revision:
            paths = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", revision,
                                             f"skills/{skill}"], cwd=ROOT, text=True)
            for path in paths.splitlines():
                dest = target / path
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT))
        elif condition != "baseline":
            shutil.copytree(source, catalog / skill)
    except Exception:
        shutil.rmtree(target)
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=sorted(p.name for p in PROBES.iterdir() if p.is_dir()))
    parser.add_argument("condition", choices=["baseline", "v1", "v2", "v2.1"])
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    stage(args.case, args.condition, args.target)
