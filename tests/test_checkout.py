import pytest

#Базовый сценарий
def test_checkout_success(open_cart):

    assert open_cart.locator(".shopping_cart_badge").text_content() == "1"
    assert "Sauce Labs Backpack" in open_cart.locator("[data-test='item-4-title-link']").text_content()

    open_cart.locator("[data-test='checkout']").click()

    assert "Checkout: Your Information" in open_cart.locator("[data-test='title']").text_content()

    open_cart.locator("#first-name").fill("Imya")
    open_cart.locator("#last-name").fill("Familiya")
    open_cart.locator("#postal-code").fill("644000")
    open_cart.locator("[data-test='continue']").click()

    assert open_cart.locator("[data-test='title']").text_content() == "Checkout: Overview"
    
    open_cart.locator("#finish").click()

    assert open_cart.locator("[data-test='complete-header']").text_content() == "Thank you for your order!"

#Валидация формы
@pytest.mark.parametrize(
        "first_name, last_name, postal_code, error_message",
        [
            ("", "Familiya", "644000", "Error: First Name is required"),
            ("Imya", "", "644000", "Error: Last Name is required"),
            ("Imya", "Familiya", "", "Error: Postal Code is required"),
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

    checkout.locator("#first-name").fill(first_name)
    checkout.locator("#last-name").fill(last_name)
    checkout.locator("#postal-code").fill(postal_code)
    checkout.locator("[data-test='continue']").click()

    assert checkout.locator("[data-test='error']").text_content() == error_message

#Проверка корзины перед checkout

def test_checkout_from_cart_with_one_item(open_cart): 

    assert open_cart.locator("[data-test='inventory-item']").count() == 1   

def test_checkout_from_cart_with_multiple_items(cart_two_items): 

    assert cart_two_items.locator("[data-test='inventory-item']").count() == 2
    assert "Sauce Labs Backpack" in cart_two_items.locator("[data-test='item-4-title-link']").text_content()
    assert "Sauce Labs Bike Light" in cart_two_items.locator("[data-test='item-0-title-link']").text_content()

    cart_two_items.locator("[data-test='checkout']").click()

    assert "Checkout: Your Information" in cart_two_items.locator("[data-test='title']").text_content()

    cart_two_items.locator("#first-name").fill("Imya")
    cart_two_items.locator("#last-name").fill("Familiya")
    cart_two_items.locator("#postal-code").fill("644000")
    cart_two_items.locator("[data-test='continue']").click()

    assert cart_two_items.locator("[data-test='inventory-item']").count() > 1

#Отмена процесса
def test_checkout_cancel_from_information_page(info): 

    info.locator("#cancel").click()

    assert info.locator("[data-test='title']").text_content() == "Products"

#Граница/логика 
def test_checkout_without_items(login): 

    login.locator(".shopping_cart_link").click()

    login.locator("[data-test='checkout']").click()

    login.locator("#first-name").fill("Imya") 
    login.locator("#last-name").fill("Familiya") 
    login.locator("#postal-code").fill("644000") 
    login.locator("[data-test='continue']").click()

    login.locator("#finish").click() 

    assert login.locator("[data-test='complete-header']").text_content() == "Thank you for your order!" #Странное, но валидное поведение