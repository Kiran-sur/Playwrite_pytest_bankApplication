from playwright.async_api import Locator, Page

from pages.base_page import BasePage


class DashboardPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    async def load(self, dashboard_url: str) -> None:
        await self.navigate(dashboard_url)

    def destination_input(self) -> Locator:
        return self.page.get_by_placeholder("Destination")

    def source_input(self) -> Locator:
        return self.page.get_by_placeholder("Source Location")

    def date_input(self) -> Locator:
        return self.page.get_by_title("Show date picker")

    def select_class_input(self) -> Locator:
        return self.page.get_by_label("All Classes")

    async def fill_source(self, text: str) -> None:
        await self.source_input().fill(text)

    async def fill_destination(self, text: str) -> None:
        await self.destination_input().fill(text)
