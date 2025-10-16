import allure
import pytest
from pages.search_page import SearchPage

@allure.epic("Поиск")
@pytest.mark.usefixtures("fresh_session")
class TestSearch:
    @allure.title("Поиск возвращает релевантные результаты")
    @allure.description("Ищем 'computer' и проверяем, что список результатов не пуст и содержит слово 'computer'.")
    def test_search_positive(self, browser, base_url):
        sp = SearchPage(browser, base_url).open()
        sp.search("computer").should_have_results(text_contains="computer")

    @allure.title("Поиск без результатов")
    @allure.description("Ищем случайную строку, ожидаем сообщение об отсутствии результатов.")
    def test_search_no_results(self, browser, base_url):
        sp = SearchPage(browser, base_url).open()
        sp.search("zzzz-no-such-product-12345").should_have_no_results()