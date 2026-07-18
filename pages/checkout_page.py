from pages.base_page import BasePage

class CheckoutPage(BasePage):
    
    def fill_info(self, first_name, last_name, postal_code):
        self.page.locator("#first-name").fill(first_name)
        self.page.locator("#last-name").fill(last_name)
        self.page.locator("#postal-code").fill(postal_code)

    def continue_checkout(self):
        self.page.locator("[data-test='continue']").click()

    def get_error(self):
        return self.page.locator("[data-test='error']").text_content()