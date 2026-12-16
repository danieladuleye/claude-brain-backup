import hashlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import check_updates as updater


class DownloadResponse(io.BytesIO):
    def __init__(self, data, declared_size=None):
        super().__init__(data)
        self.headers = {"Content-Length": str(len(data) if declared_size is None else declared_size)}


class UpdateChecks(unittest.TestCase):
    def test_stable_versions_sort_numerically(self):
        values = ["4.5.9", "4.5.16", "5.2.4", "5.3.0"]
        self.assertEqual(sorted(values, key=updater.version_tuple)[-1], "5.3.0")
        self.assertGreater(updater.version_tuple("4.5.16"), updater.version_tuple("4.5.9"))

    def test_unreviewed_download_host_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "allowlist"):
            updater.request("https://unreviewed.example/update.zip")

    def test_verified_download_is_committed_and_reused(self):
        data = b"verified update fixture"
        digest = hashlib.sha256(data).digest()
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "package.zip"
            with patch.object(updater, "request", return_value=DownloadResponse(data)):
                self.assertEqual(updater.download_verified("https://download.blender.org/fixture", target, "sha256", digest, False), "downloaded-and-verified")
            self.assertEqual(target.read_bytes(), data)
            with patch.object(updater, "request") as network:
                self.assertEqual(updater.download_verified("unused", target, "sha256", digest, False), "already-cached-and-verified")
                network.assert_not_called()

    def test_invalid_download_is_not_committed(self):
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "package.zip"
            with patch.object(updater, "request", return_value=DownloadResponse(b"wrong data")):
                with self.assertRaisesRegex(ValueError, "failed sha256"):
                    updater.download_verified("unused", target, "sha256", hashlib.sha256(b"expected").digest(), False)
            self.assertFalse(target.exists())
            self.assertFalse(target.with_suffix(".zip.part").exists())

    def test_bad_cached_file_is_preserved_for_inspection(self):
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "package.zip"
            target.write_bytes(b"bad cache")
            with self.assertRaisesRegex(ValueError, "preserved"):
                updater.download_verified("unused", target, "sha256", bytes(32), False)
            self.assertEqual(target.read_bytes(), b"bad cache")

    def test_truncated_download_is_not_committed(self):
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "package.zip"
            with patch.object(updater, "request", return_value=DownloadResponse(b"truncated", 100)):
                with self.assertRaisesRegex(ValueError, "Incomplete download"):
                    updater.download_verified("unused", target, "sha256", bytes(32), False)
            self.assertFalse(target.exists())

    def test_check_only_does_not_download(self):
        with tempfile.TemporaryDirectory() as temporary:
            with patch.object(updater, "request") as network:
                status = updater.download_verified("unused", Path(temporary) / "new.zip", "sha256", bytes(32), True)
                self.assertEqual(status, "available-not-downloaded")
                network.assert_not_called()


if __name__ == "__main__":
    unittest.main()
