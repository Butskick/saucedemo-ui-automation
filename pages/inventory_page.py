from pages.base_page import BasePage

class InventoryPage(BasePage):

    def add_backpack(self):
        self.page.locator("#add-to-cart-sauce-labs-backpack").click()
    
    def add_bike_light(self):
        self.page.locator("#add-to-cart-sauce-labs-bike-light").click()

    def open_cart(self):
        self.page.locator(".shopping_cart_link").click()
        self.page.wait_for_url("**/cart.html")