from playwright.async_api import Locator, Page, expect

from config import settings
from pages.base_page import BasePage
import allure


class LoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

 # locaters
    async def load(self, login_url: str) -> None:
        await self.navigate(login_url)

    def signin_button(self) -> Locator:
        return self.page.get_by_role("button", name="Sign In")

    def username_input(self) -> Locator:
        return self.page.get_by_placeholder("Enter username")

    def password_input(self) -> Locator:
        return self.page.get_by_placeholder("Enter password")

    def error_alert_locked_user(self) -> Locator:
        return self.page.get_by_text(
            "Your account has been suspended. Please contact support.",
            exact=True,
        )

    def error_alert_frozen_user(self) -> Locator:
        return self.page.get_by_text (
            "Actions disabled — your account is frozen. Contact support to unfreeze. ",
            exact=True,
        )

    def remember_me_checkbox(self) -> Locator:
        return self.page.get_by_role("checkbox", name="Remember me")
    

    
   #action methods
    async def click_signin_button(self) -> None:
        await self.signin_button().click()

    async def enter_username(self, username: str) -> None:
        await self.username_input().fill(username)

    async def enter_password(self, password: str) -> None:
        await self.password_input().fill(password)

    async def get_error_alert_invalid_email(self) -> str:
        return await self.error_alert_invalid_email().inner_text()

    async def get_success_alert(self) -> str:
        return await self.success_alert().inner_text()

    async def click_remember_me_checkbox(self) -> None:
        await self.remember_me_checkbox().click()
