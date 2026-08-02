import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.main_page import MainPage


@pytest.fixture(scope="function")
def driver():
    """Фикстура для инициализации WebDriver"""
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)

    yield driver

    driver.quit()


@pytest.fixture()
def setup(driver):
    """Фикстура для инициализации главной страницы"""
    main_page = MainPage(driver).open()
    return main_page  # ← ОБЯЗАТЕЛЬНО ДОБАВИТЬ return!