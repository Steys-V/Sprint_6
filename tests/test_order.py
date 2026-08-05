import allure
import pytest
from data.order_data import BLACK_SCOOTER_ORDER


@allure.feature("Тестирование оформления заказа")
class TestOrder:
    """Тесты для проверки оформления заказа"""

    @allure.step("Подготовка: переход ко второму шагу формы")
    def _open_order_step2(self, setup, order_page):
        """Заполнить шаг 1 и перейти на шаг 2"""
        setup.click_order_button_header()
        order_page.fill_order_form_step1(
            BLACK_SCOOTER_ORDER["name"],
            BLACK_SCOOTER_ORDER["surname"],
            BLACK_SCOOTER_ORDER["address"],
            BLACK_SCOOTER_ORDER["metro"],
            BLACK_SCOOTER_ORDER["phone"]
        )
        order_page.click_next_button()

    @allure.story("Заполнение формы заказа - шаг 1")
    @allure.title("Успешное заполнение первого шага формы")
    def test_fill_order_form_step1(self, setup, order_page):
        """Проверка: первый шаг формы заполняется корректно"""

        with allure.step("Нажимаем кнопку 'Заказать' в шапке"):
            setup.click_order_button_header()

        with allure.step("Заполняем форму шага 1"):
            order_page.fill_order_form_step1(
                BLACK_SCOOTER_ORDER["name"],
                BLACK_SCOOTER_ORDER["surname"],
                BLACK_SCOOTER_ORDER["address"],
                BLACK_SCOOTER_ORDER["metro"],
                BLACK_SCOOTER_ORDER["phone"]
            )

        with allure.step("Нажимаем кнопку 'Далее'"):
            order_page.click_next_button()

        with allure.step("Проверяем, что перешли на шаг 2"):
            assert order_page.is_step2_visible(), \
                "Не произошел переход на второй шаг формы"

    @allure.story("Выбор даты и срока аренды")
    @allure.title("Успешный выбор даты и срока аренды")
    def test_select_rental_date_and_period(self, setup, order_page):
        """Проверка: дата и срок аренды выбираются корректно"""

        self._open_order_step2(setup, order_page)

        with allure.step("Выбираем дату аренды"):
            order_page.select_rental_date(BLACK_SCOOTER_ORDER["date"])

        with allure.step("Выбираем срок аренды"):
            order_page.select_rental_period(period_index=0)

        with allure.step("Проверяем, что дата и срок выбраны"):
            assert order_page.is_date_filled(), "Дата не выбрана"
            assert order_page.get_selected_period_text().strip() != "", \
                "Период аренды не выбран"

    @allure.story("Выбор цвета самоката")
    @allure.title("Успешный выбор цвета самоката")
    def test_select_scooter_color(self, setup, order_page):
        """Проверка: цвет самоката выбирается корректно"""

        self._open_order_step2(setup, order_page)
        order_page.select_rental_date(BLACK_SCOOTER_ORDER["date"])
        order_page.select_rental_period(period_index=0)

        with allure.step("Выбираем черный цвет самоката"):
            order_page.select_color("black")

        with allure.step("Проверяем, что цвет выбран"):
            assert order_page.is_color_selected("black"), "Цвет 'black' не выбран"

    @allure.story("Полный флоу оформления заказа")
    @allure.title("Успешное оформление заказа черного самоката")
    @allure.step("Подготовка: форма заполнена и нажата кнопка 'Заказать'")
    def _submit_order_form(self, setup, order_page):
        """Прогнать весь флоу до нажатия кнопки 'Заказать'"""
        self._open_order_step2(setup, order_page)
        order_page.select_rental_date(BLACK_SCOOTER_ORDER["date"])
        order_page.select_rental_period(period_index=0)
        order_page.select_color(BLACK_SCOOTER_ORDER["color"])
        order_page.fill_comment(BLACK_SCOOTER_ORDER["comment"])
        order_page.click_order_button()


    @allure.story("Успешное оформление заказа")
    @allure.title("Появляется окно успешного создания заказа после подтверждения")
    def test_order_success_popup_appears(self, setup, order_page):
        """Проверка: после подтверждения появляется окно успешного создания заказа"""

        self._submit_order_form(setup, order_page)

        with allure.step("Подтверждаем заказ"):
            order_page.confirm_order()

        with allure.step("Проверяем появление окна успешного создания заказа"):
            assert order_page.is_success_modal_visible(), \
                "Не появилось всплывающее окно об успешном создании заказа"

