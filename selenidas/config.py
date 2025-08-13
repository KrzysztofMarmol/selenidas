from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Literal

from dotenv import load_dotenv

load_dotenv()


BrowserName = Literal["chrome", "firefox", "edge"]


@dataclass(frozen=True)
class SelenidasConfig:
    base_url: str
    browser: BrowserName
    headless: bool
    timeout_ms: int
    screenshots_dir: str


def _env_bool(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.lower() in {"1", "true", "yes", "on"}


def _env_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None or not str(value).strip():
        return default
    try:
        return int(value)
    except ValueError:
        return default


def get_config() -> SelenidasConfig:
    return SelenidasConfig(
        base_url=os.getenv("SELENIDAS_BASE_URL", "https://example.com"),
        browser=cast_browser(os.getenv("SELENIDAS_BROWSER", "chrome")),
        headless=_env_bool("SELENIDAS_HEADLESS", True),
        timeout_ms=_env_int("SELENIDAS_TIMEOUT_MS", 10000),
        screenshots_dir=os.getenv("SELENIDAS_SCREENSHOTS_DIR", "artifacts/screenshots"),
    )


def cast_browser(value: str | None) -> BrowserName:
    normalized = (value or "chrome").lower().strip()
    if normalized not in {"chrome", "firefox", "edge"}:
        return "chrome"
    return normalized  # type: ignore[return-value]
