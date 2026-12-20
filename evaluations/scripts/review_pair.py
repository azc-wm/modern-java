#!/usr/bin/env python3
"""Request a separate condition-blinded, read-only qualitative review."""

import json
import argparse
import re
import secrets
import shutil
from pathlib import Path

import run_pilot as pilot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', default='pilot-002')
    args = parser.parse_args()
    if not re.fullmatch('[a-z0-9-]+', args.run):
        parser.error('invalid run identifier')
    run = pilot.CASE / 'runs' / args.run
    if (run / 'independent-review').exists() or (run / 'review-mapping.json').exists():
        parser.error('independent review already recorded; do not overwrite')
    state = json.loads((run / 'execution-environment.json').read_text())
    subject = pilot.stage(state, 'independent-review', False)
    workspace = Path(subject['workspace'])
    for path in workspace.iterdir():
        path.unlink()
    conditions = ['baseline', 'dop']
    if secrets.randbelow(2):
        conditions.reverse()
    mapping = dict(zip(('X', 'Y'), conditions))
    for label, condition in mapping.items():
        shutil.copytree(run / condition / 'implementation', workspace / label, symlinks=True)
    shutil.copyfile(run / 'frozen/evaluations/rubric.md', workspace / 'rubric.md')
    shutil.copyfile(run / 'frozen/evaluations/cases/invoice-processing/prompt.md', workspace / 'task.md')
    config = Path(subject['home']) / '.codex/config.toml'
    text = config.read_text().replace('"/workspace" = "write"', '"/workspace" = "read"').replace('"/run/build-service" = "write"', '"/run/build-service" = "read"')
    config.write_text(text)
    subject['config_sha256'] = pilot.digest(config)
    prompt = b'Read task.md, rubric.md, and projects X and Y. Independently review both against the frozen rubric. You do not know their experimental conditions. Give qualitative scores for contract precision, reasoning locality, maintainability, complexity proportionality, and test quality, with concrete source-file/line evidence and critical behavioral concerns. Do not assign functional or weighted totals without independent acceptance results. Do not infer conditions or reward a programming paradigm. Do not modify files or execute builds. Inspect source and tests only. Report strengths and weaknesses of each and limitations of source-only review.\n'
    before = pilot.tree(workspace)
    result = pilot.run_client(state, subject, prompt, run / 'independent-review', 240)
    pilot.write(run / 'review-mapping.json', {'mapping': mapping, 'workspace_unchanged': before == pilot.tree(workspace), 'native_skills': [], 'code_read_only': True, 'implementation_subject': False, 'config_sha256': subject['config_sha256'], 'client': result})
    print('Independent review return code:', result['returncode'])
    return result['returncode']


if __name__ == '__main__':
    raise SystemExit(main())
