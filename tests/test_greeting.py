import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.greeting import farewell, greeting


class GreetingTest(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(greeting(" Ansh "), "Hello, Ansh.")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            greeting("  ")

    def test_internal_spaces(self):
        self.assertEqual(greeting("Ansh Kumar"), "Hello, Ansh Kumar.")

    def test_unicode_name(self):
        self.assertEqual(greeting("Ñaño 世界"), "Hello, Ñaño 世界.")

    def test_very_long_name(self):
        long_name = "A" * 10000
        self.assertEqual(greeting(long_name), f"Hello, {long_name}.")

    def test_tabs_and_newlines_around_name(self):
        self.assertEqual(greeting("\t\n Ansh \n\t"), "Hello, Ansh.")


class FarewellTest(unittest.TestCase):
    def test_farewell(self):
        self.assertEqual(farewell(" Ansh "), "Goodbye, Ansh.")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            farewell("  ")

    def test_internal_spaces(self):
        self.assertEqual(farewell("Ansh Kumar"), "Goodbye, Ansh Kumar.")

    def test_unicode_name(self):
        self.assertEqual(farewell("Ñaño 世界"), "Goodbye, Ñaño 世界.")

    def test_very_long_name(self):
        long_name = "A" * 10000
        self.assertEqual(farewell(long_name), f"Goodbye, {long_name}.")

    def test_tabs_and_newlines_around_name(self):
        self.assertEqual(farewell("\t\n Ansh \n\t"), "Goodbye, Ansh.")


if __name__ == "__main__":
    unittest.main()
