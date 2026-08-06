from selenium.webdriver.common.by import By

# Локаторы для страницы заказа (шаг 1)
NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Имя']")
SURNAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Фамилия']")
ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Адрес: куда привезти заказ']")
METRO_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Станция метро']")
PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Телефон: на него позвонит курьер']")
NEXT_BUTTON = (By.XPATH, "//button[contains(text(), 'Далее')]")

# Локаторы для шага 2
DATE_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']")
RENTAL_PERIOD_DROPDOWN = (By.CSS_SELECTOR, ".Dropdown-control")
RENTAL_PERIOD_OPTIONS = (By.CSS_SELECTOR, ".Dropdown-option")
COLOR_BLACK = (By.CSS_SELECTOR, "input[id='black']")
COLOR_GREY = (By.CSS_SELECTOR, "input[id='grey']")
COMMENT_INPUT = (By.CSS_SELECTOR, "input[placeholder='Комментарий для курьера']")
ORDER_BUTTON = (By.XPATH, "(//button[contains(text(), 'Заказать')])[2]")

# Локаторы для модальных окон
CONFIRMATION_MODAL = (By.XPATH, "//*[contains(translate(text(), 'А-Я', 'а-я'), 'оформить заказ')]")
SUCCESS_MODAL = (By.XPATH, "//*[contains(text(), 'Заказ оформлен') or contains(text(), 'успешно') or contains(text(), 'Успешно')]")
YES_BUTTON = (By.XPATH, "//button[contains(text(), 'Да')]")

METRO_DROPDOWN_OPTIONS = (By.CSS_SELECTOR, ".select-search__option")
CALENDAR_POPUP = (By.CSS_SELECTOR, ".react-datepicker")