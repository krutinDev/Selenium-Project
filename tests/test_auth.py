import allure
import pytest
from pages.login_page import LoginPage
from pages.register_page import RegisterPage

@allure.epic("Аутентификация")
@allure.feature("Логин")
@pytest.mark.usefixtures("fresh_session")
class TestAuth:
    @allure.title("Успешный вход с корректными учетными данными")
    @allure.description("Предусловие: создать пользователя через UI, затем выполнить вход с этими данными.")
    def test_login_success(self, browser, base_url, user_data):
        # Предусловие: зарегистрировать пользователя
        reg = RegisterPage(browser, base_url).open_register()
        reg.fill_form(user_data).submit().should_be_registered()

        # Выходим и логинимся
        browser.get(base_url + "logout")
        lp = LoginPage(browser, base_url).open_login()
        lp.login(user_data["email"], user_data["password"]).should_be_logged_in()

    @allure.title("Ошибка входа при неверном пароле")
    @allure.description("Проверяем, что при неверных учетных данных выводится предупреждение.")
    def test_login_wrong_password(self, browser, base_url, user_data):
        # Подготовка: валидный пользователь
        reg = RegisterPage(browser, base_url).open_register()
        reg.fill_form(user_data).submit().should_be_registered()
        browser.get(base_url + "logout")

        # Неверный пароль
        wrong_pwd = user_data["password"] + "x"
        lp = LoginPage(browser, base_url).open_login()
        lp.login(user_data["email"], wrong_pwd).should_see_login_error()