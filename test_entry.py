import os
import subprocess
import tempfile
import unittest

from main import LINE, validate


class EntryTest(unittest.TestCase):
    def test_line_gate(self):
        self.assertEqual(validate(LINE), LINE)
        self.assertEqual(len(LINE), 97)
        self.assertLessEqual(len(LINE), 120)
        self.assertTrue(LINE.startswith("Missed the 9 AM call"))
        self.assertIn("8:58", LINE)
        self.assertTrue(LINE.endswith("ransom demand."))

    def test_grader_run(self):
        with tempfile.TemporaryDirectory() as folder:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=folder)
            subprocess.run(
                ["python3", "-P", "-s", "main.py"],
                cwd=os.path.dirname(os.path.abspath(__file__)),
                env=env, check=True, timeout=30)
            with open(os.path.join(folder, "entry.txt"),
                      encoding="utf-8") as handle:
                self.assertEqual(handle.read(), LINE)


if __name__ == "__main__":
    unittest.main()
