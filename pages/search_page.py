import allure
from selenium.webdriver.common.by import By
from .base_page import BasePage

class SearchPage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, "#small-searchterms")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "input.button-1.search-box-button")
    RESULT_ITEMS = (By.CSS_SELECTOR, "div.item-box")

    # Часто встречающиеся варианты сообщений об отсутствии результатов
    # 1) "No products were found"
    # 2) "No products were found that matched your criteria."
    NO_RESULTS_ANY = (
        By.XPATH,
        "//*[contains(@class,'no-result') or contains(@class,'search-results') or self::p]"
        "[contains(normalize-space(.), 'No products were found') "
        " or contains(normalize-space(.), 'No products were found that matched your criteria')]"
    )

    @allure.step("Выполнить поиск по ключевому слову: {query}")
    def search(self, query):
        # fill() уже делает clear() по умолчанию
        self.fill(self.SEARCH_INPUT, query)
        self.click(self.SEARCH_BUTTON)
        return self

    def should_have_results(self, text_contains=None):
        items = self.wait_all_visible(self.RESULT_ITEMS)
        assert len(items) > 0, "Ожидали хотя бы один товар в результатах"
        if text_contains:
            names = [i.text for i in items]
            assert any(text_contains.lower() in n.lower() for n in names), \
                f"В названиях/описаниях товаров не нашли '{text_contains}'"
        return self

    def should_have_no_results(self):
        # Ждём, пока появится либо сообщение об отсутствии результатов, либо карточки товаров
        # (страница может подтормаживать, даём ей время определиться с состоянием)
        def page_ready(drv):
            # либо хотя бы 1 товар, либо есть любой из вариантов "no results"
            from selenium.common.exceptions import StaleElementReferenceException
            try:
                has_items = len(drv.find_elements(*self.RESULT_ITEMS)) > 0
                has_no_results = len(drv.find_elements(*self.NO_RESULTS_ANY)) > 0
                return has_items or has_no_results
            except StaleElementReferenceException:
                return False

        self.wait.until(page_ready)

        # Если карточек нет — уже хорошо, дополнительно попробуем найти текстовое сообщение
        items = self.driver.find_elements(*self.RESULT_ITEMS)
        if len(items) == 0:
            # best-effort: сообщение может быть в разных контейнерах, поищем по общему XPATH
            no_msg_nodes = self.driver.find_elements(*self.NO_RESULTS_ANY)
            # Если даже текст не нашли — всё равно считаем валидным, т.к. 0 результатов — корректно
            # (но оставим мягкую проверку на URL 'search' для уверенности, что мы на странице поиска)
            assert no_msg_nodes or "search" in self.driver.current_url.lower(), \
                "Ожидали страницу поиска с пустой выдачей"
            return self

        # Если карточки есть — это уже не «пустая» выдача => падаем с подробностями
        sample = [i.text for i in items[:3]]
        assert False, f"Ожидали 0 результатов, но найдено {len(items)}. Примеры карточек: {sample}"