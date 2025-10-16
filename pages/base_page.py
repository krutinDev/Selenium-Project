from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

DEFAULT_TIMEOUT = 10

class BasePage:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(self.driver, DEFAULT_TIMEOUT)

    def open(self, path=""):
        url = path if path.startswith("http") else self.base_url + path
        self.driver.get(url)
        return self

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_all_visible(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def fill(self, locator, text, clear=True):
        el = self.wait_visible(locator)
        if clear:
            el.clear()
        el.send_keys(text)
        return el

    def click(self, locator):
        el = self.wait_clickable(locator)
        el.click()
        return el

    def text_of(self, locator):
        el = self.wait_visible(locator)
        return el.text

    def is_present(self, locator):
        from selenium.common.exceptions import TimeoutException
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_visible(self, locator):
        from selenium.common.exceptions import TimeoutException
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False