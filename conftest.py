import pytest
from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from data.test_data import USERNAME, PASSWORD, FIRST_NAME, LAST_NAME, POSTAL_CODE

#Авторизация
@pytest.fixture
def login(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login(USERNAME, PASSWORD)

    return page

#Добавить в корзину
@pytest.fixture
def cart(login):

    inventory = InventoryPage(login)

    inventory.add_backpack()

    return login

#Открыть корзину
@pytest.fixture
def open_cart(cart):

    inventory = InventoryPage(cart)

    inventory.open_cart()

    return cart

#Добавить два товара и открыть корзину
@pytest.fixture
def cart_two_items(login):
    
    inventory = InventoryPage(login)

    inventory.add_backpack()
    inventory.add_bike_light()
    inventory.open_cart()

    return login

#Оформить заказ
@pytest.fixture
def checkout(open_cart):

    cart_page = CartPage(open_cart)

    cart_page.checkout()

    return open_cart


#Данные пользователя
@pytest.fixture
def info(checkout):

    checkout_page = CheckoutPage(checkout)

    checkout_page.fill_info(FIRST_NAME, LAST_NAME, POSTAL_CODE)
    checkout_page.continue_checkout()

    return checkout

