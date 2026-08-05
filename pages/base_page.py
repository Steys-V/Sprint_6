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

    # ---------- Навигация ----------
    @allure.step("Открыть страницу по URL")
    def open(self, url):
        """Открыть страницу"""
        self.driver.get(url)

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Проверить, что URL начинается с ожидаемого")
    def check_url_starts_with(self, expected_url):
        return self.driver.current_url.startswith(expected_url)

    @allure.step("Проверить URL содержит текст")
    def check_url_contains(self, text):
        return text in self.driver.current_url

    # ---------- Поиск и ожидания ----------
    @allure.step("Дождаться появления элемента и вернуть его")
    def wait_for_element(self, locator):
        """Дождаться появления элемента и вернуть его"""
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Дождаться появления всех элементов и вернуть список")
    def wait_for_elements(self, locator):
        """Дождаться появления всех элементов и вернуть список"""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Дождаться, пока элемент станет видимым")
    def wait_for_element_visible(self, locator, timeout=None):
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Дождаться, пока элемент станет выбранным")
    def wait_for_element_selected(self, locator, timeout=10):
        """Дождаться, пока элемент станет выбранным, и вернуть True"""
        WebDriverWait(self.driver, timeout).until(
            EC.element_located_to_be_selected(locator)
        )
        return True

    @allure.step("Найти элемент")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Найти все элементы")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    # ---------- Действия ----------
    @allure.step("Кликнуть по элементу")
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Прокрутить к элементу")
    def scroll_to_element(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

    @allure.step("Ввести текст в поле")
    def fill_field(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента")
    def get_element_text(self, locator):
        element = self.find_element(locator)
        return element.text

    @allure.step("Получить атрибут '{name}' элемента")
    def get_element_attribute(self, locator, name):
        """Получить значение атрибута элемента"""
        return self.find_element(locator).get_attribute(name)

    @allure.step("Проверить видимость элемента")
    def is_element_visible(self, locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.is_displayed()
        except TimeoutException:
            return False

    @allure.step("Подождать исчезновения элемента")
    def wait_for_element_disappear(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    # ---------- Вкладки / окна ----------
    @allure.step("Получить handle текущего окна")
    def get_current_window_handle(self):
        return self.driver.current_window_handle

    @allure.step("Получить количество открытых окон")
    def get_window_handles_count(self):
        return len(self.driver.window_handles)

    @allure.step("Получить все handles окон")
    def get_all_window_handles(self):
        return self.driver.window_handles

    @allure.step("Переключиться на окно по handle")
    def switch_to_window(self, handle):
        self.driver.switch_to.window(handle)

    @allure.step("Переключиться на окно по индексу")
    def switch_to_window_by_index(self, index):
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[index])

    @allure.step("Переключиться на главное (первое) окно")
    def switch_to_main_window(self):
        self.switch_to_window_by_index(0)

    @allure.step("Переключиться на последнее открытое окно")
    def switch_to_last_window(self):
        self.switch_to_window_by_index(-1)

    @allure.step("Закрыть текущее окно")
    def close_current_window(self):
        self.driver.close()

    @allure.step("Подождать появления новой вкладки")
    def wait_for_new_window(self, timeout=10):
        initial_count = len(self.driver.window_handles)
        WebDriverWait(self.driver, timeout).until(
            lambda driver: len(driver.window_handles) > initial_count
        )

    # ---------- JS ----------
    @allure.step("Выполнить JavaScript скрипт")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step("Кликнуть по элементу через JavaScript")
    def js_click(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Прокрутить элемент в центр через JavaScript")
    def scroll_into_view(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

    @allure.step("Сохранить скриншот: {filename}")
    def save_screenshot(self, filename):
        return self.driver.save_screenshot(filename)

    @allure.step("Кликнуть по элементу (эмуляция мыши)")
    def mouse_click(self, element):
        """Полная эмуляция клика мышью: mousedown + mouseup + click"""
        self.execute_script(
            "var el = arguments[0];"
            "el.dispatchEvent(new MouseEvent('mousedown', {bubbles: true, cancelable: true}));"
            "el.dispatchEvent(new MouseEvent('mouseup', {bubbles: true, cancelable: true}));"
            "el.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true}));",
            element
        )

    @allure.step("Дождаться, пока открытых окон станет не меньше {count}")
    def wait_for_windows_count(self, count, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.window_handles) >= count
        )