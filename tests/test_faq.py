import allure
import pytest

from faq_data import FAQ_QUESTIONS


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