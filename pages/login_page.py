import allure
from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    PATH = "login"

    EMAIL = (By.CSS_SELECTOR, "#Email")
    PASSWORD = (By.CSS_SELECTOR, "#Password")
    LOGIN_BTN = (By.CSS_SELECTOR, "input.button-1.login-button")

    # Расширили локаторы ошибок
    ERROR_BOX = (By.CSS_SELECTOR, "div.validation-summary-errors")
    ERROR_LI = (By.CSS_SELECTOR, "div.validation-summary-errors li")

    LOGOUT_LINK = (By.CSS_SELECTOR, "a[href='/logout']")
    MY_ACCOUNT_LINK = (By.CSS_SELECTOR, "a[href='/customer/info']")

    @allure.step("Открыть страницу логина")
    def open_login(self):
        return self.open(self.PATH)

    @allure.step("Логин пользователем: {email}")
    def login(self, email, password):
        self.fill(self.EMAIL, email)
        self.fill(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
        return self

    def should_be_logged_in(self):
        assert self.is_visible(self.LOGOUT_LINK) or self.is_visible(self.MY_ACCOUNT_LINK), \
            "Ожидали наличие ссылок 'Log out' или 'My account' после входа"
        return self

    def should_see_login_error(self):
        # Принимаем любой вариант сообщения: 'Login was unsuccessful...' или 'The credentials provided are incorrect'
        assert self.is_visible(self.ERROR_BOX) or self.is_visible(self.ERROR_LI), \
            "Ожидали сообщение об ошибке логина"
        text = ""
        if self.is_present(self.ERROR_LI):
            text = self.text_of(self.ERROR_LI)
        else:
            text = self.text_of(self.ERROR_BOX)
        tokens = ["Login was unsuccessful", "The credentials provided are incorrect", "unsuccessful", "incorrect", "credentials"]
        assert any(t.lower() in text.lower() for t in tokens), f"Неожиданное сообщение: {text}"
        return self