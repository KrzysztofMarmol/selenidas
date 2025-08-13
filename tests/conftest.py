from __future__ import annotations

import os

import pytest

from selenidas.config import get_config
from selenidas.driver import create_driver
from selenidas.page import Page
from selenidas.utils.logger import configure_logging


def pytest_addoption(parser):  # type: ignore[override]
    group = parser.getgroup("selenidas")
    group.addoption(
        "--browser",
        action="store",
        default=None,
        choices=["chrome", "firefox", "edge"],
        help="Browser to use",
    )
    group.addoption(
        "--base-url",
        action="store",
        default=None,
        help="Base URL for Page.goto('/path')",
    )
    group.addoption(
        "--timeout-ms",
        action="store",
        default=None,
        type=int,
        help="Default timeout in ms",
    )
    group.addoption("--headed", action="store_true", default=False, help="Run headed")
    group.addoption("--headless", action="store_true", default=False, help="Run headless")


@pytest.fixture(scope="session")
def config(pytestconfig):
    configure_logging()
    # CLI overrides via environment for simplicity
    browser = pytestconfig.getoption("--browser")
    base_url = pytestconfig.getoption("--base-url")
    timeout_ms = pytestconfig.getoption("--timeout-ms")
    headed = pytestconfig.getoption("--headed")
    headless_flag = pytestconfig.getoption("--headless")

    if browser:
        os.environ["SELENIDAS_BROWSER"] = browser
    if base_url:
        os.environ["SELENIDAS_BASE_URL"] = base_url
    if timeout_ms:
        os.environ["SELENIDAS_TIMEOUT_MS"] = str(timeout_ms)
    # precedence: explicit headless over headed
    if headless_flag:
        os.environ["SELENIDAS_HEADLESS"] = "true"
    elif headed:
        os.environ["SELENIDAS_HEADLESS"] = "false"
    return get_config()


@pytest.fixture()
def driver(config, request):
    driver = create_driver(config)
    yield driver
    # Capture screenshot on failure
    failed = hasattr(request.node, "rep_call") and request.node.rep_call.failed  # type: ignore[attr-defined]
    if failed:
        try:
            import os
            from datetime import datetime

            os.makedirs(config.screenshots_dir, exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            name = f"failed_{request.node.name}_{stamp}.png"
            path = os.path.join(config.screenshots_dir, name)
            driver.save_screenshot(path)
        except Exception:
            pass
    driver.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):  # type: ignore[override]
    outcome = yield  # type: ignore[misc]
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture()
def page(driver, config):
    return Page(driver=driver, config=config)
