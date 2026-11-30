import allure
import pytest
from playwright.async_api import Page, expect
from config.settings import Settings
from pages.login_page import LoginPage


@allure.story("Login Success")
@pytest.mark.regression
@pytest.mark.parametrize(
    "user_type, expected_error",
    [
        ("standard", ""),
        ("locked", "Your account has been suspended. Please contact support."),
        ("frozen", "Your account has been frozen. Please contact support."),
    ],
)
async def test_login(
    page: Page,
    login_page: LoginPage,
    app_settings: Settings,
    user_type: str,
    expected_error: str,
) -> None:
    creds = app_settings.credentials_for(user_type)

    with allure.step(f"Navigate to the login page for user type: {user_type}"):
        await login_page.load(app_settings.login_url)

    with allure.step(f"Enter username and password for user type: {user_type}"):
        await login_page.enter_username(creds.username)
        await login_page.enter_password(creds.password)

    with allure.step("Click sign in button"):
        await login_page.click_signin_button()

    with allure.step("Verify the login result"):
        if user_type == "standard":
            await expect(page).to_have_url(app_settings.dashboard_url)
        elif user_type == "frozen":
            await expect(page).to_have_url(app_settings.dashboard_url)   # expects navigation to dashboard
            await expect(login_page.error_alert_frozen_account()).to_have_text(expected_error)
           # assert alert_text.strip() == expected_error, f"Expected '{expected_error}', but got '{alert_text}'"
        elif user_type == "locked":
            locked_alert = await login_page.error_alert_locked_user()   # get the Locator (no await needed, just call)
            await expect(locked_alert).to_have_text(expected_error)