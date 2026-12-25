import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.wordcount import count_words


class WordCountTest(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(count_words(""), {})

    def test_repeated_words(self):
        self.assertEqual(count_words("hello hello world"), {"hello": 2, "world": 1})

    def test_mixed_case(self):
        self.assertEqual(count_words("Hello HELLO hello"), {"hello": 3})

    def test_punctuation_ignored(self):
        self.assertEqual(
            count_words("Hello, world! It's a wonderful world."),
            {"hello": 1, "world": 2, "it": 1, "s": 1, "a": 1, "wonderful": 1},
        )


if __name__ == "__main__":
    unittest.main()
