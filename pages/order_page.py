from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException
import time
import allure


class OrderPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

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
        name_input = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='* Имя']")))
        name_input.clear()
        name_input.send_keys(name)

        surname_input = self.driver.find_element(By.CSS_SELECTOR, "input[placeholder='* Фамилия']")
        surname_input.clear()
        surname_input.send_keys(surname)

        address_input = self.driver.find_element(By.CSS_SELECTOR, "input[placeholder='* Адрес: куда привезти заказ']")
        address_input.clear()
        address_input.send_keys(address)

        metro_input = self.driver.find_element(By.CSS_SELECTOR, "input[placeholder='* Станция метро']")
        metro_input.clear()
        metro_input.send_keys(metro)
        time.sleep(1.5)
        metro_input.send_keys(Keys.ARROW_DOWN)
        metro_input.send_keys(Keys.ENTER)

        phone_input = self.driver.find_element(By.CSS_SELECTOR,
                                               "input[placeholder='* Телефон: на него позвонит курьер']")
        phone_input.clear()
        phone_input.send_keys(phone)

        return self

    @allure.step("Нажать кнопку Далее")
    def click_next_button(self):
        next_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Далее')]")))
        self.driver.execute_script("arguments[0].click();", next_button)
        time.sleep(2)
        return self

    @allure.step("Выбрать дату аренды")
    def select_rental_date(self, date_text):
        date_input = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']")))
        date_input.click()
        date_input.clear()

        self._set_react_input_value(date_input, date_text)

        date_input.send_keys(Keys.TAB)
        date_input.send_keys(Keys.ESCAPE)
        time.sleep(1)
        return self

    @allure.step("Выбрать срок аренды")
    def select_rental_period(self, period_index=0):
        dropdown = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".Dropdown-control")))

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown)
        time.sleep(0.5)

        try:
            dropdown.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", dropdown)

        time.sleep(1)

        options = self.driver.find_elements(By.CSS_SELECTOR, ".Dropdown-option")
        if options and period_index < len(options):
            options[period_index].click()
        time.sleep(1)
        return self

    @allure.step("Выбрать цвет самоката")
    def select_color(self, color="black"):
        color_element = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, f"input[id='{color}']")))
        self.driver.execute_script("arguments[0].click();", color_element)
        time.sleep(1)
        return self

    @allure.step("Заполнить комментарий для курьера")
    def fill_comment(self, comment):
        comment_input = self.driver.find_element(By.CSS_SELECTOR, "input[placeholder='Комментарий для курьера']")
        comment_input.clear()
        comment_input.send_keys(comment)
        comment_input.send_keys(Keys.TAB)
        return self

    @allure.step("Нажать кнопку Заказать на втором шаге")
    def click_order_button(self):
        order_button = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "(//button[contains(text(), 'Заказать')])[2]")
            )
        )

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", order_button)
        time.sleep(1)

        self.driver.execute_script("arguments[0].click();", order_button)
        time.sleep(3)

        return self

    @allure.step("Проверить появление модального окна подтверждения")
    def is_confirmation_modal_visible(self):
        try:
            modal = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//*[contains(translate(text(), 'А-Я', 'а-я'), 'оформить заказ')]")
                )
            )
            return True
        except Exception:
            self.driver.save_screenshot("debug_modal_final.png")
            return False

    @allure.step("Подтвердить заказ в модальном окне")
    def confirm_order(self):
        yes_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Да')]")))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", yes_button)
        time.sleep(0.5)
        self.driver.execute_script("arguments[0].click();", yes_button)
        time.sleep(3)
        return self

    @allure.step("Проверить появление сообщения об успехе")
    def is_success_message_visible(self):
        try:
            success_modal = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(
                    (By.XPATH,
                     "//*[contains(text(), 'Заказ оформлен') or contains(text(), 'успешно') or contains(text(), 'Успешно')]")
                )
            )
            return True
        except Exception:
            self.driver.save_screenshot("debug_success_message.png")
            return False