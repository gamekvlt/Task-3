import allure

from pages.header import Header
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from utils.config import BASE_URL
from utils.test_credentials import TEST_USER_EMAIL, TEST_USER_PASSWORD


@allure.feature("Личный кабинет")
class TestPersonalAccount:
    @allure.title("Переход по клику на 'Личный кабинет' переводит на страницу логина для неавторизованного пользователя")
    def test_go_to_account_redirects_to_login_when_unauthorized(self, driver):
        header = Header(driver, BASE_URL)
        header.open("/")
        header.go_to_account()

        login = LoginPage(driver, BASE_URL)
        assert login.is_opened() is True

    @allure.title("Переход в раздел 'История заказов' для авторизованного пользователя")
    def test_go_to_order_history(self, driver):
        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)

        profile = ProfilePage(driver, BASE_URL)
        profile.open_profile()
        profile.go_to_order_history()

        assert profile.order_history_is_opened() is True

    @allure.title("Выход из аккаунта переводит на страницу логина")
    def test_logout(self, driver):
        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)

        profile = ProfilePage(driver, BASE_URL)
        profile.open_profile()
        profile.logout()

        assert login.is_opened() is True
