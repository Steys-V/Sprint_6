import allure
import pytest


FAQ_QUESTIONS = [
    pytest.param(0, "Сколько стоит?", id="cost"),
    pytest.param(1, "Можно ли оформить в рассрочку?", id="installment"),
    pytest.param(2, "Как оформить заказ?", id="order"),
    pytest.param(3, "Как связаться с курьером?", id="courier"),
    pytest.param(4, "Можно ли отменить заказ?", id="cancel"),
    pytest.param(5, "Как вернуть самокат?", id="return"),
    pytest.param(6, "Есть ли гарантия?", id="warranty"),
    pytest.param(7, "Как работает сервис?", id="service"),
]


@allure.feature("Тестирование раздела FAQ")
class TestFAQ:
    """Тесты для проверки раздела 'Вопросы о важном'"""

    @pytest.mark.parametrize("index, question_text", FAQ_QUESTIONS)
    def test_faq_question(self, setup, index, question_text):
        allure.dynamic.story(f"Вопрос {index + 1}: {question_text}")
        allure.dynamic.title(f"Проверка вопроса {index + 1} FAQ: {question_text}")
        with allure.step(f"Кликаем на вопрос: '{question_text}'"):
            setup.click_faq_question(index)
        with allure.step("Проверяем видимость ответа"):
            assert setup.is_faq_answer_visible(index), \
                f"Ответ на вопрос '{question_text}' не виден"