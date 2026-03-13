import allure

from pages.base_page import BasePage
from locators.header_locators import HeaderLocators


class Header(BasePage):
    @allure.step("Переходим в Конструктор")
    def go_to_constructor(self):
        self.click(HeaderLocators.CONSTRUCTOR_LINK)

    @allure.step("Переходим в Ленту заказов")
    def go_to_feed(self):
        self.click(HeaderLocators.FEED_LINK)

    @allure.step("Переходим в Личный кабинет")
    def go_to_account(self):
        self.click(HeaderLocators.ACCOUNT_LINK)
