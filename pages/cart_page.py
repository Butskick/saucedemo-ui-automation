from pages.base_page import BasePage

class CartPage(BasePage):

    def checkout(self):
        self.page.locator("[data-test='checkout']").click()
        self.page.wait_for_url("**/checkout-step-one.html")