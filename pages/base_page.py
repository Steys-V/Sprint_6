from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure


class BasePage:
    """Базовый класс для всех страниц. Содержит общие методы."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть страницу по URL")
    def open(self, url):
        """Открыть страницу"""
        self.driver.get(url)

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        """Получить текущий URL"""
        return self.driver.current_url  # ✅ ДОБАВЛЕНО

    @allure.step("Проверить URL содержит текст")
    def check_url_contains(self, text):
        """Проверить, что URL содержит указанный текст"""
        return text in self.driver.current_url

    @allure.step("Прокрутить к элементу")
    def scroll_to_element(self, locator):
        """Прокрутить страницу до элемента"""
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

    @allure.step("Кликнуть по элементу")
    def click_element(self, locator):
        """Найти и кликнуть по элементу"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Найти элемент")
    def find_element(self, locator):
        """Найти элемент на странице"""
        return self.wait.until(EC.presence_of_element_located(locator))  # ✅ ДОБАВЛЕНО

    @allure.step("Найти все элементы")
    def find_elements(self, locator):
        """Найти все элементы на странице"""
        return self.driver.find_elements(*locator)  # ✅ ДОБАВЛЕНО

    @allure.step("Ввести текст в поле")
    def fill_field(self, locator, text):
        """Ввести текст в поле ввода"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента")
    def get_element_text(self, locator):
        """Получить текст элемента"""
        element = self.find_element(locator)
        return element.text

    @allure.step("Проверить видимость элемента")
    def is_element_visible(self, locator):
        """Проверить, что элемент виден"""
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.is_displayed()
        except TimeoutException:
            return False

    @allure.step("Подождать исчезновения элемента")
    def wait_for_element_disappear(self, locator, timeout=10):
        """Подождать, пока элемент исчезнет"""
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step("Проверить, что URL равен ожидаемому")
    def check_url_equals(self, expected_url):
          """Проверить, что текущий URL полностью совпадает с ожидаемым"""
          return self.driver.current_url == expected_url

    @allure.step("Проверить, что URL начинается с ожидаемого")
    def check_url_starts_with(self, expected_url):
        """Проверить, что текущий URL начинается с ожидаемого"""
        return self.driver.current_url.startswith(expected_url)