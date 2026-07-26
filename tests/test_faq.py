import pytest
import allure
import time
from selenium.webdriver.common.by import By
from pages.main_page import MainPage


@allure.feature("Раздел 'Вопросы о важном'")
class TestFAQ:
    """Тесты для проверки аккордеона с вопросами"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Инициализация страницы перед каждым тестом"""
        self.main_page = MainPage(driver).open()

    @allure.story("Раскрытие вопросов аккордеона")
    @allure.title("Вопрос 1: Сколько это стоит? И как оплатить?")
    def test_faq_question_1_cost_and_payment(self):
        """Проверка первого вопроса FAQ"""
        with allure.step("Ждем загрузки страницы"):
            time.sleep(3)

        with allure.step("Кликаем на первый вопрос"):
            self.main_page.click_faq_question(0)

        with allure.step("Проверяем, что ответ виден"):
            assert self.main_page.is_faq_answer_visible(0), \
                "Ответ на первый вопрос не отобразился"

        with allure.step("Проверяем текст ответа"):
            answer_text = self.main_page.get_faq_answer_text(0)
            assert "рублей" in answer_text.lower() or "400" in answer_text, \
                f"Неверный текст ответа: {answer_text}"

    @allure.story("Раскрытие вопросов аккордеона")
    @allure.title("Вопрос 2: Хочу сразу несколько самокатов! Так можно?")
    def test_faq_question_2_multiple_scooters(self):
        """Проверка второго вопроса FAQ"""
        with allure.step("Ждем загрузки страницы"):
            time.sleep(3)

        with allure.step("Кликаем на второй вопрос"):
            self.main_page.click_faq_question(1)

        with allure.step("Проверяем, что ответ виден"):
            assert self.main_page.is_faq_answer_visible(1), \
                "Ответ на второй вопрос не отобразился"

        with allure.step("Проверяем текст ответа"):
            answer_text = self.main_page.get_faq_answer_text(1)
            assert "один заказ" in answer_text.lower() and "один самокат" in answer_text.lower(), \
                f"Неверный текст ответа: {answer_text}"

    @allure.story("Раскрытие вопросов аккордеона")
    @allure.title("Вопрос 3: Как рассчитывается время аренды?")
    def test_faq_question_3_rental_time(self):
        """Проверка третьего вопроса FAQ"""
        with allure.step("Ждем загрузки страницы"):
            time.sleep(3)

        with allure.step("Кликаем на третий вопрос"):
            self.main_page.click_faq_question(2)

        with allure.step("Проверяем, что ответ виден"):
            assert self.main_page.is_faq_answer_visible(2), \
                "Ответ на третий вопрос не отобразился"

        with allure.step("Проверяем текст ответа"):
            answer_text = self.main_page.get_faq_answer_text(2)
            assert "8 мая" in answer_text and "20:30" in answer_text, \
                f"Неверный текст ответа: {answer_text}"

    @allure.story("Раскрытие вопросов аккордеона")
    @allure.title("Вопрос 4: Можно ли заказать самокат прямо на сегодня?")
    def test_faq_question_4_order_today(self):
        """Проверка четвёртого вопроса FAQ"""
        with allure.step("Ждем загрузки страницы"):
            time.sleep(3)

        with allure.step("Кликаем на четвёртый вопрос"):
            self.main_page.click_faq_question(3)

        with allure.step("Проверяем, что ответ виден"):
            assert self.main_page.is_faq_answer_visible(3), \
                "Ответ на четвёртый вопрос не отобразился"

        with allure.step("Проверяем текст ответа"):
            answer_text = self.main_page.get_faq_answer_text(3)
            assert "завтрашнего дня" in answer_text and "расторопнее" in answer_text, \
                f"Неверный текст ответа: {answer_text}"

    @allure.story("Раскрытие вопросов аккордеона")
    @allure.title("Вопрос 5: Можно ли продлить заказ или вернуть самокат раньше?")
    def test_faq_question_5_extend_or_return(self):
        """Проверка пятого вопроса FAQ"""
        with allure.step("Ждем загрузки страницы"):
            time.sleep(3)

        with allure.step("Кликаем на пятый вопрос"):
            self.main_page.click_faq_question(4)

        with allure.step("Проверяем, что ответ виден"):
            assert self.main_page.is_faq_answer_visible(4), \
                "Ответ на пятый вопрос не отобразился"

        with allure.step("Проверяем текст ответа"):
            answer_text = self.main_page.get_faq_answer_text(4)
            assert "1010" in answer_text and "поддержку" in answer_text, \
                f"Неверный текст ответа: {answer_text}"

    @allure.story("Раскрытие вопросов аккордеона")
    @allure.title("Вопрос 6: Вы привозите зарядку вместе с самокатом?")
    def test_faq_question_6_charger(self):
        """Проверка шестого вопроса FAQ"""
        with allure.step("Ждем загрузки страницы"):
            time.sleep(3)

        with allure.step("Кликаем на шестой вопрос"):
            self.main_page.click_faq_question(5)

        with allure.step("Проверяем, что ответ виден"):
            assert self.main_page.is_faq_answer_visible(5), \
                "Ответ на шестой вопрос не отобразился"

        with allure.step("Проверяем текст ответа"):
            answer_text = self.main_page.get_faq_answer_text(5)
            assert "полной зарядкой" in answer_text and "восемь суток" in answer_text, \
                f"Неверный текст ответа: {answer_text}"

    @allure.story("Раскрытие вопросов аккордеона")
    @allure.title("Вопрос 7: Можно ли отменить заказ?")
    def test_faq_question_7_cancel_order(self):
        """Проверка седьмого вопроса FAQ"""
        with allure.step("Ждем загрузки страницы"):
            time.sleep(3)

        with allure.step("Кликаем на седьмой вопрос"):
            self.main_page.click_faq_question(6)

        with allure.step("Проверяем, что ответ виден"):
            assert self.main_page.is_faq_answer_visible(6), \
                "Ответ на седьмой вопрос не отобразился"

        with allure.step("Проверяем текст ответа"):
            answer_text = self.main_page.get_faq_answer_text(6)
            assert "Да, пока самокат не привезли" in answer_text and "Штрафа не будет" in answer_text, \
                f"Неверный текст ответа: {answer_text}"

    @allure.story("Раскрытие вопросов аккордеона")
    @allure.title("Вопрос 8: Я живу за МКАДом, привезёте?")
    def test_faq_question_8_outside_mkad(self):
        """Проверка восьмого вопроса FAQ"""
        with allure.step("Ждем загрузки страницы"):
            time.sleep(3)

        with allure.step("Кликаем на восьмой вопрос"):
            self.main_page.click_faq_question(7)

        with allure.step("Проверяем, что ответ виден"):
            assert self.main_page.is_faq_answer_visible(7), \
                "Ответ на восьмой вопрос не отобразился"

        with allure.step("Проверяем текст ответа"):
            answer_text = self.main_page.get_faq_answer_text(7)
            assert "обязательно" in answer_text and "Московской области" in answer_text, \
                f"Неверный текст ответа: {answer_text}"