import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).parents[1] / 'evaluations/scripts'
sys.path.insert(0, str(SCRIPTS))
SPEC = importlib.util.spec_from_file_location('evaluation_launcher', SCRIPTS / 'run_pilot.py')
pilot = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pilot)


class CertificateTests(unittest.TestCase):
    def prepare(self, root):
        pilot.write(root / 'execution-environment.json', {'run': str(root)})
        pilot.write(root / 'frozen/manifest.json', {'files': {'evaluations/cases/invoice-processing/seed/build.gradle': 'seed'}})
        pilot.write(root / 'container-preflight-20260101T000000Z.json', {
            'environment_gates_passed': True,
            'conditions': {c: {'passed': True, 'subject': {'config_sha256': 'config', 'seed_files': {'build.gradle': 'seed'}}} for c in ('baseline', 'dop')}})
        pilot.write(root / 'diagnostic/client-metadata.json', {'returncode': 0, 'config_sha256': 'config', 'credential_read_probe': {'stdout': 'BLOCKED\n'}})
        audit = [
            {'type': 'session_meta', 'payload': {'source': 'exec', 'multi_agent_version': 'disabled'}},
            {'type': 'turn_context', 'payload': {'model': 'gpt-6-luna', 'effort': 'low'}},
            {'type': 'response_item', 'payload': {'role': 'user', 'content': [{'text': '<environment_context>'}]}},
            {'type': 'response_item', 'payload': {'role': 'user', 'content': [{'text': 'Return READY followed by the names of the tools available to you. Do not invoke any tools.\n'}]}}]
        (root / 'diagnostic/session-audit.jsonl').write_text('\n'.join(json.dumps(e) for e in audit))
        (root / 'diagnostic/events.jsonl').write_text('')
        return audit

    def test_certificate_rejects_extra_user_context(self):
        with tempfile.TemporaryDirectory() as temporary, patch.object(pilot.artifacts, 'main', return_value=0):
            root = Path(temporary)
            audit = self.prepare(root)
            audit.append({'type': 'response_item', 'payload': {'role': 'user', 'content': [{'text': 'private coordinator context'}]}})
            (root / 'diagnostic/session-audit.jsonl').write_text('\n'.join(json.dumps(e) for e in audit))
            with self.assertRaisesRegex(RuntimeError, 'startup context'):
                pilot.certify({'run': str(root)})
            self.assertFalse((root / 'launch-certificate.json').exists())

    def test_launch_rejects_changed_evidence_before_staging_or_authentication(self):
        with tempfile.TemporaryDirectory() as temporary, patch.object(pilot.artifacts, 'main', return_value=0), patch.object(pilot, 'stage') as stage:
            root = Path(temporary)
            self.prepare(root)
            pilot.certify({'run': str(root)})
            (root / 'diagnostic/events.jsonl').write_text('changed')
            with self.assertRaisesRegex(RuntimeError, 'evidence changed'):
                pilot.launch({'run': str(root)}, 'baseline')
            stage.assert_not_called()


if __name__ == '__main__':
    unittest.main()
