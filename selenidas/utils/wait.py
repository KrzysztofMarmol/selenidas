from __future__ import annotations

import time
from collections.abc import Callable


def wait_until[TResult](
    condition: Callable[[], TResult],
    *,
    timeout_ms: int = 10_000,
    interval_ms: int = 100,
    ignore_exceptions: tuple[type[BaseException], ...] = (Exception,),
) -> TResult:
    deadline = time.time() + timeout_ms / 1000.0
    last_error: BaseException | None = None
    while True:
        try:
            value = condition()
            # Continue until condition returns a truthy value
            if value:
                return value
        except ignore_exceptions as error:  # type: ignore[misc]
            last_error = error
        time.sleep(max(interval_ms, 1) / 1000.0)
        if time.time() > deadline:
            if last_error:
                raise last_error
            raise TimeoutError("Condition not met before timeout")
