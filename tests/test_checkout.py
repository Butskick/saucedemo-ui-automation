import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from data.test_data import FIRST_NAME, LAST_NAME, POSTAL_CODE

#Базовый сценарий
def test_checkout_success(open_cart):

    assert open_cart.locator(".shopping_cart_badge").text_content() == "1"
    assert "Sauce Labs Backpack" in open_cart.locator("[data-test='item-4-title-link']").text_content()

    cart_page = CartPage(open_cart)
    cart_page.checkout()

    assert "Checkout: Your Information" in open_cart.locator("[data-test='title']").text_content()

    checkout_page = CheckoutPage(open_cart)

    checkout_page.fill_info(FIRST_NAME, LAST_NAME, POSTAL_CODE)
    checkout_page.continue_checkout()

    assert open_cart.locator("[data-test='title']").text_content() == "Checkout: Overview"
    
    open_cart.locator("#finish").click()

    assert open_cart.locator("[data-test='complete-header']").text_content() == "Thank you for your order!"

#Валидация формы
@pytest.mark.parametrize(
        "first_name, last_name, postal_code, error_message",
        [
            ("", LAST_NAME, POSTAL_CODE, "Error: First Name is required"),
            (FIRST_NAME, "", POSTAL_CODE, "Error: Last Name is required"),
            (FIRST_NAME, LAST_NAME, "", "Error: Postal Code is required"),
        ]
)
def test_checkout_empty_field(
    checkout, 
    first_name,
    last_name,
    postal_code,
    error_message 
    ): 

    print(checkout.url)
    print(checkout.locator("[data-test='title']").text_content())

    checkout_page = CheckoutPage(checkout)

    checkout_page.fill_info(
    first_name,
    last_name,
    postal_code)
    checkout_page.continue_checkout()

    assert checkout_page.get_error() == error_message

#Проверка корзины перед checkout

def test_checkout_from_cart_with_one_item(open_cart):

    assert open_cart.locator("[data-test='inventory-item']").count() == 1   

def test_checkout_from_cart_with_multiple_items(cart_two_items): 

    assert cart_two_items.locator("[data-test='inventory-item']").count() == 2
    assert "Sauce Labs Backpack" in cart_two_items.locator("[data-test='item-4-title-link']").text_content()
    assert "Sauce Labs Bike Light" in cart_two_items.locator("[data-test='item-0-title-link']").text_content()

    cart_page = CartPage(cart_two_items)
    cart_page.checkout()

    checkout_page = CheckoutPage(cart_two_items)

    checkout_page.fill_info(FIRST_NAME, LAST_NAME, POSTAL_CODE)
    checkout_page.continue_checkout()

    assert "Checkout: Overview" in cart_two_items.locator("[data-test='title']").text_content()
    assert cart_two_items.locator("[data-test='inventory-item']").count() > 1

#Отмена процесса
def test_checkout_cancel_from_information_page(info): 

    info.locator("#cancel").click()

    assert info.locator("[data-test='title']").text_content() == "Products"

#Граница/логика 
def test_checkout_without_items(login): 

    inventory = InventoryPage(login)
    inventory.open_cart()

    cart_page = CartPage(login)
    cart_page.checkout()

    checkout_page = CheckoutPage(login)

    checkout_page.fill_info(FIRST_NAME, LAST_NAME, POSTAL_CODE)
    checkout_page.continue_checkout()

    login.locator("#finish").click() 

    assert login.locator("[data-test='complete-header']").text_content() == "Thank you for your order!" #Странное, но валидное поведение