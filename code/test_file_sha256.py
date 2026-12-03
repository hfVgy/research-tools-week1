import hashlib
import tempfile
import unittest
from pathlib import Path

from file_sha256 import calculate_sha256


class CalculateSha256Tests(unittest.TestCase):
    def test_calculates_expected_hash(self) -> None:
        content = b"hello test\n"
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "sample.txt"
            file_path.write_bytes(content)

            expected = hashlib.sha256(content).hexdigest()
            self.assertEqual(calculate_sha256(str(file_path)), expected)

    def test_missing_file_returns_none(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "missing.txt"
            self.assertIsNone(calculate_sha256(str(file_path)))

    def test_directory_returns_none(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            self.assertIsNone(calculate_sha256(temp_dir))


if __name__ == "__main__":
    unittest.main()
