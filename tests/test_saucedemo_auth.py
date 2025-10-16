import allure
import pytest
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SauceLoginPage(BasePage):
    PATH = ""

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    INVENTORY_CONTAINER = (By.ID, "inventory_container")

    @allure.step("Открыть SauceDemo")
    def open_login(self):
        return self.open(self.PATH)

    @allure.step("Логин: {username}")
    def login(self, username, password):
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
        return self

    def should_be_logged_in(self):
        assert self.is_visible(self.INVENTORY_CONTAINER) or "inventory.html" in self.driver.current_url, \
            "Ожидали переход на страницу каталога после входа"
        return self

    def should_see_error(self):
        assert self.is_visible(self.ERROR), "Ожидали сообщение об ошибке логина"
        return self

@allure.epic("SauceDemo")
@allure.feature("Логин")
@pytest.mark.usefixtures("fresh_session")
class TestSauceAuth:
    @pytest.fixture
    def saucedemo_base(self, browser):
        # Для этих тестов — жёстко используем базовый URL SauceDemo
        return "https://www.saucedemo.com/"

    @allure.title("Успешный вход на SauceDemo")
    def test_sauce_login_success(self, browser, saucedemo_base):
        lp = SauceLoginPage(browser, saucedemo_base).open_login()
        lp.login("standard_user", "secret_sauce").should_be_logged_in()

    @allure.title("Ошибка входа при неверных данных на SauceDemo")
    def test_sauce_login_wrong(self, browser, saucedemo_base):
        lp = SauceLoginPage(browser, saucedemo_base).open_login()
        lp.login("standard_user", "wrong_password").should_see_error()