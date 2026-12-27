import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestCurriculum(unittest.TestCase):
    def test_guides_and_frameworks(self):
        self.assertTrue((ROOT / "docs" / "index.html").is_file())
        self.assertTrue((ROOT / "docs" / "cram_sheet.html").is_file())
        self.assertGreaterEqual(len(list((ROOT / "k12_mathematics").glob("*.md"))), 6)
        self.assertGreaterEqual(len(list((ROOT / "robotics_and_olympiad").glob("*.md"))), 4)


if __name__ == "__main__":
    unittest.main()
