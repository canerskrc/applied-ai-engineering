"""Single-process reliability examples; not concurrency-safe."""
from collections import deque
from dataclasses import dataclass
import time
from typing import Callable, Any


@dataclass
class CircuitBreaker:
    threshold: int = 2
    cooldown: float = 10
    clock: Callable[[], float] = time.monotonic
    failures: int = 0
    opened_at: float | None = None

    def __post_init__(self):
        if self.threshold < 1 or self.cooldown <= 0:
            raise ValueError("Invalid breaker settings")

    def call(self, operation: Callable[[], Any]) -> Any:
        if self.opened_at is not None and self.clock() - self.opened_at < self.cooldown:
            raise RuntimeError("Circuit open")
        try:
            result = operation()
        except Exception:
            self.failures += 1
            if self.failures >= self.threshold:
                self.opened_at = self.clock()
            raise
        self.failures, self.opened_at = 0, None
        return result


class SlidingWindow:
    def __init__(self, limit: int, seconds: float, clock=time.monotonic):
        if limit < 1 or seconds <= 0:
            raise ValueError("Invalid rate limit")
        self.limit, self.seconds, self.clock = limit, seconds, clock
        self.events = deque()

    def allow(self) -> bool:
        now = self.clock()
        while self.events and self.events[0] <= now - self.seconds:
            self.events.popleft()
        if len(self.events) >= self.limit:
            return False
        self.events.append(now)
        return True


def with_fallback(primary, fallback):
    try:
        return {"status": "OK", "value": primary()}
    except (TimeoutError, ConnectionError):
        return {"status": "DEGRADED", "value": fallback()}
