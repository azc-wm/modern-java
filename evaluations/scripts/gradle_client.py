#!/usr/bin/env python3
"""Forward the current Gradle invocation to the isolated build service."""

import json
import os
import sys
import time
import uuid
from pathlib import Path


def main():
    cwd = os.path.relpath(os.getcwd(), '/workspace')
    queue = Path('/run/build-service')
    identifier = uuid.uuid4().hex
    pending = queue / (identifier + '.pending')
    pending.write_text(json.dumps({'args': sys.argv[1:], 'cwd': cwd}))
    pending.rename(queue / (identifier + '.request'))
    response = queue / (identifier + '.response')
    deadline = time.monotonic() + 1200
    while not response.exists():
        if time.monotonic() > deadline:
            sys.stderr.write('The isolated build service did not respond.\n')
            return 124
        time.sleep(0.05)
    result = json.loads(response.read_text())
    response.unlink()
    sys.stdout.write(result.get('stdout', ''))
    sys.stderr.write(result.get('stderr', ''))
    return result['returncode']


if __name__ == '__main__':
    raise SystemExit(main())
