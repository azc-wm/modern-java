import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SPEC = importlib.util.spec_from_file_location("evaluation_artifacts", Path(__file__).parents[1] / "evaluations/scripts/artifacts.py")
artifacts = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(artifacts)


class FrozenInputTests(unittest.TestCase):
    def test_verification_rejects_unmanifested_frozen_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'prompt.md'
            source.write_text('task')
            run = root / 'run'
            with patch.object(artifacts, 'ROOT', root), patch.object(artifacts, 'RUN', run), patch.object(artifacts, 'inputs', return_value=[source]):
                artifacts.main(['freeze'])
                (run / 'frozen/extra').write_text('unexpected instructions')
                self.assertEqual(artifacts.main(['verify', '--frozen-only']), 1)

    def test_freeze_is_verifiable_and_cannot_be_overwritten(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "prompt.md"
            source.write_bytes(b"neutral task\n")
            run = root / "run"
            with patch.object(artifacts, "ROOT", root), patch.object(artifacts, "RUN", run), patch.object(artifacts, "inputs", return_value=[source]):
                self.assertEqual(artifacts.main(["freeze"]), 0)
                self.assertEqual(artifacts.main(["verify"]), 0)
                with self.assertRaises(SystemExit) as error:
                    artifacts.main(["freeze"])
                self.assertEqual(error.exception.code, 2)
                self.assertEqual(source.read_bytes(), b"neutral task\n")

    def test_verification_detects_source_and_snapshot_tampering_without_repair(self):
        for location in ("source", "frozen"):
            with self.subTest(location=location), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                source = root / "prompt.md"
                source.write_text("original\n")
                run = root / "run"
                with patch.object(artifacts, "ROOT", root), patch.object(artifacts, "RUN", run), patch.object(artifacts, "inputs", return_value=[source]):
                    artifacts.main(["freeze"])
                    changed = source if location == "source" else run / "frozen/prompt.md"
                    changed.write_text("changed\n")
                    self.assertEqual(artifacts.main(["verify"]), 1)
                    self.assertEqual(changed.read_text(), "changed\n")

    def test_verification_detects_added_inputs(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            original = root / "original"
            added = root / "added"
            original.write_text("original")
            added.write_text("added")
            with patch.object(artifacts, "ROOT", root), patch.object(artifacts, "RUN", root / "run"):
                with patch.object(artifacts, "inputs", return_value=[original]):
                    artifacts.main(["freeze"])
                with patch.object(artifacts, "inputs", return_value=[original, added]):
                    self.assertEqual(artifacts.main(["verify"]), 1)

    def test_new_run_copies_frozen_inputs_without_using_changed_sources(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'prompt.md'
            source.write_text('frozen task\n')
            case = root / 'case'
            with patch.object(artifacts, 'ROOT', root), patch.object(artifacts, 'CASE', case), patch.object(artifacts, 'inputs', return_value=[source]):
                self.assertEqual(artifacts.main(['freeze', '--run', 'first']), 0)
                source.write_text('changed live task\n')
                self.assertEqual(artifacts.main(['freeze', '--run', 'second', '--from-run', 'first']), 0)
                self.assertEqual((case / 'runs/second/frozen/prompt.md').read_text(), 'frozen task\n')
                self.assertEqual(artifacts.main(['verify', '--run', 'second', '--frozen-only']), 0)
                self.assertEqual(artifacts.main(['verify', '--run', 'second']), 1)


if __name__ == "__main__":
    unittest.main()
