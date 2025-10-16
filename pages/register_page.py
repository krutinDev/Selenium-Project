import allure
from selenium.webdriver.common.by import By
from .base_page import BasePage

class RegisterPage(BasePage):
    PATH = "register"

    GENDER_MALE = (By.CSS_SELECTOR, "#gender-male")
    GENDER_FEMALE = (By.CSS_SELECTOR, "#gender-female")
    FIRSTNAME = (By.CSS_SELECTOR, "#FirstName")
    LASTNAME = (By.CSS_SELECTOR, "#LastName")
    EMAIL = (By.CSS_SELECTOR, "#Email")
    PASSWORD = (By.CSS_SELECTOR, "#Password")
    CONFIRM = (By.CSS_SELECTOR, "#ConfirmPassword")
    REGISTER_BTN = (By.CSS_SELECTOR, "#register-button")
    SUCCESS_RESULT = (By.CSS_SELECTOR, "div.result")
    CONTINUE_BTN = (By.CSS_SELECTOR, "input.button-1.register-continue-button, a.register-continue-button")
    VALIDATION_SUMMARY = (By.CSS_SELECTOR, "div.validation-summary-errors li")

    @allure.step("Открыть страницу регистрации")
    def open_register(self):
        return self.open(self.PATH)

    @allure.step("Заполнить форму регистрации")
    def fill_form(self, data):
        if data.get("gender", "male").lower().startswith("m"):
            self.click(self.GENDER_MALE)
        else:
            self.click(self.GENDER_FEMALE)
        self.fill(self.FIRSTNAME, data["firstname"])
        self.fill(self.LASTNAME, data["lastname"])
        self.fill(self.EMAIL, data["email"])
        self.fill(self.PASSWORD, data["password"])
        self.fill(self.CONFIRM, data["password"])
        return self

    @allure.step("Отправить форму регистрации")
    def submit(self):
        self.click(self.REGISTER_BTN)
        return self

    def should_be_registered(self):
        assert self.is_visible(self.SUCCESS_RESULT), "Ожидали блок результата регистрации"
        text = self.text_of(self.SUCCESS_RESULT)
        assert "Your registration completed" in text, f"Неожиданный текст успеха: {text}"
        return self

    def should_see_duplicate_error(self):
        assert self.is_visible(self.VALIDATION_SUMMARY), "Ожидали сообщение об уже зарегистрированном email"
        text = self.text_of(self.VALIDATION_SUMMARY)
        assert "The specified email already exists" in text or "already exists" in text.lower(), f"Неожиданное сообщение: {text}"
        return self