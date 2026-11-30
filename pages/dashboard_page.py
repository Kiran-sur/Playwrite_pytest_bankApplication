from playwright.async_api import Locator, Page

from pages.base_page import BasePage


class DashboardPage(BasePage):




    def __init__(self, page: Page) -> None:
        super().__init__(page)


    WelcomeText = "Welcome back, Alex"
    TotalNetworth = "stat-card-net-worth-value"
    NetChange = "stat-card-value"
    Income = "Monthly income amount"
    Expenses = "Monthly expenses amount"
    Transfer = "quick-action-transfer"
    SendMoney = "quick-action-send-money"
    BillPay = "quick-action-bill-pay"
    ApplyLoan = "quick-action-apply-loan"
    Transactions = "quick-action-transactions"
    view_all_transactions = "View all"

    async def load(self, dashboard_url: str) -> None:
        await self.navigate(dashboard_url)

    async def get_welcome_message(self) -> str:
        welcome_message_locator: Locator = self.page.get_by_text( self.WelcomeText, exact=True)
        return await welcome_message_locator.inner_text()

    async def get_total_networth(self) -> str:
        total_networth_locator: Locator = self.page.get_by_test_id(self.TotalNetworth)
        return await total_networth_locator.inner_text()

    async def get_Net_Change(self) -> str:
        net_change_locator: Locator = self.page.get_by_test_id(self.NetChange)
        return await net_change_locator.inner_text()

    async def get_monthly_income(self) -> str:
        monthly_income_locator: Locator = self.page.locator(".rounded-xl", has_text="Income").locator("p.text-xl")
        return await monthly_income_locator.inner_text()

    async def get_monthly_expenses(self) -> str:
        monthly_expenses_locator: Locator = self.page.locator(".rounded-xl", has_text="Expenses").locator("p.text-xl")
        return await monthly_expenses_locator.inner_text()

    async def get_transfer_money(self) -> Locator:
        return self.page.get_by_test_id(self.Transfer)

    async def get_send_money(self) -> Locator:
        return self.page.get_by_test_id(self.SendMoney)
        
    
    async def get_bill_pay(self) -> Locator:
        return self.page.get_by_test_id(self.BillPay)

    async def get_apply_loan(self) -> Locator:
        return self.page.get_by_test_id(self.ApplyLoan)

    async def get_transactions(self) -> Locator:
        return self.page.get_by_test_id(self.Transactions)

    async def get_view_all_transactions(self) -> Locator:
        return self.page.get_by_role("button", name=self.view_all_transactions, exact=True)


    #actions

    async def click_transfer(self) -> None:
         locator = await self.get_transfer_money()
         await locator.click()

    async def click_send_money(self) -> None:
        locator = await self.get_send_money()
        await locator.click()

    async def click_bill_pay(self) -> None:
        locator = await self.get_bill_pay()
        await locator.click()

    async def click_apply_loan(self) -> None:
        locator = await self.get_apply_loan()
        await locator.click()

    async def click_transactions(self) -> None:
        locator = await self.get_transactions()
        await locator.click()

    async def click_view_all_transactions(self) -> None:
        locator = await self.get_view_all_transactions()
        await locator.click()