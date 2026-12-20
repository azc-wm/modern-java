import importlib.util
import tempfile
import unittest
import sys
import multiprocessing
import time
import json
from pathlib import Path

SPEC = importlib.util.spec_from_file_location('gradle_runner', Path(__file__).parents[1] / 'evaluations/scripts/gradle_runner.py')
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


class GradleRequestTests(unittest.TestCase):
    def test_accepts_gradle_arguments_and_relative_working_directory(self):
        self.assertEqual(runner.validate_request({'args': ['test', '--info'], 'cwd': 'module'}), (['test', '--info'], '/workspace/module'))

    def test_rejects_host_controls_and_traversal(self):
        for request in ({'args': ['test'], 'cwd': '../host'}, {'args': ['test'], 'cwd': '/host'}, {'args': 'test', 'cwd': '.'}, {'args': ['--daemon'], 'cwd': '.'}, {'args': ['te\x00st'], 'cwd': '.'}, {'args': ['test'], 'cwd': '.', 'container': 'other'}):
            with self.subTest(request=request), self.assertRaises(ValueError):
                runner.validate_request(request)

    def test_container_arguments_preserve_network_and_mount_isolation(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            config = {'image': 'sha256:example', 'workspace': str(base / 'work'), 'cache': str(base / 'cache'), 'runtime': {'java_home': '/nix/store/jdk', 'gradle_home': '/nix/store/gradle'}}
            args = runner.container_command(config, ['test'], '/workspace', 'one-build')
            self.assertIn('none', args)
            self.assertIn('--read-only', args)
            self.assertIn('ALL', args)
            self.assertNotIn('/var/run/docker.sock', ' '.join(args))
            self.assertEqual(args[-3:], ['test', '--offline', '--no-daemon'])

    def test_request_reader_rejects_symlinks_and_oversized_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            secret = root / 'secret'
            secret.write_text('must not be read')
            request = root / 'request'
            request.symlink_to(secret)
            with self.assertRaises(OSError):
                runner.read_request(request)
            request.unlink()
            request.write_bytes(b'x' * 65537)
            with self.assertRaises(ValueError):
                runner.read_request(request)

    def test_build_output_is_bounded_and_timeout_terminates_process(self):
        result = runner.bounded_run([sys.executable, '-c', 'print("x" * 100000)'], timeout=5, limit=1024)
        self.assertEqual(result.returncode, 125)
        self.assertLessEqual(len(result.stdout), 1024)
        import subprocess
        with self.assertRaises(subprocess.TimeoutExpired):
            runner.bounded_run([sys.executable, '-c', 'import time; time.sleep(20)'], timeout=0.1)

    def test_request_directory_does_not_stop_service(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            queue = root / 'queue'
            queue.mkdir()
            bad = queue / ('a' * 32 + '.request')
            bad.mkdir()
            context = multiprocessing.get_context('fork')
            ready = context.Event()
            process = context.Process(target=runner.serve, args=({'queue': str(queue)}, ready))
            process.start()
            try:
                self.assertTrue(ready.wait(3))
                second = queue / ('b' * 32 + '.request')
                second.write_text('{"args":"invalid","cwd":"."}')
                response = second.with_suffix('.response')
                deadline = time.monotonic() + 3
                while not response.exists() and time.monotonic() < deadline:
                    time.sleep(0.02)
                self.assertEqual(json.loads(response.read_text())['returncode'], 2)
                self.assertTrue(process.is_alive())
            finally:
                process.terminate()
                process.join(3)


if __name__ == '__main__':
    unittest.main()
