import allure

from pages.base_page import BasePage
from locators.feed_locators import FeedLocators


class FeedPage(BasePage):
    @allure.step("Открываем ленту заказов")
    def open_feed(self):
        self.open("/feed")

    @allure.step("Кликаем на первый заказ")
    def click_first_order(self):
        self.click(FeedLocators.ORDER_CARD)

    @allure.step("Закрываем модалку заказа")
    def close_modal(self):
        self.click(FeedLocators.MODAL_CLOSE)
        self.wait_for_invisibility(FeedLocators.MODAL)

    @allure.step("Модалка открыта")
    def modal_is_open(self) -> bool:
        return self.is_visible(FeedLocators.MODAL)

    @allure.step("Считываем 'Выполнено за все время'")
    def total_all_time(self) -> int:
        return int(self.get_text(FeedLocators.TOTAL_ALL_TIME))

    @allure.step("Считываем 'Выполнено за сегодня'")
    def total_today(self) -> int:
        return int(self.get_text(FeedLocators.TOTAL_TODAY))

    @allure.step("Получаем список номеров заказов 'В работе'")
    def in_work_numbers(self) -> list[str]:
        items = self.driver.find_elements(*FeedLocators.IN_WORK_ORDERS)
        return [i.text.strip() for i in items if i.text.strip()]
