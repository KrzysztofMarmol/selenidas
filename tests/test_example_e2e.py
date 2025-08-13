from __future__ import annotations

import os

import pytest

RUN_E2E = os.getenv("RUN_E2E") == "1"


@pytest.mark.skipif(not RUN_E2E, reason="Set RUN_E2E=1 to run browser E2E test")
def test_example_visit_and_title(page):
    page.goto("https://example.com")
    assert "Example Domain" in page.title
