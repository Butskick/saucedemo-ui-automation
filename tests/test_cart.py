from pages.base_page import BasePage
from pages.inventory_page import InventoryPage

#Добавить товар в корзину
def test_add_product_to_cart(cart):

    assert "Remove" in cart.locator("[data-test='remove-sauce-labs-backpack']").text_content()

#Удалить товар из корзины
def test_delete_product_from_cart(cart):
    
    cart.locator("#remove-sauce-labs-backpack").click()

    assert "Add to cart" in cart.locator("[data-test='add-to-cart-sauce-labs-backpack']").text_content()

#Добавить два товара в корзину
def test_add_two_product_to_cart(cart):

    inventory = InventoryPage(cart)

    inventory.add_bike_light()

    assert "Remove" in cart.locator("[data-test='remove-sauce-labs-backpack']").text_content()
    assert "Remove" in cart.locator("[data-test='remove-sauce-labs-bike-light']").text_content()
    assert cart.locator(".shopping_cart_badge").text_content() == "2"

#Проверить количество товаров в корзине
def test_check_cart_count(cart):

    assert cart.locator(".shopping_cart_badge").text_content() == "1"

#Открыть корзину после добавления двух товаров
def test_open_cart_with_two_items(cart_two_items):

    print(cart_two_items.locator("[data-test='inventory-item']").count())

    assert cart_two_items.locator(".shopping_cart_badge").text_content() == "2"
    assert "Sauce Labs Backpack" in cart_two_items.locator("[data-test='inventory-item-name']").nth(0).text_content()
    assert "Sauce Labs Bike Light" in cart_two_items.locator("[data-test='inventory-item-name']").nth(1).text_content()

