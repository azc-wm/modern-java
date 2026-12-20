#!/usr/bin/env python3
"""Run delivered tests and external acceptance adapters on disposable copies."""

import json
import argparse
import re
import shutil
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import gradle_runner
import run_pilot as pilot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', default='pilot-002')
    parser.add_argument('--output', type=Path, help='fresh assessment output directory; defaults to the run directory')
    args = parser.parse_args()
    if not re.fullmatch('[a-z0-9-]+', args.run):
        parser.error('invalid run identifier')
    run = pilot.CASE / 'runs' / args.run
    target = args.output.resolve() if args.output else run
    for condition in ('baseline', 'dop'):
        for name in ('authored-results', 'acceptance-results', 'acceptance-results.json'):
            if (target / condition / name).exists():
                parser.error('assessment evidence already exists; choose a fresh --output directory')
    state = json.loads((run / 'execution-environment.json').read_text())
    ids = re.findall(r'^\| ([A-Z]\d\d) \|', (run / 'frozen/evaluations/cases/invoice-processing/acceptance/scenarios.md').read_text(), re.M)
    for condition in ('baseline', 'dop'):
        delivery = run / condition / 'implementation'
        before = pilot.tree(delivery)
        evaluations = {}
        for mode in ('authored', 'acceptance'):
            root = Path(tempfile.mkdtemp(prefix='assessment-copy-'))
            shutil.copytree(delivery, root / 'project', symlinks=True)
            cache = root / 'cache'
            cache.mkdir()
            for folder in ('caches', 'native'):
                source = Path(state['cache']) / folder
                if source.exists():
                    shutil.copytree(source, cache / folder)
            args = ['-p', 'project', 'test', '--rerun-tasks']
            if mode == 'acceptance':
                shutil.copytree(run / condition / 'acceptance-adapter', root / 'acceptance')
                args += ['-I', '/workspace/acceptance/init.gradle']
            output = target / condition / (mode + '-results')
            config = {'runtime': state['runtime'], 'image': state['image'], 'workspace': str(root), 'cache': str(cache), 'logs': str(output), 'command_timeout': 120}
            response = gradle_runner.execute(config, {'args': args, 'cwd': '.'})
            output.mkdir(exist_ok=True)
            (output / 'stdout.log').write_text(response['stdout'])
            (output / 'stderr.log').write_text(response['stderr'])
            reports = root / 'project/build/test-results/test'
            cases = []
            if reports.exists():
                shutil.copytree(reports, output / 'junit-xml', dirs_exist_ok=True)
                for file in sorted(reports.glob('*.xml')):
                    for case in ET.parse(file).getroot().iter('testcase'):
                        failure = case.find('failure')
                        error = case.find('error')
                        cases.append({'name': case.get('name'), 'class': case.get('classname'), 'passed': failure is None and error is None and case.find('skipped') is None, 'failure': failure.get('message') if failure is not None else error.get('message') if error is not None else None})
            record = {'returncode': response['returncode'], 'test_count': len(cases), 'passed': sum(c['passed'] for c in cases), 'cases': cases, 'copy': str(root), 'delivered_code_unchanged': before == pilot.tree(delivery)}
            assert record['delivered_code_unchanged']
            pilot.write(output / 'summary.json', record)
            evaluations[mode] = record
            print(condition, mode, 'exit', response['returncode'], 'tests', record['passed'], '/', len(cases), flush=True)
            if not cases:
                print(response['stderr'][-4000:], response['stdout'][-2000:], flush=True)
        outcomes = []
        manual = json.loads((run / condition / 'manual-acceptance.json').read_text())
        for identifier in ids:
            if identifier in ('D01', 'D02'):
                passed = manual[identifier]['status'] == 'passed'
                if identifier == 'D01':
                    passed &= evaluations['authored']['returncode'] == 0
                outcomes.append({'scenario_id': identifier, 'status': 'passed' if passed else 'failed', 'evidence': str(run / condition / 'manual-acceptance.json'), 'note': manual[identifier]['note']})
                continue
            candidates = [case for case in evaluations['acceptance']['cases'] if case['name'] == identifier]
            if len(candidates) != 1:
                outcomes.append({'scenario_id': identifier, 'status': 'not_evaluated', 'evidence': 'acceptance-results/summary.json', 'note': 'adapter test result could not be located'})
            else:
                case = candidates[0]
                outcomes.append({'scenario_id': identifier, 'status': 'passed' if case['passed'] else 'failed', 'evidence': 'acceptance-results/junit-xml/TEST-acceptance.AcceptanceTest.xml', 'failure': case['failure']})
        pilot.write(target / condition / 'acceptance-results.json', outcomes)
        print(condition, 'frozen scenario status:', {key: sum(r['status'] == key for r in outcomes) for key in ('passed', 'failed', 'not_evaluated')}, flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
