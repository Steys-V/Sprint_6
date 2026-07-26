from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import allure


class MainPage:
    URL = "https://qa-scooter.praktikum-services.ru/"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(self.URL)
        time.sleep(2)
        return self

    @allure.step("Нажать кнопку 'Заказать' в шапке")
    def click_order_button_header(self):
        button = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//button[contains(text(), 'Заказать')])[1]")
            )
        )
        button.click()
        return self

    @allure.step("Кликнуть на логотип Самоката")
    def click_samokat_logo(self):
        logo = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//img[@alt='Scooter']/..")
            )
        )
        logo.click()
        return self

    @allure.step("Кликнуть на логотип Яндекса")
    def click_yandex_logo(self):
        logo = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//img[@alt='Yandex']/..")
            )
        )
        logo.click()
        return self

    @allure.step("Переключиться на последнее открытое окно")
    def switch_to_last_window(self, timeout=10):
        """Переключиться на последнее окно (новое) с ожиданием загрузки"""
        # Ждём появления новой вкладки
        WebDriverWait(self.driver, timeout).until(
            lambda driver: len(driver.window_handles) > 1
        )

        # Переключаемся на последнее окно
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[-1])

        # Ждём, пока URL не перестанет быть about:blank
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.current_url != "about:blank"
        )

        return self

    @allure.step("Переключиться на главное окно")
    def switch_to_main_window(self):
        self.driver.switch_to.window(self.driver.window_handles[0])
        return self

    @allure.step("Проверить, что текущий URL содержит")
    def check_url_contains(self, text):
        return text in self.driver.current_url

    @allure.step("Прокрутить к разделу FAQ")
    def scroll_to_faq(self):
        faq_section = self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, ".Home_FAQ__3uVm4")
            )
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            faq_section
        )
        time.sleep(1)
        return self

    @allure.step("Кликнуть на вопрос FAQ по индексу")
    def click_faq_question(self, index):
        self.scroll_to_faq()

        buttons = self.wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, ".accordion__button")
            )
        )

        if index < len(buttons):
            buttons[index].click()
        else:
            raise IndexError(
                f"Индекс {index} выходит за диапазон. Найдено вопросов: {len(buttons)}"
            )

    @allure.step("Проверить, что ответ на вопрос виден")
    def is_faq_answer_visible(self, index):
        panels = self.driver.find_elements(
            By.CSS_SELECTOR,
            ".accordion__panel"
        )

        panel = panels[index]
        is_hidden = panel.get_attribute("hidden")
        return is_hidden is None

    @allure.step("Получить текст вопроса FAQ")
    def get_faq_question_text(self, index):
        buttons = self.driver.find_elements(
            By.CSS_SELECTOR,
            ".accordion__button"
        )
        return buttons[index].text

    @allure.step("Получить текст ответа FAQ")
    def get_faq_answer_text(self, index):
        panels = self.driver.find_elements(
            By.CSS_SELECTOR,
            ".accordion__panel"
        )
        return panels[index].text