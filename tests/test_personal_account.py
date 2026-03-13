import allure

from pages.header import Header
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from utils.test_credentials import TEST_USER_EMAIL, TEST_USER_PASSWORD


@allure.feature("Личный кабинет")
class TestPersonalAccount:
    @allure.title("Переход по клику на 'Личный кабинет'")
    def test_go_to_account(self, driver, base_url):
        header = Header(driver, base_url)
        header.open("/")
        header.go_to_account()

        assert "/login" in driver.current_url or "/account" in driver.current_url

    @allure.title("Переход в раздел 'История заказов'")
    def test_go_to_order_history(self, driver, base_url):
        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)

        profile = ProfilePage(driver, base_url)
        profile.open_profile()
        profile.go_to_order_history()

        assert "/account/order-history" in driver.current_url

    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, base_url):
        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)

        profile = ProfilePage(driver, base_url)
        profile.open_profile()
        profile.logout()

        assert "/login" in driver.current_url
