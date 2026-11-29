import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from colibri_safestart import (
    create_workspace, write_manifest, sha256_file,
    build_checksum_manifest, verify_checksum_manifest
)


class SafeStartTests(unittest.TestCase):
    def test_workspace_manifest_and_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            workspace = create_workspace(tmp, "demo")
            self.assertTrue((workspace / "checkpoints").is_dir())
            manifest = write_manifest(workspace, "demo", "test workspace")
            self.assertTrue(manifest.is_file())

            sample = workspace / "data" / "input" / "sample.txt"
            sample.write_text("hello", encoding="utf-8")
            self.assertEqual(len(sha256_file(sample)), 64)

            sums = build_checksum_manifest([sample], workspace / "manifests" / "checksums.json")
            self.assertTrue(verify_checksum_manifest(sums)[str(sample)])


if __name__ == "__main__":
    unittest.main()
