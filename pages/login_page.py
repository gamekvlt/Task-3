import allure

from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    @allure.step("Открываем страницу логина")
    def open_login(self):
        self.open("/login")

    @allure.step("Переходим на восстановление пароля")
    def go_to_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)

    @allure.step("Логинимся пользователем")
    def login(self, email: str, password: str):
        self.set_value(LoginPageLocators.EMAIL_INPUT, email)
        self.set_value(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Открыта страница логина")
    def is_opened(self) -> bool:
        return "/login" in self.current_url()
