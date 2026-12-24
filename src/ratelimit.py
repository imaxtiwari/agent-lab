import time


class TokenBucket:
    """Token-bucket rate limiter with an injectable clock."""

    def __init__(self, capacity: float, refill_per_second: float, clock=time.monotonic):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        if refill_per_second <= 0:
            raise ValueError("refill_per_second must be positive")

        self._capacity = capacity
        self._refill_per_second = refill_per_second
        self._clock = clock
        self._tokens = capacity
        self._last_check = clock()

    def allow(self, cost: float = 1) -> bool:
        if cost <= 0:
            raise ValueError("cost must be positive")

        now = self._clock()
        elapsed = now - self._last_check
        self._last_check = now

        self._tokens = min(self._capacity, self._tokens + elapsed * self._refill_per_second)

        if self._tokens >= cost:
            self._tokens -= cost
            return True
        return False
