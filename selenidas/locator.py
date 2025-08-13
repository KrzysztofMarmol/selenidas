from __future__ import annotations

from dataclasses import dataclass

from selenium.common.exceptions import (
    ElementClickInterceptedException,
    ElementNotInteractableException,
    StaleElementReferenceException,
    WebDriverException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .utils.wait import wait_until


def _is_xpath(selector: str) -> bool:
    return selector.strip().startswith(("//", "./", "(//"))


def _by_for(selector: str) -> tuple[str, str]:
    if _is_xpath(selector):
        return By.XPATH, selector
    return By.CSS_SELECTOR, selector


@dataclass
class Locator:
    driver: WebDriver
    selector: str
    timeout_ms: int = 10_000
    index: int | None = None

    def _wait(self) -> WebDriverWait:
        return WebDriverWait(self.driver, timeout=max(self.timeout_ms / 1000.0, 0.1))

    def _find(self) -> WebElement:
        if self.index is None:
            by, value = _by_for(self.selector)
            return self._wait().until(EC.presence_of_element_located((by, value)))
        elements = self._find_all()
        try:
            return elements[self.index]
        except IndexError as error:
            raise AssertionError(
                f"No element at index {self.index} for selector '{self.selector}'"
            ) from error

    def _find_all(self) -> list[WebElement]:
        by, value = _by_for(self.selector)
        self._wait().until(EC.presence_of_all_elements_located((by, value)))
        return list(self.driver.find_elements(by, value))

    def with_timeout(self, timeout_ms: int) -> Locator:
        return Locator(self.driver, self.selector, timeout_ms=timeout_ms, index=self.index)

    def nth(self, index: int) -> Locator:
        return Locator(self.driver, self.selector, timeout_ms=self.timeout_ms, index=index)

    def first(self) -> Locator:
        return self.nth(0)

    def last(self) -> Locator:
        return self.nth(-1)

    # actions
    def click(self) -> None:
        by, value = _by_for(self.selector)

        def _attempt() -> bool:
            element = self._wait().until(EC.element_to_be_clickable((by, value)))
            element.click()
            return True

        wait_until(
            _attempt,
            timeout_ms=self.timeout_ms,
            ignore_exceptions=(
                ElementClickInterceptedException,
                ElementNotInteractableException,
                StaleElementReferenceException,
                WebDriverException,
            ),
        )

    def fill(self, text: str, clear: bool = True) -> None:
        by, value = _by_for(self.selector)

        def _attempt() -> bool:
            element = self._wait().until(EC.presence_of_element_located((by, value)))
            if clear:
                element.clear()
            element.send_keys(text)
            return True

        wait_until(
            _attempt,
            timeout_ms=self.timeout_ms,
            ignore_exceptions=(
                ElementNotInteractableException,
                StaleElementReferenceException,
                WebDriverException,
            ),
        )

    # state
    def is_visible(self) -> bool:
        try:
            element = self._find()
            return element.is_displayed()
        except Exception:
            return False

    def count(self) -> int:
        try:
            return len(self._find_all())
        except Exception:
            return 0

    # read
    def text_content(self) -> str:
        return self._find().text

    def get_attribute(self, name: str) -> str | None:
        return self._find().get_attribute(name)
