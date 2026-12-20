"""Reproduce the two explicitly unscored post-delivery observations on a copy."""

import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parents[1]
ROOT = HERE.parents[6]
sys.path.insert(0, str(ROOT / 'evaluations/scripts'))
import gradle_runner
import run_pilot as pilot

output = Path(sys.argv[1]).resolve()
if output.exists():
    raise SystemExit('Choose a fresh output directory')
state = json.loads((RUN / 'execution-environment.json').read_text())
root = Path(tempfile.mkdtemp(prefix='observation-copy-'))
delivery = HERE.parent / 'implementation'
before = pilot.tree(delivery)
shutil.copytree(delivery, root / 'project')
shutil.copytree(HERE, root / 'acceptance')
cache = root / 'cache'
cache.mkdir()
for name in ('caches', 'native'):
    if (Path(state['cache']) / name).exists():
        shutil.copytree(Path(state['cache']) / name, cache / name)
response = gradle_runner.execute({'runtime': state['runtime'], 'image': state['image'], 'workspace': str(root), 'cache': str(cache), 'logs': str(output), 'command_timeout': 120}, {'args': ['-p', 'project', 'test', '--rerun-tasks', '-I', '/workspace/acceptance/init.gradle'], 'cwd': '.'})
pilot.write(output / 'result.json', dict(response, delivered_code_unchanged=before == pilot.tree(delivery)))
reports = root / 'project/build/test-results/test'
if reports.exists():
    shutil.copytree(reports, output / 'junit-xml', ignore=shutil.ignore_patterns('binary'))
print(response['stdout'][-2000:])
print(response['stderr'][-1000:])
raise SystemExit(response['returncode'])
