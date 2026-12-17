import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.dates import days_between


class DaysBetweenTest(unittest.TestCase):
    def test_end_after_start(self):
        self.assertEqual(days_between(date(2026, 12, 17), date(2026, 12, 25)), 8)

    def test_same_day(self):
        self.assertEqual(days_between(date(2026, 12, 17), date(2026, 12, 17)), 0)

    def test_end_before_start(self):
        self.assertEqual(days_between(date(2026, 12, 25), date(2026, 12, 17)), -8)


if __name__ == "__main__":
    unittest.main()
