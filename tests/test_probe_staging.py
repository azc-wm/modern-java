import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from evaluations.scripts import stage_probe as stage


class ProbeStaging(unittest.TestCase):
    def test_pairs(self):
        for name in ('boundary', 'dispatch', 'element', 'issuance', 'latest', 'source'):
            safe, broken = [stage.PROBES / f'{name}-{suffix}' for suffix in ('safe', 'broken')]
            self.assertEqual((safe / 'prompt.md').read_bytes(), (broken / 'prompt.md').read_bytes())
            self.assertNotEqual((safe / 'Example.java').read_bytes(), (broken / 'Example.java').read_bytes())

    def test_catalogs(self):
        with tempfile.TemporaryDirectory() as temp:
            for case, skill in [('boundary-safe', 'java-architecture'),
                                ('latest-broken', 'data-oriented-java'),
                                ('stream-effects', 'java-idioms')]:
                for condition in ('baseline', 'v2.1'):
                    target = Path(temp) / case / condition
                    stage.stage(case, condition, target)
                    self.assertEqual(sorted(f.name for f in (target / 'workspace').iterdir()),
                                     ['Example.java', 'prompt.md'])
                    self.assertEqual([f.name for f in (target / 'skills').iterdir()],
                                     [] if condition == 'baseline' else [skill])
                    with self.assertRaises(FileExistsError):
                        stage.stage(case, condition, target)
            with self.assertRaises(ValueError):
                stage.stage('stream-effects', 'v1', Path(temp) / 'missing')

    def test_historical_catalog_is_pinned(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            catalog = root / 'skills/java-architecture'
            catalog.mkdir(parents=True)
            file = catalog / 'SKILL.md'
            file.write_text('old')
            subprocess.run(['git', 'init', '-q'], cwd=root, check=True)
            subprocess.run(['git', 'add', 'skills'], cwd=root, check=True)
            tree = subprocess.check_output(['git', 'write-tree'], cwd=root, text=True).strip()
            file.write_text('new')
            with patch.object(stage, 'ROOT', root), patch.object(stage, 'V2', tree):
                stage.stage('boundary-safe', 'v2', root / 'staged')
            self.assertEqual((root / 'staged/skills/java-architecture/SKILL.md').read_text(), 'old')
