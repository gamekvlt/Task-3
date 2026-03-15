import allure

from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from utils.config import BASE_URL
from utils.test_credentials import TEST_USER_EMAIL


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Переход на страницу восстановления пароля по кнопке 'Восстановить пароль'")
    def test_go_to_forgot_password_from_login(self, driver):
        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.go_to_forgot_password()

        forgot = ForgotPasswordPage(driver, BASE_URL)
        assert forgot.is_opened() is True

    @allure.title("Ввод почты и клик по кнопке 'Восстановить' переводит на страницу сброса пароля")
    def test_submit_email_and_go_to_reset_password(self, driver):
        forgot = ForgotPasswordPage(driver, BASE_URL)
        forgot.open_forgot_password()
        forgot.submit_email(TEST_USER_EMAIL)

        reset = ResetPasswordPage(driver, BASE_URL)
        assert reset.is_opened() is True

    @allure.title("Клик показать/скрыть пароль делает поле активным")
    def test_toggle_password_makes_input_active(self, driver):
        reset = ResetPasswordPage(driver, BASE_URL)
        reset.open_reset_password()
        reset.toggle_password_visibility()

        assert reset.password_input_is_active() is True
