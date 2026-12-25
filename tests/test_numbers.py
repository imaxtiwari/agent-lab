import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.numbers import clamp


class ClampTest(unittest.TestCase):
    def test_value_above_high(self):
        self.assertEqual(clamp(15, 0, 10), 10)

    def test_value_below_low(self):
        self.assertEqual(clamp(-3, 0, 10), 0)

    def test_value_within_range(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_value_at_low(self):
        self.assertEqual(clamp(0, 0, 10), 0)

    def test_value_at_high(self):
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_low_greater_than_high(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)


if __name__ == "__main__":
    unittest.main()
