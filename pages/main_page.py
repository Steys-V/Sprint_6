from selenium.webdriver.support import expected_conditions as EC
import allure
from pages.base_page import BasePage
from locators.main_page_locators import (
    ORDER_BUTTON_HEADER,
    SAMOKAT_LOGO,
    YANDEX_LOGO,
    FAQ_SECTION,
    ACCORDION_BUTTONS,
    ACCORDION_PANELS
)
from constants import MAIN_SITE_URL  # <-- 1. Импортируем константу


class MainPage(BasePage):
    """Класс для работы с главной страницей"""

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(MAIN_SITE_URL)  # <-- 2. Используем константу вместо строки
        self.wait.until(EC.presence_of_element_located(SAMOKAT_LOGO))
        return self

    @allure.step("Нажать кнопку 'Заказать' в шапке")
    def click_order_button_header(self):
        self.click_element(ORDER_BUTTON_HEADER)

    @allure.step("Кликнуть на логотип Самоката")
    def click_samokat_logo(self):
        self.click_element(SAMOKAT_LOGO)

    @allure.step("Кликнуть на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(YANDEX_LOGO)

    @allure.step("Получить handle текущего окна")
    def get_current_window_handle(self):
        """Получить handle текущего окна"""
        return self.driver.current_window_handle

    @allure.step("Получить количество открытых окон")
    def get_windows_count(self):
        """Получить количество открытых окон"""
        return len(self.driver.window_handles)

    @allure.step("Подождать появления новой вкладки")
    def wait_for_new_window(self, timeout=10):
        """Подождать, пока появится новая вкладка"""
        initial_count = len(self.driver.window_handles)
        # Используем self.wait из BasePage вместо создания нового WebDriverWait
        self.wait.until(
            lambda driver: len(driver.window_handles) > initial_count
        )

    @allure.step("Переключиться на последнее открытое окно")
    def switch_to_last_window(self):
        """Переключиться на последнее окно (новое)"""
        self.wait_for_new_window()  # <-- Сначала гарантированно ждем появления
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[-1])
        self.wait.until(lambda driver: driver.current_url != "about:blank")

    @allure.step("Переключиться на главное окно")
    def switch_to_main_window(self):
        self.driver.switch_to.window(self.driver.window_handles[0])

    @allure.step("Закрыть текущее окно")
    def close_current_window(self):
        """Закрыть текущее окно"""
        self.driver.close()

    @allure.step("Переключиться на окно по handle")
    def switch_to_window(self, handle):
        """Переключиться на окно по handle"""
        self.driver.switch_to.window(handle)

    @allure.step("Прокрутить к разделу FAQ")
    def scroll_to_faq(self):
        self.scroll_to_element(FAQ_SECTION)

    @allure.step("Кликнуть на вопрос FAQ по индексу")
    def click_faq_question(self, index):
        self.scroll_to_faq()
        buttons = self.wait.until(EC.presence_of_all_elements_located(ACCORDION_BUTTONS))
        if index < len(buttons):
            buttons[index].click()
        else:
            raise IndexError(f"Индекс {index} выходит за диапазон. Найдено вопросов: {len(buttons)}")

    @allure.step("Проверить, что ответ на вопрос виден")
    def is_faq_answer_visible(self, index):
        panels = self.find_elements(ACCORDION_PANELS)
        panel = panels[index]
        is_hidden = panel.get_attribute("hidden")
        return is_hidden is None

    @allure.step("Получить текст вопроса FAQ")
    def get_faq_question_text(self, index):
        buttons = self.find_elements(ACCORDION_BUTTONS)
        return buttons[index].text

    @allure.step("Получить текст ответа FAQ")
    def get_faq_answer_text(self, index):
        panels = self.find_elements(ACCORDION_PANELS)
        return panels[index].text