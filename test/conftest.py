import hashlib
import os
import re
from pathlib import Path
from typing import AsyncIterator
from config.settings import Settings

import allure
import pytest
import pytest_asyncio
from playwright.async_api import (
    Browser,
    Error as PlaywrightError,
    Page,
    async_playwright,
    expect,
)

from pages.login_page import LoginPage


def pytest_addoption(parser):
    """
    Register custom CLI options for the test suite.
    """
    # -----------------------------------------------------------------
    # Environment selector
    # -----------------------------------------------------------------
    parser.addoption(
        "--env",
        action="store",
        default="qa",
        help="Test environment (qa, prod, dev …)",
    )

    # -----------------------------------------------------------------
    # Browser selector (used by the end‑to‑end matrix)
    # -----------------------------------------------------------------
    parser.addoption(
        "--browser",
        action="store",
        default="chromium",
        help="Playwright browser for UI/E2E tests (chromium, firefox, webkit)",
    )

    # -----------------------------------------------------------------
    # Headed mode flag (visible UI)
    # -----------------------------------------------------------------
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run Playwright browsers in headed (visible UI) mode",
    )

    
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(scope="session")
def app_settings(request) -> Settings:
    """Loads settings once per test session based on the --env flag."""
    env = request.config.getoption("--env")
    return Settings(env=env)

@pytest.fixture(scope="session")
def base_url(app_settings) -> str:
    """Overrides pytest-playwright's default base_url fixture."""
    return app_settings.base_url

@pytest_asyncio.fixture
async def browser(request: pytest.FixtureRequest) -> AsyncIterator[Browser]:
    async with async_playwright() as playwright:
        browser_opt = request.config.getoption("--browser")
        browser_name = browser_opt[0] if isinstance(browser_opt, list) and browser_opt else (browser_opt or "chromium")
        browser_type = getattr(playwright, browser_name)
        browser_instance = await browser_type.launch(
            headless=not request.config.getoption("--headed")
        )
        try:
            yield browser_instance
        finally:
            await browser_instance.close()


@pytest_asyncio.fixture
async def page(
    request: pytest.FixtureRequest,
    browser: Browser,
    app_settings: Settings,
) -> AsyncIterator[Page]:
    context = await browser.new_context(base_url=app_settings.base_url)
    page_instance = await context.new_page()
    page_instance.set_default_timeout(app_settings.timeout)
    await context.tracing.start(screenshots=True, snapshots=True)

    try:
        yield page_instance
    finally:
        call_report = getattr(request.node, "rep_call", None)
        test_failed = call_report is not None and call_report.failed
        try:
            if test_failed:
                try:
                    screenshot = await page_instance.screenshot(full_page=True)
                    allure.attach(
                        screenshot,
                        name="failure-screenshot",
                        attachment_type=allure.attachment_type.PNG,
                    )
                except PlaywrightError as error:
                    allure.attach(
                        f"Screenshot capture failed: {error}",
                        name="screenshot-capture-error",
                        attachment_type=allure.attachment_type.TEXT,
                    )

                trace_path = _trace_path(request.node.nodeid)
                trace_path.parent.mkdir(parents=True, exist_ok=True)
                await context.tracing.stop(path=str(trace_path))
                allure.attach.file(
                    str(trace_path),
                    name="playwright-trace",
                    extension="zip",
                )
            else:
                await context.tracing.stop()
        finally:
            await context.close()


@pytest_asyncio.fixture
async def login_page(page: Page, app_settings: Settings) -> LoginPage:
    page.set_default_timeout(app_settings.timeout)
    return LoginPage(page)


@pytest_asyncio.fixture
async def async_auth_page(page: Page, app_settings: Settings) -> Page:
    credentials = app_settings.credentials_for("standard")
    login = LoginPage(page)
    await login.load(app_settings.login_url)
    await login.enter_username(credentials.username)
    await login.enter_password(credentials.password)
    await login.click_signin_button()
    await expect(page).to_have_url(app_settings.dashboard_url)
    return page


def _trace_path(node_id: str) -> Path:
    worker = os.environ.get("PYTEST_XDIST_WORKER", "worker")
    slug = re.sub(r"[^A-Za-z0-9._-]+", "-", node_id).strip("-")[:80]
    digest = hashlib.sha256(node_id.encode("utf-8")).hexdigest()[:10]
    project_root = Path(__file__).resolve().parent.parent
    return project_root / "reports" / "traces" / f"{worker}-{slug}-{digest}.zip"
