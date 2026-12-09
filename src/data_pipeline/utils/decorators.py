from functools import wraps
from time import perf_counter
from typing import Any, Callable


def log_execution_time(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(
        self: Any,
        *args: Any,
        **kwargs: Any,
    ) -> Any:

        start_time = perf_counter()

        try:
            return func(self, *args, **kwargs)

        finally:
            elapsed_time = perf_counter() - start_time

            self.context.logger.info(
                "Execution time for %s: %.2f seconds",
                func.__qualname__,
                elapsed_time,
            )

    return wrapper