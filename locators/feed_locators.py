from selenium.webdriver.common.by import By


class FeedLocators:
    ORDER_CARD = (By.XPATH, "//ul[contains(@class,'OrderFeed_list')]/li")
    MODAL = (By.XPATH, "//section[contains(@class,'Modal_modal__')]")
    MODAL_CLOSE = (By.XPATH, "//section[contains(@class,'Modal_modal__')]//button[contains(@class,'Modal_modal__close')]")
    TOTAL_ALL_TIME = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TOTAL_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    IN_WORK_ORDERS = (By.XPATH, "//ul[contains(@class,'OrderFeed_orderListReady')]/li")
