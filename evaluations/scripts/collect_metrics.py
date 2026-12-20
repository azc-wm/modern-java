#!/usr/bin/env python3
"""Collect explicitly descriptive, equivalent Java counts and unique tool events."""

import argparse
import json
import re

import run_pilot as pilot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', default='pilot-002')
    args = parser.parse_args()
    if not re.fullmatch('[a-z0-9-]+', args.run):
        parser.error('invalid run identifier')
    run = pilot.CASE / 'runs' / args.run
    output = run / 'descriptive-metrics.json'
    if output.exists():
        parser.error('metrics already recorded')
    results = {'method': {'lines': 'Nonblank authored Java source lines, including comments; separate main/test roots.',
                          'types': 'Lexical class/interface/record/enum declarations; includes nested types; excludes generated members.',
                          'public_keywords': 'Lexical public keywords in production sources; proxy only, not a complete Java API count.',
                          'tools': 'Completed public events by item id, avoiding started/completed double counting.'}}
    for condition in ('baseline', 'dop'):
        root = run / condition
        data = {}
        for kind, directory in (('production', 'main'), ('test', 'test')):
            files = sorted((root / 'implementation/src' / directory / 'java').rglob('*.java'))
            source = '\n'.join(path.read_text() for path in files)
            lexical = re.sub(r'/\*.*?\*/|//[^\n]*', '', source, flags=re.S)
            data[kind] = {'files': len(files), 'nonblank_lines': sum(bool(line.strip()) for line in source.splitlines()),
                          'declared_types': len(re.findall(r'\b(?:class|interface|record|enum)\s+\w+', lexical)),
                          'public_keywords': len(re.findall(r'\bpublic\b', lexical))}
        events = [json.loads(line) for line in (root / 'events.jsonl').read_text().splitlines()]
        completed = {event['item']['id']: event['item'] for event in events if event['type'] == 'item.completed'}
        data['completed_tool_events'] = {kind: sum(item['type'] == kind for item in completed.values()) for kind in ('command_execution', 'file_change')}
        data['delivery_integrity_matches'] = pilot.tree(root / 'implementation') == json.loads((root / 'metadata.json').read_text())['delivery_files']
        if not data['delivery_integrity_matches']:
            raise RuntimeError('delivered source changed')
        results[condition] = data
    pilot.write(output, results)
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
