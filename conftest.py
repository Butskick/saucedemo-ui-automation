import pytest

#Авторизация
@pytest.fixture
def login(page):
    page.goto("https://www.saucedemo.com/")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    return page

#Добавить в корзину
@pytest.fixture
def cart(login):

    login.locator("#add-to-cart-sauce-labs-backpack").click()

    return login

#Открыть корзину
@pytest.fixture
def open_cart(cart):

    cart.locator(".shopping_cart_badge").click()
    cart.wait_for_url("**/cart.html")

    return cart

#Добавить два товара и открыть корзину
@pytest.fixture
def cart_two_items(login):
    
    login.locator("#add-to-cart-sauce-labs-backpack").click()
    login.locator("#add-to-cart-sauce-labs-bike-light").click()
    login.locator(".shopping_cart_badge").click()
    login.wait_for_url("**/cart.html")

    return login

#Оформить заказ
@pytest.fixture
def checkout(open_cart):

    open_cart.locator("[data-test='checkout']").click()
    open_cart.wait_for_url("**/checkout-step-one.html")

    return open_cart


#Данные пользователя
@pytest.fixture
def info(checkout):

    checkout.locator("#first-name").fill("Imya") 
    checkout.locator("#last-name").fill("Familiya") 
    checkout.locator("#postal-code").fill("644000") 
    checkout.locator("[data-test='continue']").click()

    return checkout

