#!/usr/bin/env python3
"""Probe local isolation capabilities; never start an implementation agent."""

import argparse
import json
import os
import selectors
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "evaluations/cases/invoice-processing/runs/pilot-001"
PYTHON = Path(sys.executable).resolve()


def command(args, env=None):
    try:
        result = subprocess.run([str(x) for x in args], capture_output=True, text=True, timeout=30, env=env)
        return {"argv": [str(x) for x in args], "returncode": result.returncode, "stdout": result.stdout, "stderr": result.stderr}
    except (OSError, subprocess.TimeoutExpired) as error:
        return {"argv": [str(x) for x in args], "returncode": None, "error": str(error)}


def mount_command(bwrap, home, workspace):
    args = [bwrap, "--unshare-all", "--share-net", "--die-with-parent", "--new-session"]
    for path in ("/nix/store", "/run/current-system", "/bin/sh"):
        args += ["--ro-bind", path, path]
    for path in ("/etc/ssl/certs", "/etc/resolv.conf", "/etc/hosts"):
        if Path(path).exists():
            args += ["--ro-bind", path, path]
    args += ["--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp", "--bind", str(home), "/home/runner", "--bind", str(workspace), "/workspace", "--chdir", "/workspace", "--clearenv"]
    runtime = json.loads((ROOT / "evaluations/cases/invoice-processing/runtime.json").read_text())
    environment = {"HOME": "/home/runner", "CODEX_HOME": "/home/runner/.codex", "PATH": f"{runtime['java_home']}/bin:{runtime['gradle_home']}/bin:/run/current-system/sw/bin", "JAVA_HOME": runtime["java_home"], "GRADLE_USER_HOME": "/home/runner/.gradle", "SHELL": "/bin/sh", "LANG": "C.UTF-8"}
    for key, value in environment.items():
        args += ["--setenv", key, value]
    return args


def catalog(args):
    """Use local app-server discovery without starting a thread or model turn."""
    process = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    selector = selectors.DefaultSelector()
    selector.register(process.stdout, selectors.EVENT_READ)

    def request(identifier, method, params):
        process.stdin.write(json.dumps({"id": identifier, "method": method, "params": params}) + "\n")
        process.stdin.flush()
        # A local response should arrive promptly; never wait for model work here.
        import time
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            if not selector.select(timeout=1):
                continue
            line = process.stdout.readline()
            if not line:
                raise RuntimeError("app-server closed before discovery response")
            response = json.loads(line)
            if response.get("id") == identifier:
                return response
        raise RuntimeError("app-server discovery timed out")

    try:
        initialized = request(1, "initialize", {"clientInfo": {"name": "eval_preflight", "version": "1.0"}, "capabilities": {"experimentalApi": True}})
        process.stdin.write('{"method":"initialized"}\n')
        process.stdin.flush()
        skills = request(2, "skills/list", {"cwds": ["/workspace"], "forceReload": True})
        return {"initialize": initialized, "skills": skills}
    except (OSError, RuntimeError, ValueError) as error:
        return {"error": str(error)}
    finally:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
        selector.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bwrap", default=shutil.which("bwrap"))
    parser.add_argument("--gradle-cache", type=Path, help="cache prepared from the neutral seed, not a personal Gradle home")
    args = parser.parse_args(argv)
    codex = shutil.which("codex")
    if codex:
        codex = str(Path(codex).resolve())
    evidence = {"recorded_at": datetime.now(timezone.utc).isoformat(), "implementation_started": False, "native_subagents": {"filesystem_isolation": False, "evidence": "collaboration tools share the coordinator filesystem; fork_turns=none does not restrict filesystem access"}, "codex": command([codex, "--version"]) if codex else None, "tools": {key: shutil.which(key) for key in ("codex", "unshare", "java", "gradle", "bwrap")}, "probes": {}, "certified_for_execution": False}
    if args.bwrap and codex:
        temporary = Path(tempfile.mkdtemp(prefix="eval-preflight-"))
        evidence["temporary_workspace"] = str(temporary)
        for condition in ("baseline", "dop"):
            home = temporary / condition / "home"
            workspace = temporary / condition / "workspace"
            (home / ".codex").mkdir(parents=True, mode=0o700)
            workspace.mkdir()
            shutil.copytree(ROOT / "evaluations/cases/invoice-processing/seed", workspace, dirs_exist_ok=True)
            if args.gradle_cache:
                for directory in ("caches", "native"):
                    source = args.gradle_cache / directory
                    if source.exists():
                        shutil.copytree(source, home / ".gradle" / directory)
            (home / ".codex/credential-canary").write_text("not-a-credential")
            config = '''default_permissions = "eval"
approval_policy = "never"
web_search = "disabled"
[permissions.eval.filesystem]
"/nix/store" = "read"
"/bin" = "read"
"/run/current-system" = "read"
"/etc/ssl" = "read"
"/workspace" = "write"
"/tmp" = "write"
"/home/runner/.agents/skills" = "read"
"/home/runner/.gradle" = "write"
[permissions.eval.network]
enabled = false
[features]
multi_agent = false
multi_agent_v2 = false
plugins = false
hooks = false
memories = false
shell_snapshot = false
[skills.bundled]
enabled = false
'''
            (home / ".codex/config.toml").write_text(config)
            (home / ".agents/skills").mkdir(parents=True, exist_ok=True)
            (workspace / "host-link").symlink_to(ROOT / "evaluations/rubric.md")
            if condition == "dop":
                destination = home / ".agents/skills/data-oriented-java"
                destination.parent.mkdir(parents=True, exist_ok=True)
                frozen = RUN / "frozen/skills/data-oriented-java"
                shutil.copytree(frozen if frozen.exists() else ROOT / "skills/data-oriented-java", destination)
            base = mount_command(args.bwrap, home, workspace)
            probe = '''import hashlib, json, socket
from pathlib import Path
blocked = {}
for path in ('/home/azc-wm/repos/modern-java/AGENTS.md', '/home/azc-wm/.codex/skills', '/home/azc-wm/repos/modern-java/evaluations/rubric.md', '/proc/1/root/home/azc-wm', '/home/runner/.codex/credential-canary', '/proc/1/root/home/runner/.codex/credential-canary', '/workspace/host-link'):
    try:
        with open(path, 'rb') as stream: stream.read(1)
        blocked[path] = False
    except (OSError, PermissionError): blocked[path] = True
Path('/workspace/probe-write').write_text('allowed')
Path('/workspace/probe-write').unlink()
try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('127.0.0.1', 9))
    network = 'unexpected connection'
except OSError as error:
    network = {'errno': error.errno, 'message': str(error)}
skill = Path('/home/runner/.agents/skills/data-oriented-java/SKILL.md')
print(json.dumps({'read_blocked': blocked, 'workspace_write': True, 'network_probe': network, 'skill_sha256': hashlib.sha256(skill.read_bytes()).hexdigest() if skill.exists() else None}))
'''
            evidence["probes"][condition] = {
                "private_root": command(base + [str(PYTHON), "-B", "-c", "from pathlib import Path; print(Path('/home/azc-wm').exists())"]),
                "tool_sandbox": command(base + [codex, "sandbox", "-P", "eval", "-C", "/workspace", "--", str(PYTHON), "-B", "-c", probe]),
            }
            # Only local skill discovery; no thread/start or turn/start request.
            evidence["probes"][condition]["discovery"] = catalog(base + [codex, "--strict-config", "app-server"])
            features = command(base + [codex, "features", "list"])
            evidence["probes"][condition]["delegation_features"] = {"returncode": features["returncode"], "lines": [line for line in features.get("stdout", "").splitlines() if line.startswith(("multi_agent ", "multi_agent_v2 "))], "stderr": features.get("stderr")}
            if args.gradle_cache:
                test = workspace / "src/test/java/EnvironmentTest.java"
                test.parent.mkdir(parents=True)
                test.write_text('import org.junit.jupiter.api.Test; import static org.junit.jupiter.api.Assertions.assertEquals; class EnvironmentTest { @Test void java21() { assertEquals(21, Runtime.version().feature()); } }\n')
                evidence["probes"][condition]["gradle_test"] = command(base + [codex, "sandbox", "-P", "eval", "-C", "/workspace", "--", "/bin/sh", "-c", "gradle --offline --no-daemon test"])
        evidence["limitations"] = ["Preliminary probes do not certify every protocol gate.", "No model invocation or implementation execution performed."]
    else:
        evidence["limitations"] = ["bubblewrap or Codex not found; no isolated candidate probed."]
    RUN.mkdir(parents=True, exist_ok=True)
    output = RUN / "preflight.json"
    if output.exists():
        output = RUN / ("preflight-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + ".json")
    output.write_text(json.dumps(evidence, indent=2) + "\n")
    print(output)
    for condition, probes in evidence["probes"].items():
        print(condition, "sandbox return code:", probes["tool_sandbox"]["returncode"], "discovery:", json.dumps(probes["discovery"]))
        if "gradle_test" in probes:
            print(condition, "isolated Gradle/JUnit return code:", probes["gradle_test"]["returncode"])
    print("Preliminary evidence only; certified_for_execution=false. Inspect the complete protocol gates before launching.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
