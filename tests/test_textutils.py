import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.textutils import slugify


class SlugifyTest(unittest.TestCase):
    def test_basic_slug(self):
        self.assertEqual(slugify("Hello World!"), "hello-world")

    def test_collapse_non_alphanumeric(self):
        self.assertEqual(slugify("!Hello--  World!!"), "hello-world")

    def test_empty_input_raises(self):
        with self.assertRaises(ValueError):
            slugify("")

    def test_whitespace_only_input_raises(self):
        with self.assertRaises(ValueError):
            slugify("   ")


if __name__ == "__main__":
    unittest.main()
