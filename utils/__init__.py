import time
from functools import wraps


def log_execution_time(func):
    """Log the function name and execution time."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()

        result = func(*args, **kwargs)

        end_time = time.perf_counter()
        execution_time = end_time - start_time

        print(
            f"{func.__name__} executed in "
            f"{execution_time:.6f} seconds"
        )

        return result

    return wrapper