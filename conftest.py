import os
import time
import pytest
import allure

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def pytest_addoption(parser):
    parser.addoption(
        "--base-url",
        action="store",
        default=os.environ.get("BASE_URL", "https://demowebshop.tricentis.com/"),
        help="Base URL of target site"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode"
    )

@pytest.fixture(scope="session")
def base_url(pytestconfig):
    url = pytestconfig.getoption("--base-url")
    if not url.endswith("/"):
        url += "/"
    return url

@pytest.fixture(scope="session")
def browser(pytestconfig):
    headless = pytestconfig.getoption("--headless")
    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,900")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.set_page_load_timeout(30)
    yield driver
    driver.quit()

@pytest.fixture
def fresh_session(browser, base_url):
    # Сбрасываем сессию перед каждым тестом
    browser.get(base_url + "logout")
    yield browser

@pytest.fixture
def unique_email():
    ts = int(time.time() * 1000)
    return f"test_{ts}@example.com"

@pytest.fixture
def user_data(unique_email):
    return {
        "firstname": "Test",
        "lastname": "User",
        "email": unique_email,
        "password": "P@ssw0rd1",
        "gender": "male",  # male/female
    }

# Хук: прикрепляем скриншоты и исходник страницы в Allure при падениях
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("browser")
        if driver:
            try:
                png = driver.get_screenshot_as_png()
                allure.attach(png, name="screenshot", attachment_type=allure.attachment_type.PNG)
            except Exception:
                pass
            try:
                html = driver.page_source
                allure.attach(html, name="page_source", attachment_type=allure.attachment_type.HTML)
            except Exception:
                pass