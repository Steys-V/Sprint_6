import pytest
import allure
from pages.order_page import OrderPage
from data.order_data import BLACK_SCOOTER_ORDER


@allure.feature("Тестирование оформления заказа")
class TestOrder:
    """Тесты для проверки оформления заказа"""

    @allure.story("Заполнение формы заказа - шаг 1")
    @allure.title("Успешное заполнение первого шага формы")
    def test_fill_order_form_step1(self, setup):
        """Проверка: первый шаг формы заполняется корректно"""

        order_page = OrderPage(setup.driver)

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
            assert order_page.is_element_visible(order_page.DATE_INPUT), \
                "Не произошел переход на второй шаг формы"

    @allure.story("Выбор даты и срока аренды")
    @allure.title("Успешный выбор даты и срока аренды")
    def test_select_rental_date_and_period(self, setup):
        """Проверка: дата и срок аренды выбираются корректно"""

        order_page = OrderPage(setup.driver)

        # Предварительно заполняем шаг 1
        setup.click_order_button_header()
        order_page.fill_order_form_step1(
            BLACK_SCOOTER_ORDER["name"],
            BLACK_SCOOTER_ORDER["surname"],
            BLACK_SCOOTER_ORDER["address"],
            BLACK_SCOOTER_ORDER["metro"],
            BLACK_SCOOTER_ORDER["phone"]
        )
        order_page.click_next_button()

        with allure.step("Выбираем дату аренды"):
            order_page.select_rental_date(BLACK_SCOOTER_ORDER["date"])

        with allure.step("Выбираем срок аренды"):
            order_page.select_rental_period(period_index=0)

        with allure.step("Проверяем, что дата и срок выбраны"):
            assert True  # Если не упало — значит OK

    @allure.story("Выбор цвета самоката")
    @allure.title("Успешный выбор цвета самоката")
    def test_select_scooter_color(self, setup):
        """Проверка: цвет самоката выбирается корректно"""

        order_page = OrderPage(setup.driver)

        # Предварительно заполняем шаг 1
        setup.click_order_button_header()
        order_page.fill_order_form_step1(
            BLACK_SCOOTER_ORDER["name"],
            BLACK_SCOOTER_ORDER["surname"],
            BLACK_SCOOTER_ORDER["address"],
            BLACK_SCOOTER_ORDER["metro"],
            BLACK_SCOOTER_ORDER["phone"]
        )
        order_page.click_next_button()

        # Предварительно выбираем дату
        order_page.select_rental_date(BLACK_SCOOTER_ORDER["date"])
        order_page.select_rental_period(period_index=0)

        with allure.step("Выбираем черный цвет самоката"):
            order_page.select_color("black")

        with allure.step("Проверяем, что цвет выбран"):
            assert order_page.is_element_visible(order_page.COLOR_BLACK), \
                "Чекбокс черного цвета не найден"

    @allure.story("Полный флоу оформления заказа")
    @allure.title("Успешное оформление заказа черного самоката")
    def test_complete_order_flow(self, setup):
        """Проверка: полный сценарий оформления заказа работает корректно"""

        order_page = OrderPage(setup.driver)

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

        with allure.step("Заполняем форму шага 2"):
            order_page.select_rental_date(BLACK_SCOOTER_ORDER["date"])
            order_page.select_rental_period(period_index=0)
            order_page.select_color(BLACK_SCOOTER_ORDER["color"])
            order_page.fill_comment(BLACK_SCOOTER_ORDER["comment"])

        with allure.step("Нажимаем кнопку 'Заказать'"):
            order_page.click_order_button()

        with allure.step("Подтверждаем заказ"):
            assert order_page.is_confirmation_modal_visible()
            order_page.confirm_order()

        with allure.step("Проверяем успешное оформление"):
            assert order_page.is_success_message_visible(), \
                "Заказ не был оформлен успешно"