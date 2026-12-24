import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.ratelimit import TokenBucket


class FakeClock:
    def __init__(self, start: float = 0.0):
        self._now = start

    def __call__(self) -> float:
        return self._now

    def advance(self, seconds: float) -> None:
        self._now += seconds


class TokenBucketTest(unittest.TestCase):
    def test_starts_full(self):
        clock = FakeClock()
        bucket = TokenBucket(5, 1, clock=clock)
        self.assertTrue(bucket.allow())

    def test_burst_up_to_capacity(self):
        clock = FakeClock()
        bucket = TokenBucket(3, 1, clock=clock)
        self.assertTrue(bucket.allow())
        self.assertTrue(bucket.allow())
        self.assertTrue(bucket.allow())
        self.assertFalse(bucket.allow())

    def test_rejection_when_empty_does_not_deduct(self):
        clock = FakeClock()
        bucket = TokenBucket(2, 1, clock=clock)
        self.assertTrue(bucket.allow(cost=2))
        self.assertFalse(bucket.allow(cost=1))
        # After enough time for one token, a request of size 1 should succeed.
        clock.advance(1)
        self.assertTrue(bucket.allow(cost=1))

    def test_refill_after_time_passes(self):
        clock = FakeClock()
        bucket = TokenBucket(5, 2, clock=clock)
        self.assertTrue(bucket.allow(cost=5))
        self.assertFalse(bucket.allow(cost=1))
        clock.advance(2)
        self.assertTrue(bucket.allow(cost=4))
        self.assertFalse(bucket.allow(cost=1))

    def test_refill_capped_at_capacity(self):
        clock = FakeClock()
        bucket = TokenBucket(5, 1, clock=clock)
        self.assertTrue(bucket.allow(cost=1))
        clock.advance(100)
        # Bucket should not hold more than its capacity.
        self.assertTrue(bucket.allow(cost=5))
        self.assertFalse(bucket.allow(cost=1))

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            TokenBucket(0, 1)
        with self.assertRaises(ValueError):
            TokenBucket(-1, 1)

    def test_invalid_refill_rate(self):
        with self.assertRaises(ValueError):
            TokenBucket(5, 0)
        with self.assertRaises(ValueError):
            TokenBucket(5, -1)

    def test_invalid_cost(self):
        clock = FakeClock()
        bucket = TokenBucket(5, 1, clock=clock)
        with self.assertRaises(ValueError):
            bucket.allow(cost=0)
        with self.assertRaises(ValueError):
            bucket.allow(cost=-1)


if __name__ == "__main__":
    unittest.main()
