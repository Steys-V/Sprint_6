import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.feature("Тестирование заказа самоката")
class TestOrder:
    """Тесты для проверки флоу заказа самоката"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Инициализация страниц"""
        self.main_page = MainPage(driver)
        self.order_page = OrderPage(driver)

    @pytest.mark.parametrize(
        "name, surname, address, metro, phone, date, color, comment",
        [
            pytest.param(
                "Иван",
                "Иванов",
                "Москва, ул. Пушкина, д. 10",
                "Пушкинская",
                "+79001234567",
                "10.10.2026",
                "black",
                "Позвоните за час",
                id="Заказ_черный_самокат"
            ),
            pytest.param(
                "Мария",
                "Петрова",
                "Москва, ул. Ленина, д. 5",
                "Ленинский проспект",
                "+79009876543",
                "15.10.2026",
                "grey",
                "Доставка после 18:00",
                id="Заказ_серый_самокат"
            ),
        ]
    )
    @allure.story("Позитивный сценарий заказа")
    @allure.title("Оформление заказа самоката")
    def test_order_scooter(self, name, surname, address, metro, phone, date, color, comment):
        """Тест оформления заказа с параметризацией"""

        with allure.step("Открываем главную страницу"):
            self.main_page.open()

        with allure.step("Нажимаем кнопку 'Заказать' в шапке"):
            self.main_page.click_order_button_header()

        with allure.step("Заполняем форму заказа (шаг 1)"):
            self.order_page.fill_order_form_step1(name, surname, address, metro, phone)

        with allure.step("Нажимаем кнопку 'Далее'"):
            self.order_page.click_next_button()

        with allure.step("Выбираем дату аренды"):
            self.order_page.select_rental_date(date)

        with allure.step("Выбираем срок аренды"):
            self.order_page.select_rental_period(0)

        with allure.step(f"Выбираем цвет самоката: {color}"):
            self.order_page.select_color(color)

        with allure.step("Заполняем комментарий"):
            self.order_page.fill_comment(comment)

        with allure.step("Нажимаем кнопку 'Заказать'"):
            self.order_page.click_order_button()

        with allure.step("Проверяем появление модального окна подтверждения"):
            assert self.order_page.is_confirmation_modal_visible(), \
                "Модальное окно подтверждения не появилось"

        with allure.step("Подтверждаем заказ"):
            self.order_page.confirm_order()

        with allure.step("Проверяем появление сообщения об успехе"):
            assert self.order_page.is_success_message_visible(), \
                "Сообщение об успехе не появилось"