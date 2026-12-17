import os
import tempfile
import unittest
from pathlib import Path

from instagram_request_cleaner import cli
from instagram_request_cleaner.platform_support import acquire_run_lock, browser_paths


class PlatformTests(unittest.TestCase):
    def test_exclusive_lock_released_on_close(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "run.lock"
            with acquire_run_lock(path):
                with self.assertRaises(BlockingIOError):
                    acquire_run_lock(path)
            with acquire_run_lock(path):
                self.assertTrue(path.exists())

    def test_atomic_utf8_write(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "example.json"
            cli.atomic_write_json(path, {"result": "Türkçe"})
            cli.atomic_write_json(path, {"result": "updated"})
            self.assertIn("updated", path.read_text(encoding="utf-8"))
            self.assertFalse(path.with_suffix(".json.tmp").exists())

    def test_browser_paths_respect_path_lookup(self):
        self.assertEqual(
            browser_paths(lambda name: f"example/{name}"),
            ("example/firefox", "example/geckodriver"),
        )

    def test_current_process_identity(self):
        identity = cli._proc_identity(os.getpid())
        self.assertIsNotNone(identity)
        self.assertTrue(cli.owned_process_is_alive((os.getpid(), identity[1])))
        self.assertFalse(cli.owned_process_is_alive((os.getpid(), identity[1] - 1)))
