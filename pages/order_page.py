import allure
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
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
    YES_BUTTON,
    METRO_DROPDOWN_OPTIONS,
    CALENDAR_POPUP,
)
from pages.base_page import BasePage


class OrderPage(BasePage):
    """Класс для работы со страницей заказа"""

    COLORS = {"black": COLOR_BLACK, "grey": COLOR_GREY}

    def _set_react_input_value(self, element, value):
        """Специальный метод для ввода данных в React-поля"""
        self.execute_script(
            "var nativeInputValueSetter = Object.getOwnPropertyDescriptor("
            "window.HTMLInputElement.prototype, 'value').set;"
            "nativeInputValueSetter.call(arguments[0], arguments[1]);"
            "var ev2 = new Event('input', { bubbles: true});"
            "arguments[0].dispatchEvent(ev2);",
            element, value
        )

    # ---------- Действия ----------
    @allure.step("Заполнить форму заказа (шаг 1)")
    def fill_order_form_step1(self, name, surname, address, metro, phone):
        """Заполнить все поля первого шага формы заказа"""
        self.fill_field(NAME_INPUT, name)
        self.fill_field(SURNAME_INPUT, surname)
        self.fill_field(ADDRESS_INPUT, address)

        metro_input = self.find_element(METRO_INPUT)
        metro_input.clear()
        metro_input.send_keys(metro)

        self.wait_for_elements(METRO_DROPDOWN_OPTIONS)

        metro_input.send_keys(Keys.ARROW_DOWN)
        metro_input.send_keys(Keys.ENTER)

        self.fill_field(PHONE_INPUT, phone)

    @allure.step("Нажать кнопку Далее")
    def click_next_button(self):
        self.click_element(NEXT_BUTTON)
        self.wait_for_element(DATE_INPUT)
        
    @allure.step("Подготовка: переход ко второму шагу формы")
    def open_order_step2(self, main_page, order_data):
        """Заполнить шаг 1 и перейти на шаг 2"""
        main_page.click_order_button_header()
        self.fill_order_form_step1(
            order_data["name"],
            order_data["surname"],
            order_data["address"],
            order_data["metro"],
            order_data["phone"]
        )
        self.click_next_button()

    @allure.step("Подготовка: форма заполнена и нажата кнопка 'Заказать'")
    def submit_order_form(self, main_page, order_data):
        """Прогнать весь флоу до нажатия кнопки 'Заказать'"""
        self.open_order_step2(main_page, order_data)
        self.select_rental_date(order_data["date"])
        self.select_rental_period(period_index=0)
        self.select_color(order_data["color"])
        self.fill_comment(order_data["comment"])
        self.click_order_button()

    @allure.step("Выбрать дату аренды")
    def select_rental_date(self, date_text):
        date_input = self.find_element(DATE_INPUT)
        date_input.click()
        date_input.clear()

        self._set_react_input_value(date_input, date_text)

        date_input.send_keys(Keys.TAB)
        date_input.send_keys(Keys.ESCAPE)

        try:
            self.wait_for_element_disappear(CALENDAR_POPUP)
        except Exception:
            pass

    @allure.step("Выбрать срок аренды")
    def select_rental_period(self, period_index=0):
        dropdown = self.wait.until(EC.element_to_be_clickable(RENTAL_PERIOD_DROPDOWN))
        self.scroll_into_view(dropdown)
        self.mouse_click(dropdown)

        options = self.wait_for_elements(RENTAL_PERIOD_OPTIONS)
        if options and period_index < len(options):
            self.mouse_click(options[period_index])

    @allure.step("Выбрать цвет самоката")
    def select_color(self, color="black"):
        color_locator = self.COLORS[color]
        color_element = self.wait.until(EC.element_to_be_clickable(color_locator))
        self.js_click(color_element)
        self.wait_for_element_selected(color_locator)


    @allure.step("Заполнить комментарий для курьера")
    def fill_comment(self, comment):
        comment_input = self.find_element(COMMENT_INPUT)
        comment_input.clear()
        comment_input.send_keys(comment)
        comment_input.send_keys(Keys.TAB)

    @allure.step("Нажать кнопку Заказать на втором шаге")
    def click_order_button(self):
        order_button = self.wait.until(EC.element_to_be_clickable(ORDER_BUTTON))
        self.scroll_into_view(order_button)
        self.wait.until(lambda driver: order_button.is_enabled())
        self.js_click(order_button)
        self.wait_for_element(CONFIRMATION_MODAL)

    @allure.step("Подтвердить заказ в модальном окне")
    def confirm_order(self):
        """Подтвердить заказ кликом 'Да'"""
        yes_button = self.wait_for_element_visible(YES_BUTTON)
        ActionChains(self.driver).move_to_element(yes_button).click().perform()
        self.wait_for_element(SUCCESS_MODAL)

    # ---------- Методы-проверки ----------
    @allure.step("Проверить, что виден шаг 2 формы")
    def is_step2_visible(self):
        """True, если открыт второй шаг формы (поле даты)"""
        return self.is_element_visible(DATE_INPUT)

    @allure.step("Проверить, что поле даты заполнено")
    def is_date_filled(self):
        """True, если в поле даты установлено значение"""
        return bool(self.get_element_attribute(DATE_INPUT, "value"))

    @allure.step("Получить текст выбранного периода аренды")
    def get_selected_period_text(self):
        """Текст, который отображается в дропдауне периода"""
        return self.get_element_text(RENTAL_PERIOD_DROPDOWN)

    @allure.step("Проверить, что цвет '{color}' выбран")
    def is_color_selected(self, color="black"):
        """True, если выбран указанный цвет самоката"""
        return self.find_element(self.COLORS[color]).is_selected()

    @allure.step("Проверить, что окно подтверждения видно")
    def is_confirmation_modal_visible(self):
        """True, если открыта модалка подтверждения"""
        return self.is_element_visible(CONFIRMATION_MODAL)

    @allure.step("Проверить, что окно успеха видно")
    def is_success_modal_visible(self):
        """True, если открыта модалка успешного заказа"""
        return self.is_element_visible(SUCCESS_MODAL)

