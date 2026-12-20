#!/usr/bin/env python3
"""A fixed Gradle-only mailbox service owned by the coordinator."""

import argparse
import io
import json
import os
import re
import selectors
import stat
import subprocess
import tarfile
import tempfile
import time
import uuid
from pathlib import Path, PurePosixPath


def validate_request(request):
    if not isinstance(request, dict) or set(request) != {'args', 'cwd'}:
        raise ValueError('expected Gradle arguments and a relative working directory')
    args, cwd = request['args'], request['cwd']
    if not isinstance(args, list) or len(args) > 128 or any(not isinstance(arg, str) or '\x00' in arg or len(arg) > 8192 for arg in args):
        raise ValueError('invalid Gradle arguments')
    if '--daemon' in args or any(arg.startswith('-Dorg.gradle.daemon=true') for arg in args):
        raise ValueError('persistent Gradle daemons are unavailable')
    if not isinstance(cwd, str) or '\x00' in cwd or PurePosixPath(cwd).is_absolute() or '..' in PurePosixPath(cwd).parts:
        raise ValueError('working directory must stay within /workspace')
    return args, str(PurePosixPath('/workspace') / cwd)


def container_command(config, args, cwd, name):
    runtime = config['runtime']
    return ['docker', 'run', '--rm', '--name', name, '--network', 'none', '--read-only', '--cap-drop', 'ALL', '--security-opt', 'no-new-privileges', '--user', f'{os.getuid()}:{os.getgid()}', '--pids-limit', '256', '--memory', '2g', '--cpus', '2',
            '--mount', 'type=bind,src=/nix/store,dst=/nix/store,readonly',
            '--mount', f"type=bind,src={config['workspace']},dst=/workspace",
            '--mount', f"type=bind,src={config['cache']},dst=/gradle-cache",
            '--tmpfs', '/tmp:rw,mode=1777', '--tmpfs', f'/home/runner:rw,uid={os.getuid()},gid={os.getgid()}',
            '--workdir', cwd, '--env', 'HOME=/home/runner', '--env', 'GRADLE_USER_HOME=/gradle-cache',
            '--env', f"JAVA_HOME={runtime['java_home']}", '--env', f"PATH={runtime['java_home']}/bin:{runtime['gradle_home']}/bin:/bin", config['image'], runtime['gradle_home'] + '/bin/gradle', *args, '--offline', '--no-daemon']


def build_image(runtime):
    archive = io.BytesIO()
    with tarfile.open(fileobj=archive, mode='w') as tar:
        for directory in ('bin', 'etc', 'home', 'home/runner', 'workspace', 'gradle-cache', 'tmp', 'nix', 'nix/store'):
            entry = tarfile.TarInfo(directory)
            entry.type = tarfile.DIRTYPE
            entry.mode = 0o755 if directory != 'tmp' else 0o1777
            tar.addfile(entry)
        shell = Path('/bin/sh').resolve()
        entry = tarfile.TarInfo('bin/sh')
        entry.type = tarfile.SYMTYPE
        entry.linkname = str(shell)
        entry.mode = 0o755
        tar.addfile(entry)
        for name, value in {'etc/passwd': f'runner:x:{os.getuid()}:{os.getgid()}:runner:/home/runner:/bin/sh\n', 'etc/group': f'runner:x:{os.getgid()}:\n'}.items():
            data = value.encode()
            entry = tarfile.TarInfo(name)
            entry.mode = 0o644
            entry.size = len(data)
            tar.addfile(entry, io.BytesIO(data))
    result = subprocess.run(['docker', 'image', 'import', '-', 'modern-java-gradle-runtime:eval001'], input=archive.getvalue(), capture_output=True, check=True)
    return result.stdout.decode().strip()


def execute(config, request):
    args, cwd = validate_request(request)
    name = 'build-' + uuid.uuid4().hex
    timeout = min(config.get('command_timeout', 120), max(1, config.get('deadline', time.monotonic() + 120) - time.monotonic()))
    command = container_command(config, args, cwd, name)
    active = Path(config['logs']) / 'active.json'
    active.parent.mkdir(parents=True, exist_ok=True)
    active.write_text(json.dumps({'container': name}))
    started = time.monotonic()
    try:
        result = bounded_run(command, timeout)
        response = {'returncode': result.returncode, 'stdout': result.stdout[-16_000_000:], 'stderr': result.stderr[-16_000_000:]}
        # Docker setup errors can contain host paths. Keep them out of agent output.
        if result.returncode in (125, 126, 127):
            response = {'returncode': 125, 'stdout': '', 'stderr': 'The isolated build environment could not start.\n'}
    except subprocess.TimeoutExpired:
        result = None
        response = {'returncode': 124, 'stdout': '', 'stderr': 'The isolated build exceeded its time limit.\n'}
    finally:
        try:
            subprocess.run(['docker', 'rm', '--force', name], capture_output=True, timeout=10)
        except subprocess.TimeoutExpired:
            response = {'returncode': 125, 'stdout': '', 'stderr': 'The isolated build cleanup did not complete within its deadline.\n'}
        active.unlink(missing_ok=True)
    record = {'command': command, 'duration_seconds': time.monotonic() - started, 'response': response, 'docker_stderr': result.stderr if result is not None else None}
    logs = Path(config['logs'])
    logs.mkdir(parents=True, exist_ok=True)
    (logs / (name + '.json')).write_text(json.dumps(record, indent=2) + '\n')
    return response


def serve(config, ready=None):
    queue = Path(config['queue'])
    queue.mkdir(mode=0o700, exist_ok=True)
    if ready:
        ready.set()
    while True:
        for request in sorted(queue.glob('*.request')):
            if not re.fullmatch(r'[a-f0-9]{32}\.request', request.name):
                continue
            try:
                data = read_request(request)
                response = execute(config, data)
            except (ValueError, OSError) as error:
                response = {'returncode': 2, 'stdout': '', 'stderr': f'Invalid build request: {type(error).__name__}\n'}
            try:
                try:
                    request.unlink(missing_ok=True)
                except IsADirectoryError:
                    os.replace(request, queue / (uuid.uuid4().hex + '.rejected'))
                with tempfile.NamedTemporaryFile(mode='w', dir=queue, delete=False) as temporary:
                    json.dump(response, temporary)
                # Atomic replacement replaces a hostile symlink rather than following it.
                os.replace(temporary.name, request.with_suffix('.response'))
            except OSError:
                # A hostile request/response path must not stop other requests.
                continue
        time.sleep(0.05)


def read_request(path):
    descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    if not stat.S_ISREG(os.fstat(descriptor).st_mode):
        os.close(descriptor)
        raise ValueError('request must be a regular file')
    with os.fdopen(descriptor, 'rb') as stream:
        data = stream.read(65537)
    if len(data) > 65536:
        raise ValueError('request is too large')
    return json.loads(data)


def bounded_run(command, timeout, limit=16_000_000):
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    streams = selectors.DefaultSelector()
    streams.register(process.stdout, selectors.EVENT_READ, 'stdout')
    streams.register(process.stderr, selectors.EVENT_READ, 'stderr')
    buffers = {'stdout': bytearray(), 'stderr': bytearray()}
    deadline = time.monotonic() + timeout
    limited = False
    try:
        while streams.get_map():
            if time.monotonic() >= deadline:
                raise subprocess.TimeoutExpired(command, timeout)
            for key, _ in streams.select(timeout=min(0.1, max(0, deadline - time.monotonic()))):
                data = os.read(key.fileobj.fileno(), 65536)
                if not data:
                    streams.unregister(key.fileobj)
                    continue
                remaining = limit - sum(map(len, buffers.values()))
                buffers[key.data].extend(data[:remaining])
                if len(data) > remaining:
                    limited = True
                    process.kill()
                    break
            if limited:
                break
        code = process.wait(timeout=max(0.1, deadline - time.monotonic()))
        if limited:
            code = 125
            buffers['stderr'].extend(b'\nBuild output exceeded the recorded limit.\n')
        return subprocess.CompletedProcess(command, code, buffers['stdout'].decode(errors='replace'), buffers['stderr'].decode(errors='replace'))
    finally:
        if process.poll() is None:
            process.kill()
            process.wait(timeout=5)
        streams.close()
        process.stdout.close()
        process.stderr.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('build-image', 'serve'))
    parser.add_argument('config', type=Path)
    args = parser.parse_args()
    config = json.loads(args.config.read_text())
    if args.mode == 'build-image':
        print(build_image(config))
    else:
        serve(config)


if __name__ == '__main__':
    main()
