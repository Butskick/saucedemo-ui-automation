import pytest
from pages.login_page import LoginPage
from data.test_data import USERNAME, PASSWORD

#Вход на сайт
def test_open_login_page(page):
        login_page = LoginPage(page)

        login_page.open()

        assert page.title() == "Swag Labs"

#Позитивный тест валидации
def test_success_login(login):
    assert "Products" in login.locator("[data-test='title']").text_content()

#Негативные тесты валидации
@pytest.mark.parametrize(
        "user_name, password, error_message",
        [
            ("substandard_user", PASSWORD, "Epic sadface: Username and password do not match any user in this service"),
            (USERNAME, "secretsauce", "Epic sadface: Username and password do not match any user in this service"),
            ("", PASSWORD, "Epic sadface: Username is required"),
            (USERNAME, "", "Epic sadface: Password is required"),
            (" ", " ", "Epic sadface: Username and password do not match any user in this service"),
        ]
)
def test_wrong_auto(
    page, 
    user_name, 
    password, 
    error_message
    ):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login(user_name, password)

    print(page.locator("[data-test='error']").text_content())
    assert page.locator("[data-test='error']").text_content() == error_message
