"""python -m cookbook.circuit_breaker"""
from aae.production import CircuitBreaker

if __name__ == "__main__":
    breaker = CircuitBreaker(threshold=1)
    def unavailable():
        raise TimeoutError("synthetic failure")
    for _ in range(2):
        try:
            breaker.call(unavailable)
        except (TimeoutError, RuntimeError) as exc:
            print(type(exc).__name__, str(exc))
