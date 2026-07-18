from pages.base_page import BasePage

class LoginPage(BasePage):                       # Создать класс для страницы логина

    def open(self):                    # Метод открытия страницы
        self.page.goto("https://www.saucedemo.com/")            # Открывать сайт

    def login(self, username, password):   # Метод авторизации
        self.page.locator("#user-name").fill(username)      # Ввести логин
        self.page.locator("#password").fill(password)  # Ввести пароль
        self.page.locator("#login-button").click()      # Нажать кнопку входа