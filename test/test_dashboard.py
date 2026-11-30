import allure
import pytest
from playwright.async_api import Page, expect
from config.settings import Settings
from pages.dashboard_page import DashboardPage


@allure.story("Dashboard Page UI Validation")
@pytest.mark.regression
@pytest.mark.asyncio
async def test_dashboard_page_ui_validation(app_settings:Settings, async_auth_page: Page,) -> None:
    
    dashboard_page = DashboardPage(async_auth_page)
    with allure.step("Navigate to the dashboard page"):
        await dashboard_page.load(app_settings.dashboard_url)

    with allure.step("Verify the welcome message"):
        welcome_message = await dashboard_page.get_welcome_message()
        assert welcome_message == "Welcome back, Alex", f"Expected 'Welcome back, Alex', but got '{welcome_message}'"

    with allure.step("Verify the total net worth"):
        total_networth = await dashboard_page.get_total_networth()
        assert total_networth == "$17,050.00", f"Expected '$17,050.00', but got '{total_networth}'"

    with allure.step("Verify the net change"):
        net_change = await dashboard_page.get_Net_Change()
        assert net_change == "+$0.00", f"Expected '+$0.00', but got '{net_change}'"

    with allure.step("Verify the monthly income"):
        monthly_income = await dashboard_page.get_monthly_income()
        assert monthly_income == "+$0.00", f"Expected '+$0.00', but got '{monthly_income}'"

    with allure.step("Verify the monthly expenses"):
        monthly_expenses = await dashboard_page.get_monthly_expenses()
        assert monthly_expenses == "-$0.00", f"Expected '-$0.00', but got '{monthly_expenses}'"



@allure.story("Dashboard Page QuickLinks Validation")
@pytest.mark.regression
@pytest.mark.asyncio
async def test_dashboard_page_quicklinks_validation(app_settings: Settings, async_auth_page: Page) -> None:
    dashboard_page = DashboardPage(async_auth_page)
    with allure.step("Navigate to the dashboard page"):
        await dashboard_page.load(app_settings.dashboard_url)

    with allure.step("Verify the Transfer Money quick links"):
        await dashboard_page.click_transfer()
        await expect(dashboard_page.page).to_have_url(app_settings.base_url + "/transfer")