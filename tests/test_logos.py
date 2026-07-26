import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages.main_page import MainPage


@allure.feature("Тестирование логотипов")
class TestLogos:
    """Тесты для проверки переходов по логотипам"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Инициализация страницы"""
        self.main_page = MainPage(driver).open()
        self.driver = driver  # ← ДОБАВИТЬ ЭТУ СТРОКУ!

    @allure.story("Переход по логотипу Самоката")
    @allure.title("Клик по логотипу Самоката открывает главную страницу")
    def test_samokat_logo_redirect(self):
        """Проверка: клик по логотипу Самоката ведёт на главную страницу"""

        with allure.step("Кликаем на логотип Самоката"):
            self.main_page.click_samokat_logo()

        with allure.step("Проверяем, что остались на главной странице Самоката"):
            assert self.main_page.check_url_contains("qa-scooter"), \
                f"Неверный URL после клика на логотип Самоката: {self.driver.current_url}"

    @allure.story("Переход по логотипу Яндекса")
    @allure.title("Клик по логотипу Яндекса открывает Дзен в новой вкладке")
    def test_yandex_logo_redirect(self):
        """Проверка: клик по логотипу Яндекса открывает Дзен в новой вкладке"""

        # Запоминаем главное окно и количество вкладок
        main_window = self.driver.current_window_handle
        initial_windows_count = len(self.driver.window_handles)

        with allure.step("Кликаем на логотип Яндекса"):
            self.main_page.click_yandex_logo()

        with allure.step("Ждём появления новой вкладки"):
            WebDriverWait(self.driver, 10).until(
                lambda driver: len(driver.window_handles) > initial_windows_count
            )

        with allure.step("Переключаемся на новую вкладку"):
            self.main_page.switch_to_last_window()

        with allure.step("Проверяем, что открылся Дзен"):
            assert self.main_page.check_url_contains("dzen"), \
                f"Неверный URL: {self.driver.current_url}"

        with allure.step("Закрываем вкладку Дзена и возвращаемся"):
            self.driver.close()
            self.driver.switch_to.window(main_window)