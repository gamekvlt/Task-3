import allure

from pages.base_page import BasePage
from locators.profile_locators import ProfileLocators


class ProfilePage(BasePage):
    @allure.step("Открываем профиль")
    def open_profile(self):
        self.open("/account/profile")

    @allure.step("Переходим в историю заказов")
    def go_to_order_history(self):
        self.click(ProfileLocators.ORDER_HISTORY_LINK)

    @allure.step("Выходим из аккаунта")
    def logout(self):
        self.click(ProfileLocators.LOGOUT_BUTTON)

    @allure.step("Есть карточки заказов в истории")
    def has_orders_in_history(self) -> bool:
        return self.is_visible(ProfileLocators.ORDER_CARD_IN_HISTORY)

    @allure.step("Открыта история заказов")
    def order_history_is_opened(self) -> bool:
        return "/account/order-history" in self.current_url()
