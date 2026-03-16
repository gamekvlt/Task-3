import allure

from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage


class AppActions:
    """Высокоуровневые действия пользователя (используется в тестах вместо хелперов в test-файлах)."""

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    @allure.step("Логинимся тестовым пользователем")
    def login(self, email: str, password: str) -> None:
        login_page = LoginPage(self.driver, self.base_url)
        login_page.open_login()
        login_page.login(email, password)

    @allure.step("Создаём заказ (перетаскиваем ингредиент и оформляем)")
    def create_order(self) -> str:
        main = MainPage(self.driver, self.base_url)
        main.open_main()
        main.drag_first_ingredient_to_constructor()
        main.click_place_order()
        order_number = main.wait_order_number().strip()
        main.close_modal()
        return order_number

    @allure.step("Открываем историю заказов")
    def open_order_history(self) -> ProfilePage:
        profile = ProfilePage(self.driver, self.base_url)
        profile.open_profile()
        profile.go_to_order_history()
        return profile
