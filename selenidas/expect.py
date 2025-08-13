from __future__ import annotations

from dataclasses import dataclass

from .locator import Locator
from .utils.wait import wait_until


@dataclass
class Expect:
    locator: Locator

    def to_be_visible(self, timeout_ms: int | None = None) -> None:
        effective_timeout = timeout_ms or self.locator.timeout_ms

        def _check() -> bool:
            return self.locator.is_visible()

        result = wait_until(
            _check,
            timeout_ms=effective_timeout,
            ignore_exceptions=(AssertionError, Exception),
        )
        if not result:
            raise AssertionError(f"Element '{self.locator.selector}' not visible")

    def to_have_text(self, expected: str, timeout_ms: int | None = None) -> None:
        effective_timeout = timeout_ms or self.locator.timeout_ms

        def _check() -> bool:
            return self.locator.text_content() == expected

        result = wait_until(
            _check,
            timeout_ms=effective_timeout,
            ignore_exceptions=(AssertionError, Exception),
        )
        if not result:
            message = (
                f"Element '{self.locator.selector}' text mismatch. "
                f"Expected '{expected}' got '{self.locator.text_content()}'"
            )
            raise AssertionError(message)

    def to_contain_text(self, expected_substring: str, timeout_ms: int | None = None) -> None:
        effective_timeout = timeout_ms or self.locator.timeout_ms

        def _check() -> bool:
            return expected_substring in self.locator.text_content()

        result = wait_until(
            _check,
            timeout_ms=effective_timeout,
            ignore_exceptions=(AssertionError, Exception),
        )
        if not result:
            message = (
                f"Element '{self.locator.selector}' does not contain text '{expected_substring}'"
            )
            raise AssertionError(message)

    def to_have_count(self, expected_count: int, timeout_ms: int | None = None) -> None:
        effective_timeout = timeout_ms or self.locator.timeout_ms

        def _check() -> bool:
            return self.locator.count() == expected_count

        result = wait_until(
            _check,
            timeout_ms=effective_timeout,
            ignore_exceptions=(AssertionError, Exception),
        )
        if not result:
            raise AssertionError(f"Expected count {expected_count} but got {self.locator.count()}")

    def to_have_attribute(
        self,
        name: str,
        value: str,
        timeout_ms: int | None = None,
    ) -> None:
        effective_timeout = timeout_ms or self.locator.timeout_ms

        def _check() -> bool:
            return self.locator.get_attribute(name) == value

        result = wait_until(
            _check,
            timeout_ms=effective_timeout,
            ignore_exceptions=(AssertionError, Exception),
        )
        if not result:
            actual = self.locator.get_attribute(name)
            raise AssertionError(f"Attribute '{name}' mismatch. Expected '{value}' got '{actual}'")

    def to_be_hidden(self, timeout_ms: int | None = None) -> None:
        effective_timeout = timeout_ms or self.locator.timeout_ms

        def _check() -> bool:
            return not self.locator.is_visible()

        result = wait_until(_check, timeout_ms=effective_timeout)
        if not result:
            raise AssertionError(f"Element '{self.locator.selector}' is still visible")


def expect(locator: Locator) -> Expect:
    return Expect(locator)


__all__ = ["Expect", "expect"]
