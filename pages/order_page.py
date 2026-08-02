from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException
import allure
from pages.base_page import BasePage
from locators.order_page_locators import (
    NAME_INPUT,
    SURNAME_INPUT,
    ADDRESS_INPUT,
    METRO_INPUT,
    PHONE_INPUT,
    NEXT_BUTTON,
    DATE_INPUT,
    RENTAL_PERIOD_DROPDOWN,
    RENTAL_PERIOD_OPTIONS,
    COLOR_BLACK,
    COLOR_GREY,
    COMMENT_INPUT,
    ORDER_BUTTON,
    CONFIRMATION_MODAL,
    SUCCESS_MODAL,
    YES_BUTTON
)


class OrderPage(BasePage):
    """Класс для работы со страницей заказа"""

    def _set_react_input_value(self, element, value):
        """Специальный метод для ввода данных в React-поля"""
        self.driver.execute_script(
            "var nativeInputValueSetter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;"
            "nativeInputValueSetter.call(arguments[0], arguments[1]);"
            "var ev2 = new Event('input', { bubbles: true});"
            "arguments[0].dispatchEvent(ev2);",
            element, value
        )

    @allure.step("Заполнить форму заказа (шаг 1)")
    def fill_order_form_step1(self, name, surname, address, metro, phone):
        self.fill_field(NAME_INPUT, name)
        self.fill_field(SURNAME_INPUT, surname)
        self.fill_field(ADDRESS_INPUT, address)

        metro_input = self.find_element(METRO_INPUT)
        metro_input.clear()
        metro_input.send_keys(metro)

        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".Dropdown-option")))

        metro_input.send_keys(Keys.ARROW_DOWN)
        metro_input.send_keys(Keys.ENTER)

        self.fill_field(PHONE_INPUT, phone)

    @allure.step("Нажать кнопку Далее")
    def click_next_button(self):
        self.click_element(NEXT_BUTTON)
        self.wait.until(EC.presence_of_element_located(DATE_INPUT))

    @allure.step("Выбрать дату аренды")
    def select_rental_date(self, date_text):
        date_input = self.find_element(DATE_INPUT)
        date_input.click()
        date_input.clear()

        self._set_react_input_value(date_input, date_text)

        date_input.send_keys(Keys.TAB)
        date_input.send_keys(Keys.ESCAPE)

        calendar_locator = (By.CSS_SELECTOR, ".react-datepicker")
        try:
            self.wait.until(EC.invisibility_of_element_located(calendar_locator))
        except Exception:
            pass

    @allure.step("Выбрать срок аренды")
    def select_rental_period(self, period_index=0):
        dropdown = self.wait.until(EC.element_to_be_clickable(RENTAL_PERIOD_DROPDOWN))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown)

        try:
            dropdown.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", dropdown)

        self.wait.until(EC.presence_of_all_elements_located(RENTAL_PERIOD_OPTIONS))

        options = self.driver.find_elements(*RENTAL_PERIOD_OPTIONS)
        if options and period_index < len(options):
            options[period_index].click()

    @allure.step("Выбрать цвет самоката")
    def select_color(self, color="black"):
        color_locator = COLOR_BLACK if color == "black" else COLOR_GREY

        color_element = self.wait.until(EC.element_to_be_clickable(color_locator))
        self.driver.execute_script("arguments[0].click();", color_element)

        self.wait.until(lambda driver: driver.find_element(*color_locator).is_selected())

    @allure.step("Заполнить комментарий для курьера")
    def fill_comment(self, comment):
        comment_input = self.find_element(COMMENT_INPUT)
        comment_input.clear()
        comment_input.send_keys(comment)
        comment_input.send_keys(Keys.TAB)

    @allure.step("Нажать кнопку Заказать на втором шаге")
    def click_order_button(self):
        order_button = self.wait.until(EC.element_to_be_clickable(ORDER_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", order_button)
        self.wait.until(lambda driver: order_button.is_enabled())
        self.driver.execute_script("arguments[0].click();", order_button)
        self.wait.until(EC.presence_of_element_located(CONFIRMATION_MODAL))

    @allure.step("Проверить появление модального окна подтверждения")
    def is_confirmation_modal_visible(self):
        try:
            self.wait.until(EC.visibility_of_element_located(CONFIRMATION_MODAL))
            return True
        except TimeoutException:
            self.driver.save_screenshot("debug_modal_final.png")
            return False

    @allure.step("Подтвердить заказ в модальном окне")
    def confirm_order(self):
        self.wait.until(EC.element_to_be_clickable(YES_BUTTON))
        self.click_element(YES_BUTTON)
        self.wait.until(EC.presence_of_element_located(SUCCESS_MODAL))

    @allure.step("Проверить появление сообщения об успехе")
    def is_success_message_visible(self):
        try:
            self.wait.until(EC.visibility_of_element_located(SUCCESS_MODAL))
            return True
        except TimeoutException:
            self.driver.save_screenshot("debug_success_message.png")
            return False