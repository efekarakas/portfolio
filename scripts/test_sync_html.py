import tempfile
import unittest
from pathlib import Path

from sync_html import sync


class SyncTests(unittest.TestCase):
    def test_generate_detect_and_repair_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "Efe-Karakas-Portfolio-V5.html"
            target = root / "index.html"
            source.write_bytes("<!doctype html>Türkçe\r\n".encode())
            self.assertEqual(sync(root, check=True), 1)
            self.assertFalse(target.exists())
            self.assertEqual(sync(root), 0)
            self.assertEqual(sync(root, check=True), 0)
            target.write_bytes(b"unexpected edit")
            self.assertEqual(sync(root, check=True), 1)
            self.assertEqual(target.read_bytes(), b"unexpected edit")
            sync(root)
            source.write_bytes(source.read_bytes() + b"source update")
            self.assertEqual(sync(root, check=True), 1)
            sync(root)
            self.assertEqual(target.read_bytes(), source.read_bytes())


if __name__ == "__main__":
    unittest.main()
