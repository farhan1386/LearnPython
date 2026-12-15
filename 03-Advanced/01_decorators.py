"""Function decorators with functools.wraps to preserve metadata."""

import time
from functools import wraps


def timer_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"'{func.__name__}' finished in {end - start:.4f}s")
        return result
    return wrapper


@timer_decorator
def process_data(items: int) -> str:
    """Simulate a compute task."""
    total = sum(range(items))
    return f"Processed {items} items (sum={total})"


if __name__ == "__main__":
    print(process_data(500_000))
