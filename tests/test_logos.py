import pytest
import allure
from constants import SAMOKAT_FULL_URL, DZEN_FULL_URL


@allure.feature("Тестирование логотипов")
class TestLogos:
    """Тесты для проверки переходов по логотипам"""

    @allure.story("Переход по логотипу Самоката")
    @allure.title("Клик по логотипу Самоката открывает главную страницу")
    def test_samokat_logo_redirect(self, setup):
        """Проверка: клик по логотипу Самоката ведёт на главную страницу"""

        with allure.step("Кликаем на логотип Самоката"):
            setup.click_samokat_logo()

        with allure.step("Проверяем, что URL соответствует главной странице Самоката"):
            assert setup.check_url_starts_with(SAMOKAT_FULL_URL), \
                f"Неверный URL после клика на логотип Самоката: {setup.get_current_url()}"

    @allure.story("Переход по логотипу Яндекса")
    @allure.title("Клик по логотипу Яндекса открывает Яндекс или Дзен в новой вкладке")
    def test_yandex_logo_redirect(self, setup):
        """Проверка: логотип Яндекса открывает Яндекс или Дзен"""

        with allure.step("Запоминаем handle главного окна"):
            setup.get_current_window_handle()

        with allure.step("Кликаем на логотип Яндекса"):
            setup.click_yandex_logo()

        with allure.step("Переключаемся на новую вкладку"):
            setup.switch_to_new_tab()

        with allure.step("Проверяем URL новой вкладки"):
            url = setup.get_current_url()
            is_valid = (
                    url.startswith("https://yandex.ru/") or
                    url.startswith("https://dzen.ru/") or
                    ("sso.passport.yandex.ru" in url and "dzen.ru" in url)
            )
            assert is_valid, \
                f"Логотип Яндекса ведёт на неожиданный URL: {url}"