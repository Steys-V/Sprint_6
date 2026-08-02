import pytest
import allure


@allure.feature("Тестирование раздела FAQ")
class TestFAQ:
    """Тесты для проверки раздела 'Вопросы о важном'"""

    @allure.story("Вопрос 1: Сколько стоит?")
    @allure.title("Проверка первого вопроса FAQ")
    def test_faq_question_1(self, setup):
        with allure.step("Кликаем на первый вопрос"):
            setup.click_faq_question(0)
        with allure.step("Проверяем видимость ответа"):
            assert setup.is_faq_answer_visible(0)

    @allure.story("Вопрос 2: Можно ли оформить в рассрочку?")
    @allure.title("Проверка второго вопроса FAQ")
    def test_faq_question_2(self, setup):
        with allure.step("Кликаем на второй вопрос"):
            setup.click_faq_question(1)
        with allure.step("Проверяем видимость ответа"):
            assert setup.is_faq_answer_visible(1)

    @allure.story("Вопрос 3: Как оформить заказ?")
    @allure.title("Проверка третьего вопроса FAQ")
    def test_faq_question_3(self, setup):
        with allure.step("Кликаем на третий вопрос"):
            setup.click_faq_question(2)
        with allure.step("Проверяем видимость ответа"):
            assert setup.is_faq_answer_visible(2)

    @allure.story("Вопрос 4: Как связаться с курьером?")
    @allure.title("Проверка четвёртого вопроса FAQ")
    def test_faq_question_4(self, setup):
        with allure.step("Кликаем на четвёртый вопрос"):
            setup.click_faq_question(3)
        with allure.step("Проверяем видимость ответа"):
            assert setup.is_faq_answer_visible(3)

    @allure.story("Вопрос 5: Можно ли отменить заказ?")
    @allure.title("Проверка пятого вопроса FAQ")
    def test_faq_question_5(self, setup):
        with allure.step("Кликаем на пятый вопрос"):
            setup.click_faq_question(4)
        with allure.step("Проверяем видимость ответа"):
            assert setup.is_faq_answer_visible(4)

    @allure.story("Вопрос 6: Как вернуть самокат?")
    @allure.title("Проверка шестого вопроса FAQ")
    def test_faq_question_6(self, setup):
        with allure.step("Кликаем на шестой вопрос"):
            setup.click_faq_question(5)
        with allure.step("Проверяем видимость ответа"):
            assert setup.is_faq_answer_visible(5)

    @allure.story("Вопрос 7: Есть ли гарантия?")
    @allure.title("Проверка седьмого вопроса FAQ")
    def test_faq_question_7(self, setup):
        with allure.step("Кликаем на седьмой вопрос"):
            setup.click_faq_question(6)
        with allure.step("Проверяем видимость ответа"):
            assert setup.is_faq_answer_visible(6)

    @allure.story("Вопрос 8: Как работает сервис?")
    @allure.title("Проверка восьмого вопроса FAQ")
    def test_faq_question_8(self, setup):
        with allure.step("Кликаем на восьмой вопрос"):
            setup.click_faq_question(7)
        with allure.step("Проверяем видимость ответа"):
            assert setup.is_faq_answer_visible(7)