import allure
import pytest
from pages.register_page import RegisterPage

@allure.epic("Регистрация")
@pytest.mark.usefixtures("fresh_session")
class TestRegistration:
    @allure.title("Успешная регистрация нового пользователя")
    @allure.description("Пользователь может создать новую учетную запись и увидеть сообщение об успехе.")
    def test_registration_success(self, browser, base_url, user_data):
        reg = RegisterPage(browser, base_url).open_register()
        reg.fill_form(user_data).submit().should_be_registered()

    @allure.title("Повторная регистрация с уже существующим email")
    @allure.description("Повторная регистрация с тем же email должна выдавать ошибку о дубликате.")
    def test_registration_duplicate(self, browser, base_url, user_data):
        # Шаг 1: регистрируемся
        reg = RegisterPage(browser, base_url).open_register()
        reg.fill_form(user_data).submit().should_be_registered()

        # Шаг 2: пробуем зарегистрироваться с тем же email
        browser.get(base_url + RegisterPage.PATH)
        reg2 = RegisterPage(browser, base_url)
        reg2.fill_form(user_data).submit().should_see_duplicate_error()