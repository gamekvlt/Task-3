import allure

from pages.base_page import BasePage
from locators.reset_password_locators import ResetPasswordLocators


class ResetPasswordPage(BasePage):
    @allure.step("Открываем страницу сброса пароля")
    def open_reset_password(self):
        self.open("/reset-password")

    @allure.step("Кликаем по иконке показать/скрыть пароль")
    def toggle_password_visibility(self):
        self.click(ResetPasswordLocators.EYE_ICON)

    @allure.step("Поле пароля активно (подсвечено)")
    def password_input_is_active(self) -> bool:
        return self.is_visible(ResetPasswordLocators.ACTIVE_INPUT)

    @allure.step("Открыта страница сброса пароля")
    def is_opened(self) -> bool:
        return "/reset-password" in self.current_url()
