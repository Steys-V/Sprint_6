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