import allure
from pages.base_page import BasePage
from locators.main_page_locators import (
    ORDER_BUTTON_HEADER,
    SAMOKAT_LOGO,
    YANDEX_LOGO,
    FAQ_SECTION,
    ACCORDION_BUTTONS,
    ACCORDION_PANELS,
)
from constants import MAIN_SITE_URL


class MainPage(BasePage):
    """Класс для работы с главной страницей"""

    @allure.step("Открыть главную страницу")
    def open(self):
        super().open(MAIN_SITE_URL)
        self.wait_for_element(SAMOKAT_LOGO)

    @allure.step("Нажать кнопку 'Заказать' в шапке")
    def click_order_button_header(self):
        self.click_element(ORDER_BUTTON_HEADER)

    @allure.step("Кликнуть на логотип Самоката")
    def click_samokat_logo(self):
        self.click_element(SAMOKAT_LOGO)

    @allure.step("Кликнуть на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(YANDEX_LOGO)

    @allure.step("Переключиться на новую вкладку с ожиданием")
    def switch_to_new_tab(self):
        """Переключиться на новую вкладку с ожиданием её появления"""
        self.wait_for_new_window()
        self.switch_to_last_window()

    @allure.step("Закрыть вкладку и вернуться на главную")
    def close_tab_and_return(self, main_window_handle):
        """Закрыть текущую вкладку и вернуться на главную"""
        self.close_current_window()
        self.switch_to_window(main_window_handle)

    @allure.step("Прокрутить к разделу FAQ")
    def scroll_to_faq(self):
        self.scroll_to_element(FAQ_SECTION)

    @allure.step("Кликнуть на вопрос FAQ по индексу")
    def click_faq_question(self, index):
        self.scroll_to_faq()
        buttons = self.wait_for_elements(ACCORDION_BUTTONS)
        if index < len(buttons):
            buttons[index].click()
        else:
            raise IndexError(f"Индекс {index} выходит за диапазон. Найдено вопросов: {len(buttons)}")

    @allure.step("Проверить, что ответ на вопрос виден")
    def is_faq_answer_visible(self, index):
        panels = self.find_elements(ACCORDION_PANELS)
        return panels[index].get_attribute("hidden") is None

    @allure.step("Получить текст вопроса FAQ")
    def get_faq_question_text(self, index):
        buttons = self.find_elements(ACCORDION_BUTTONS)
        return buttons[index].text

    @allure.step("Получить текст ответа FAQ")
    def get_faq_answer_text(self, index):
        panels = self.find_elements(ACCORDION_PANELS)
        return panels[index].text

    @allure.step("Кликнуть на логотип Яндекса")
    def click_yandex_logo(self):
        """Нативный клик — браузер откроет вкладку, как при клике пользователя"""
        self.wait_for_element_visible(YANDEX_LOGO).click()

    @allure.step("Переключиться на новую вкладку с ожиданием")
    def switch_to_new_tab(self):
        """Переключиться на новую вкладку с ожиданием её появления"""
        self.wait_for_windows_count(2)  # главное окно + новая вкладка
        self.switch_to_last_window()