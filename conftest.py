import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

from pages.main_page import MainPage
from pages.order_page import OrderPage


@pytest.fixture(scope="function")
def driver():
    """Фикстура для инициализации Firefox WebDriver"""
    firefox_options = Options()

    # НЕ добавляем --headless, иначе браузер будет невидимым
    # firefox_options.add_argument("--headless")

    driver = webdriver.Firefox(options=firefox_options)
    driver.set_window_size(1920, 1080)
    driver.implicitly_wait(10)

    yield driver

    driver.quit()


@pytest.fixture()
def main_page(driver):
    """Фикстура для инициализации главной страницы"""
    page = MainPage(driver)
    page.open()
    return page


@pytest.fixture
def setup(main_page):
    """Главная страница (алиас для main_page)"""
    return main_page


@pytest.fixture
def order_page(setup):
    """Объект страницы оформления заказа"""
    return OrderPage(setup.driver)