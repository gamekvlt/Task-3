import allure

from pages.base_page import BasePage
from locators.forgot_password_locators import ForgotPasswordLocators


class ForgotPasswordPage(BasePage):
    @allure.step("Открываем страницу восстановления пароля")
    def open_forgot_password(self):
        self.open("/forgot-password")

    @allure.step("Вводим email и нажимаем 'Восстановить'")
    def submit_email(self, email: str):
        self.set_value(ForgotPasswordLocators.EMAIL_INPUT, email)
        self.click(ForgotPasswordLocators.RECOVER_BUTTON)

    @allure.step("Открыта страница восстановления пароля")
    def is_opened(self) -> bool:
        return "/forgot-password" in self.current_url()
