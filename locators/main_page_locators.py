from selenium.webdriver.common.by import By

# Локаторы для главной страницы
ORDER_BUTTON_HEADER = (By.XPATH, "(//button[contains(text(), 'Заказать')])[1]")
SAMOKAT_LOGO = (By.XPATH, "//img[@alt='Scooter']/..")
YANDEX_LOGO = (By.XPATH, "//img[@alt='Yandex']/..")
FAQ_SECTION = (By.CSS_SELECTOR, ".Home_FAQ__3uVm4")
ACCORDION_BUTTONS = (By.CSS_SELECTOR, ".accordion__button")
ACCORDION_PANELS = (By.CSS_SELECTOR, ".accordion__panel")