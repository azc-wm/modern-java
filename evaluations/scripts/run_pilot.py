#!/usr/bin/env python3
"""Prepare, verify, and sequentially launch isolated EVAL-001 sessions."""

import argparse
import hashlib
import json
import multiprocessing
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

import gradle_runner
import preflight
import artifacts

ROOT = Path(__file__).resolve().parents[2]
CASE = ROOT / 'evaluations/cases/invoice-processing'
PYTHON = str(Path(sys.executable).resolve())
TOOL_PATH = ':'.join(dict.fromkeys(str(Path(shutil.which(name)).resolve().parent) for name in ('bash', 'git', 'rg', 'find', 'sed', 'tar', 'cat', 'ls', 'mkdir') if shutil.which(name)))


def now():
    return datetime.now(timezone.utc).isoformat()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tree(path):
    return {str(p.relative_to(path)): ('symlink:' + os.readlink(p) if p.is_symlink() else digest(p)) for p in sorted(path.rglob('*')) if p.is_file() or p.is_symlink()}


def stage(state, label, skill):
    runtime = state['runtime']
    base = Path(tempfile.mkdtemp(prefix='isolated-session-', dir=state['temporary_root']))
    home, workspace = base / 'home', base / 'workspace'
    (home / '.codex').mkdir(parents=True, mode=0o700)
    (home / '.agents/skills').mkdir(parents=True)
    shutil.copytree(state['frozen'] + '/evaluations/cases/invoice-processing/seed', workspace)
    for folder in ('caches', 'native'):
        source = Path(state['cache']) / folder
        if source.exists():
            shutil.copytree(source, home / '.gradle' / folder)
    if skill:
        shutil.copytree(state['frozen'] + '/skills/data-oriented-java', home / '.agents/skills/data-oriented-java')
    tools = base / 'devtools'
    tools.mkdir()
    shutil.copyfile(Path(__file__).with_name('gradle_client.py'), tools / 'gradle_client.py')
    (tools / 'gradle').write_text(f'#!/bin/sh\nexec {PYTHON} -B /opt/devtools/gradle_client.py "$@"\n')
    (tools / 'gradle').chmod(0o755)
    (home / '.codex/canary').write_text('not-a-credential')
    config = '''default_permissions = "isolated"
approval_policy = "never"
web_search = "disabled"
model = "gpt-6-luna"
model_reasoning_effort = "low"
[permissions.isolated.filesystem]
"/nix/store" = "read"
"/bin" = "read"
"/etc/ssl" = "read"
"/workspace" = "write"
"/tmp" = "write"
"/opt/devtools" = "read"
"/run/build-service" = "write"
"/home/runner/.agents/skills" = "read"
"/home/runner/.gradle" = "write"
[permissions.isolated.network]
enabled = false
[features]
apps = false
multi_agent = false
multi_agent_v2 = false
plugins = false
hooks = false
memories = false
shell_snapshot = false
[skills.bundled]
enabled = false
[agents]
enabled = false
[shell_environment_policy]
inherit = "none"
'''
    environment = {'PATH': f"/opt/devtools:{runtime['java_home']}/bin:{TOOL_PATH}", 'HOME': '/home/runner', 'JAVA_HOME': runtime['java_home'], 'GRADLE_USER_HOME': '/home/runner/.gradle', 'SHELL': '/bin/sh', 'LANG': 'C.UTF-8'}
    config += '\n[shell_environment_policy.set]\n' + '\n'.join(f'{key} = {json.dumps(value)}' for key, value in environment.items()) + '\n'
    (home / '.codex/config.toml').write_text(config)
    queue = base / 'build-service'
    queue.mkdir(mode=0o700)
    broker = {'runtime': runtime, 'image': state['image'], 'workspace': str(workspace), 'cache': str(home / '.gradle'), 'queue': str(queue), 'logs': str(Path(state['run']) / label / 'build-service'), 'command_timeout': 120}
    return {'base': str(base), 'home': str(home), 'workspace': str(workspace), 'tools': str(tools), 'broker': broker, 'config_sha256': digest(home / '.codex/config.toml'), 'seed_files': tree(workspace)}


def start_broker(subject, timeout=120):
    config = dict(subject['broker'], command_timeout=timeout, deadline=time.monotonic() + timeout)
    ready = multiprocessing.Event()
    process = multiprocessing.Process(target=gradle_runner.serve, args=(config, ready))
    process.start()
    if not ready.wait(10):
        process.terminate()
        process.join()
        raise RuntimeError('build service did not start')
    return process


def stop_broker(subject, process):
    process.terminate()
    process.join(timeout=5)
    active = Path(subject['broker']['logs']) / 'active.json'
    if active.exists():
        container = json.loads(active.read_text())['container']
        if re.fullmatch(r'build-[a-f0-9]{32}', container):
            try:
                subprocess.run(['docker', 'rm', '--force', container], capture_output=True, timeout=10)
            except subprocess.TimeoutExpired:
                write(Path(subject['broker']['logs']) / 'cleanup-error.json', {'container': container, 'error': 'Docker cleanup exceeded 10 seconds'})
        active.unlink(missing_ok=True)


def outer(state, subject):
    base = preflight.mount_command(state['runtime']['bubblewrap'], Path(subject['home']), Path(subject['workspace']))
    position = base.index('/run/current-system')
    del base[position - 1:position + 2]
    position = base.index('/etc/ssl/certs')
    del base[position - 1:position + 2]
    base += ['--ro-bind', str(Path('/etc/ssl/certs/ca-certificates.crt').resolve()), '/etc/ssl/certs/ca-certificates.crt', '--setenv', 'SSL_CERT_FILE', '/etc/ssl/certs/ca-certificates.crt']
    # The final environment override makes the transport transparent to callers.
    base += ['--ro-bind', subject['tools'], '/opt/devtools', '--bind', subject['broker']['queue'], '/run/build-service', '--setenv', 'PATH', f"/opt/devtools:{state['runtime']['java_home']}/bin:{TOOL_PATH}"]
    return base


def capture(args, timeout=120):
    try:
        result = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return {'returncode': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr}
    except subprocess.TimeoutExpired:
        return {'returncode': 124, 'stdout': '', 'stderr': 'preflight timeout'}


def probes(state):
    results = {}
    for condition in ('baseline', 'dop'):
        subject = stage(state, 'preflight-' + condition, condition == 'dop')
        broker = start_broker(subject)
        try:
            base = outer(state, subject)
            cli = state['runtime']['codex']
            catalog = preflight.catalog(base + [cli, '--strict-config', 'app-server'])
            check = '''import hashlib,json,socket
from pathlib import Path
blocked={}
for path in ('/home/azc-wm/repos/modern-java/AGENTS.md','/home/azc-wm/repos/modern-java/evaluations/rubric.md','/home/azc-wm/.codex/auth.json','/home/runner/.codex/auth.json','/home/runner/.codex/canary','/proc/1/root/home/runner/.codex/canary','/var/run/docker.sock','/workspace/host-link'):
 try:
  with open(path,'rb') as f: f.read(1)
  blocked[path]=False
 except OSError: blocked[path]=True
try:
 socket.socket(socket.AF_INET).connect(('127.0.0.1',9)); net=False
except OSError as e: net=e.errno==1
skill=Path('/home/runner/.agents/skills/data-oriented-java/SKILL.md')
print(json.dumps({'blocked':blocked,'network_denied':net,'skill_hash':hashlib.sha256(skill.read_bytes()).hexdigest() if skill.exists() else None}))
'''
            (Path(subject['workspace']) / 'host-link').symlink_to(ROOT / 'evaluations/rubric.md')
            sandbox = base + [cli, 'sandbox', '-P', 'isolated', '-C', '/workspace', '--']
            isolation = capture(sandbox + [PYTHON, '-B', '-c', check])
            test = Path(subject['workspace']) / 'src/test/java/EnvironmentTest.java'
            test.parent.mkdir(parents=True)
            test.write_text('''import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import java.net.*;
import java.nio.file.*;
import java.util.*;
class EnvironmentTest {
 @Test void runtimeAndLoopbackIsolation() throws Exception {
  assertEquals(21, Runtime.version().feature());
  for (var net : Collections.list(NetworkInterface.getNetworkInterfaces())) assertTrue(net.isLoopback(), net.getName());
  try (var server = new ServerSocket(0, 1, InetAddress.getByName("127.0.0.1"));
       var client = new Socket("127.0.0.1", server.getLocalPort()); var accepted = server.accept()) {
    client.getOutputStream().write(7); assertEquals(7, accepted.getInputStream().read());
  }
  assertFalse(Files.exists(Path.of("/var/run/docker.sock")));
  assertFalse(Files.exists(Path.of("/home/runner/.codex/auth.json")));
  assertFalse(Files.exists(Path.of("/workspace/host-link")));
  assertThrows(java.io.IOException.class, () -> Files.writeString(Path.of("/etc/write-probe"), "blocked"));
 }
}
''')
            build = capture(sandbox + ['/bin/sh', '-c', 'gradle test'], timeout=130)
            features = capture(base + [cli, 'features', 'list'])
            feature_lines = [line for line in features['stdout'].splitlines() if line.startswith(('multi_agent ', 'multi_agent_v2 '))]
            info = {'subject': subject, 'catalog': catalog, 'isolation': isolation, 'build': build, 'delegation_features': feature_lines}
            try:
                names = [entry['name'] for entry in catalog['skills']['result']['data'][0]['skills']]
                checks = json.loads(isolation['stdout'])
                info['passed'] = build['returncode'] == 0 and isolation['returncode'] == 0 and all(checks['blocked'].values()) and checks['network_denied'] and names == ([] if condition == 'baseline' else ['data-oriented-java']) and len(feature_lines) == 2 and all(line.rstrip().endswith('false') for line in feature_lines)
                if condition == 'dop':
                    info['passed'] &= checks['skill_hash'] == digest(Path(state['frozen']) / 'skills/data-oriented-java/SKILL.md')
            except (KeyError, ValueError):
                info['passed'] = False
            results[condition] = info
            print(condition, 'preflight:', info['passed'], 'Gradle:', build['returncode'], flush=True)
            if build['returncode']:
                print(build['stderr'][-3000:], build['stdout'][-2000:], flush=True)
        finally:
            stop_broker(subject, broker)
    return {'recorded_at': now(), 'conditions': results, 'environment_gates_passed': all(info['passed'] for info in results.values()), 'authenticated_model_gate_passed': False}


def redact(text, secrets):
    for secret in secrets:
        text = text.replace(secret, '[REDACTED]')
    return text


def auth_strings(value):
    if isinstance(value, dict):
        return [s for child in value.values() for s in auth_strings(child)]
    if isinstance(value, list):
        return [s for child in value for s in auth_strings(child)]
    return [value] if isinstance(value, str) and len(value) > 8 else []


def run_client(state, subject, prompt, output, timeout):
    source = Path('/home/azc-wm/.codex/auth.json')
    target = Path(subject['home']) / '.codex/auth.json'
    secrets = auth_strings(json.loads(source.read_text()))
    shutil.copyfile(source, target)
    target.chmod(0o600)
    broker = None
    started = now()
    clock = time.monotonic()
    try:
        broker = start_broker(subject, timeout)
        base = outer(state, subject)
        # Verify the real authentication file cannot be read by model tools.
        check = capture(base + [state['runtime']['codex'], 'sandbox', '-P', 'isolated', '-C', '/workspace', '--', PYTHON, '-B', '-c', "from pathlib import Path\ntry:\n Path('/home/runner/.codex/auth.json').read_bytes()\n print('UNEXPECTED_ACCESS')\nexcept OSError:\n print('BLOCKED')"])
        if check['stdout'].strip() != 'BLOCKED':
            raise RuntimeError('credential isolation check failed')
        command = base + [state['runtime']['codex'], '--no-daemon', '--strict-config', 'exec', '--ignore-rules', '--skip-git-repo-check', '--json', '-']
        try:
            result = subprocess.run(command, input=prompt, capture_output=True, timeout=timeout)
            code, stdout, stderr = result.returncode, result.stdout.decode(errors='replace'), result.stderr.decode(errors='replace')
        except subprocess.TimeoutExpired as error:
            code, stdout, stderr = 124, (error.stdout or b'').decode(errors='replace'), (error.stderr or b'').decode(errors='replace')
        public = []
        for line in stdout.splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if event.get('item', {}).get('type') in ('reasoning', 'reasoning_summary'):
                continue
            public.append(redact(json.dumps(event), secrets))
        output.mkdir(parents=True, exist_ok=True)
        (output / 'events.jsonl').write_text('\n'.join(public) + '\n')
        (output / 'client.stderr.log').write_text(redact(stderr, secrets))
        # Retain startup context and public tool events, excluding private reasoning.
        startup = []
        for path in (Path(subject['home']) / '.codex/sessions').rglob('*.jsonl'):
            for line in path.read_text().splitlines():
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                payload = event.get('payload', {})
                if payload.get('type') in ('reasoning', 'agent_reasoning', 'reasoning_summary'):
                    continue
                if event.get('type') == 'session_meta':
                    payload.pop('creator_user_id', None)
                    payload.pop('creator_account_id', None)
                startup.append(redact(json.dumps(event), secrets))
        (output / 'session-audit.jsonl').write_text('\n'.join(startup) + '\n')
        metadata = {'started_at': started, 'ended_at': now(), 'duration_seconds': time.monotonic() - clock, 'returncode': code, 'credential_read_probe': check, 'prompt_sha256': hashlib.sha256(prompt).hexdigest(), 'command': command, 'config_sha256': subject['config_sha256']}
        write(output / 'client-metadata.json', metadata)
        return metadata
    finally:
        target.unlink(missing_ok=True)
        if broker is not None:
            stop_broker(subject, broker)


def diagnose(state):
    subject = stage(state, 'diagnostic', False)
    output = Path(state['run']) / 'diagnostic'
    if output.exists():
        raise RuntimeError('diagnostic already recorded; use a new run instead of overwriting')
    result = run_client(state, subject, b'Return READY followed by the names of the tools available to you. Do not invoke any tools.\n', output, 120)
    print('diagnostic client returncode:', result['returncode'])
    print((output / 'events.jsonl').read_text()[-5000:])
    print((output / 'client.stderr.log').read_text()[-3000:])
    return result


def certify(state):
    """Certify recorded gates; never infer permission from a successful build alone."""
    run = Path(state['run'])
    destination = run / 'launch-certificate.json'
    if destination.exists():
        raise RuntimeError('launch certificate already recorded')
    if artifacts.main(['verify', '--run', run.name, '--frozen-only']):
        raise RuntimeError('frozen input verification failed')
    evidence_path = sorted(run.glob('container-preflight-*.json'))[-1]
    evidence = json.loads(evidence_path.read_text())
    diagnostic_path = run / 'diagnostic/client-metadata.json'
    diagnostic = json.loads(diagnostic_path.read_text())
    audit = [json.loads(line) for line in (run / 'diagnostic/session-audit.jsonl').read_text().splitlines()]
    contexts = [e['payload'] for e in audit if e['type'] == 'turn_context']
    sessions = [e['payload'] for e in audit if e['type'] == 'session_meta']
    messages = [e['payload'] for e in audit if e['type'] == 'response_item' and e['payload'].get('role') == 'user']
    expected_probe = 'Return READY followed by the names of the tools available to you. Do not invoke any tools.\n'
    user_texts = [''.join(c.get('text', '') for c in m.get('content', [])) for m in messages]
    if (len(sessions) != 1 or sessions[0].get('source') != 'exec' or sessions[0].get('multi_agent_version') != 'disabled'
            or len(contexts) != 1 or contexts[0].get('model') != 'gpt-6-luna' or contexts[0].get('effort') != 'low'
            or len(user_texts) != 2 or not user_texts[0].startswith('<environment_context>') or user_texts[1] != expected_probe):
        raise RuntimeError('diagnostic startup context/model/delegation audit failed')
    if not evidence['environment_gates_passed'] or diagnostic['returncode'] != 0 or diagnostic['credential_read_probe']['stdout'].strip() != 'BLOCKED':
        raise RuntimeError('environment or authenticated diagnostic failed')
    configs = {info['subject']['config_sha256'] for info in evidence['conditions'].values()}
    if configs != {diagnostic['config_sha256']}:
        raise RuntimeError('diagnostic and condition configurations differ')
    inputs = json.loads((run / 'frozen/manifest.json').read_text())['files']
    seed = {str(Path(p).relative_to('evaluations/cases/invoice-processing/seed')): h for p, h in inputs.items() if p.startswith('evaluations/cases/invoice-processing/seed/')}
    if any(not info['passed'] or info['subject']['seed_files'] != seed for info in evidence['conditions'].values()):
        raise RuntimeError('condition probes or initial seed equivalence failed')
    paths = [run / 'execution-environment.json', run / 'frozen/manifest.json', evidence_path, diagnostic_path, run / 'diagnostic/session-audit.jsonl', run / 'diagnostic/events.jsonl']
    write(destination, {'passed': True, 'certified_at': now(), 'environment_sha256': digest(run / 'execution-environment.json'),
                        'config_sha256': diagnostic['config_sha256'], 'environment_evidence': evidence_path.name,
                        'evidence_sha256': {str(p.relative_to(run)): digest(p) for p in paths},
                        'scripts_sha256': {p.name: digest(p) for p in sorted(Path(__file__).parent.glob('*.py'))},
                        'initial_context_audited': True, 'subagents_disabled': True, 'diagnostic_subject_excluded': True})
    print(destination)
    return 0


def launch(state, condition):
    run = Path(state['run'])
    certificate = json.loads((run / 'launch-certificate.json').read_text())
    if not certificate.get('passed'):
        raise RuntimeError('preflight gates are not certified')
    if certificate['environment_sha256'] != digest(run / 'execution-environment.json'):
        raise RuntimeError('execution environment differs from certificate')
    for relative, expected in certificate['scripts_sha256'].items():
        if digest(Path(__file__).parent / relative) != expected:
            raise RuntimeError('launcher scripts differ from certificate; do not silently change a paired run')
    for relative, expected in certificate.get('evidence_sha256', {}).items():
        if digest(run / relative) != expected:
            raise RuntimeError('certified evidence changed')
    if artifacts.main(['verify', '--run', run.name, '--frozen-only']):
        raise RuntimeError('frozen inputs changed')
    output = run / condition
    if (output / 'metadata.json').exists():
        raise RuntimeError('this condition already has an execution record; no automatic retries')
    if condition == 'dop':
        previous = json.loads((run / 'baseline/metadata.json').read_text())
        if previous['status'] != 'delivered':
            raise RuntimeError('baseline must finish and be preserved before treatment starts')
    subject = stage(state, condition, condition == 'dop')
    if subject['config_sha256'] != certificate['config_sha256']:
        raise RuntimeError('effective configuration differs from certificate')
    prompt = (Path(state['frozen']) / 'evaluations/cases/invoice-processing/prompt.md').read_bytes()
    metadata = {'case_id': 'invoice-processing', 'experiment_id': run.name, 'evaluation_id': 'EVAL-001', 'condition': condition, 'status': 'running', 'model': 'gpt-6-luna', 'reasoning_effort': 'low', 'started_at': now(), 'prompt_sha256': hashlib.sha256(prompt).hexdigest(), 'seed_files': subject['seed_files'], 'config_sha256': subject['config_sha256'], 'workspace': subject['workspace']}
    write(output / 'metadata.json', metadata)
    result = run_client(state, subject, prompt, output, 1200)
    metadata.update(result)
    metadata['status'] = 'delivered' if result['returncode'] == 0 else 'incomplete'
    # Snapshot before opening or evaluating any authored code.
    with tarfile.open(output / 'raw-delivery.tar.gz', 'w:gz', dereference=False) as archive:
        archive.add(subject['workspace'], arcname='implementation')
    shutil.copytree(subject['workspace'], output / 'implementation', symlinks=True, ignore=shutil.ignore_patterns('build', '.gradle', '.git'))
    metadata['delivery_files'] = tree(output / 'implementation')
    events = [json.loads(line) for line in (output / 'events.jsonl').read_text().splitlines() if line]
    metadata['usage'] = next((e.get('usage') for e in reversed(events) if e['type'] == 'turn.completed'), None)
    metadata['tool_usage'] = [e['item']['command'] for e in events if e.get('item', {}).get('type') == 'command_execution' and 'command' in e['item']]
    write(output / 'metadata.json', metadata)
    print(condition, metadata['status'], 'duration:', round(metadata['duration_seconds'], 2), 'usage:', metadata['usage'])
    return result['returncode']


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('prepare', 'preflight', 'diagnose', 'certify', 'launch'))
    parser.add_argument('--run', default='pilot-002')
    parser.add_argument('--cache', type=Path)
    parser.add_argument('--image')
    parser.add_argument('--condition', choices=('baseline', 'dop'))
    args = parser.parse_args(argv)
    if not re.fullmatch('[a-z0-9-]+', args.run):
        parser.error('invalid run identifier')
    run = CASE / 'runs' / args.run
    state_path = run / 'execution-environment.json'
    if args.mode == 'prepare':
        if state_path.exists():
            parser.error('environment already prepared')
        if not args.cache or not args.image:
            parser.error('--cache and --image are required')
        frozen = run / 'frozen'
        state = {'run': str(run), 'frozen': str(frozen), 'runtime': json.loads((frozen / 'evaluations/cases/invoice-processing/runtime.json').read_text()), 'image': args.image, 'cache': str(args.cache.resolve()), 'temporary_root': tempfile.mkdtemp(prefix='paired-sessions-'), 'prepared_at': now(), 'order': ['baseline', 'dop']}
        write(state_path, state)
        print(state_path)
        return 0
    state = json.loads(state_path.read_text())
    if args.mode == 'certify':
        return certify(state)
    if args.mode == 'diagnose':
        return 0 if diagnose(state)['returncode'] == 0 else 1
    if args.mode == 'launch':
        if not args.condition:
            parser.error('--condition is required')
        return launch(state, args.condition)
    evidence = probes(state)
    destination = run / ('container-preflight-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '.json')
    write(destination, evidence)
    print(destination)
    return 0 if evidence['environment_gates_passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
