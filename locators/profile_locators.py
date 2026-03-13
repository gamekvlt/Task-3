from selenium.webdriver.common.by import By


class ProfileLocators:
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    ORDER_CARD_IN_HISTORY = (By.XPATH, "//ul[contains(@class,'OrderHistory_list')]/li")
