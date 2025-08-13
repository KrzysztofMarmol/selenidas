from __future__ import annotations

from dataclasses import dataclass

from .page import Page
from .utils.wait import wait_until


@dataclass
class PageExpect:
    page: Page

    def to_have_title(self, expected: str, timeout_ms: int | None = None) -> None:
        effective_timeout = timeout_ms or self.page.config.timeout_ms

        def _check() -> bool:
            return self.page.title == expected

        result = wait_until(_check, timeout_ms=effective_timeout)
        if not result:
            raise AssertionError(f"Title mismatch. Expected '{expected}' got '{self.page.title}'")

    def to_contain_url(self, substring: str, timeout_ms: int | None = None) -> None:
        effective_timeout = timeout_ms or self.page.config.timeout_ms

        def _check() -> bool:
            return substring in self.page.url

        result = wait_until(_check, timeout_ms=effective_timeout)
        if not result:
            raise AssertionError(f"URL does not contain '{substring}'. Got '{self.page.url}'")


def expect_page(page: Page) -> PageExpect:
    return PageExpect(page)


__all__ = ["PageExpect", "expect_page"]
