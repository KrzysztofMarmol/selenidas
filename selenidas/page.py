from __future__ import annotations

import os
from dataclasses import dataclass

from selenium.webdriver.remote.webdriver import WebDriver

from .config import SelenidasConfig
from .locator import Locator


@dataclass
class Page:
    driver: WebDriver
    config: SelenidasConfig

    def goto(self, url: str) -> None:
        target = url
        if url.startswith("/") and self.config.base_url:
            base = self.config.base_url.rstrip("/")
            target = f"{base}{url}"
        self.driver.get(target)

    def locator(self, selector: str) -> Locator:
        return Locator(self.driver, selector, timeout_ms=self.config.timeout_ms)

    @property
    def title(self) -> str:
        return self.driver.title

    @property
    def url(self) -> str:
        return self.driver.current_url

    def screenshot(self, path: str | None = None) -> str:
        directory = self.config.screenshots_dir
        os.makedirs(directory, exist_ok=True)
        file_path = path or os.path.join(directory, "page.png")
        self.driver.save_screenshot(file_path)
        return file_path
