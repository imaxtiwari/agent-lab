import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.greeting import greeting


class GreetingTest(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(greeting(" Ansh "), "Hello, Ansh.")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            greeting("  ")


if __name__ == "__main__":
    unittest.main()
