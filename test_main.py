import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


class TestEntry(unittest.TestCase):
    def test_line_within_limit(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 140)

    def test_line_is_single_line(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertEqual(main.LINE, main.LINE.strip())

    def test_validate_accepts_the_entry(self):
        self.assertEqual(main.validate(main.LINE), main.LINE)

    def test_validate_rejects_bad_entries(self):
        for bad in ("", "x" * 141, "two\nlines", " padded ", "padded  "):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    main.validate(bad)

    def test_main_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": tmp}):
                path = main.main()
            self.assertEqual(path, Path(tmp) / "entry.txt")
            written = path.read_text(encoding="utf-8")
            self.assertEqual(written, main.LINE + "\n")
            self.assertLessEqual(len(written.strip()), 140)


if __name__ == "__main__":
    unittest.main()
