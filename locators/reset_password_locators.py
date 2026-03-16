from selenium.webdriver.common.by import By


class ResetPasswordLocators:
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль' or @type='password']")
    EYE_ICON = (By.XPATH, "//div[contains(@class,'input__icon')]/..")
    ACTIVE_INPUT = (By.XPATH, "//div[contains(@class,'input_status_active')]//input")
