import pytest

#Вход на сайт
def test_open_login_page(page):
    page.goto("https://www.saucedemo.com/")
    assert page.title() == "Swag Labs"

#Позитивный тест валидации
def test_success_login(login):
    assert "Products" in login.locator("[data-test='title']").text_content()

#Негативные тесты валидации
@pytest.mark.parametrize(
        "user_name, password, error_message",
        [
            ("substandard_user", "secret_sauce", "Epic sadface: Username and password do not match any user in this service"),
            ("standard_user", "secretsauce", "Epic sadface: Username and password do not match any user in this service"),
            ("", "secret_sauce", "Epic sadface: Username is required"),
            ("standard_user", "", "Epic sadface: Password is required"),
            (" ", " ", "Epic sadface: Username and password do not match any user in this service"),
        ]
)
def test_wrong_auto(
    page, 
    user_name, 
    password, 
    error_message
    ):

    page.goto("https://www.saucedemo.com/")

    page.locator("#user-name").fill(user_name)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()

    print(page.locator("[data-test='error']").text_content())
    assert page.locator("[data-test='error']").text_content() == error_message
