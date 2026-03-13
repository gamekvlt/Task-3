from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']/..")
    FEED_LINK = (By.XPATH, "//p[text()='Лента заказов']/..")
    ACCOUNT_LINK = (By.XPATH, "//p[text()='Личный Кабинет']/..")
