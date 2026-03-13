import allure

from pages.header import Header
from pages.main_page import MainPage
from pages.login_page import LoginPage
from utils.test_credentials import TEST_USER_EMAIL, TEST_USER_PASSWORD


@allure.feature("Основной функционал")
class TestMainFunctionality:
    @allure.title("Переход по клику на 'Конструктор'")
    def test_go_to_constructor(self, driver, base_url):
        header = Header(driver, base_url)
        header.open("/feed")
        header.go_to_constructor()

        assert driver.current_url.rstrip("/").endswith(base_url.rstrip("/"))

    @allure.title("Переход по клику на 'Лента заказов'")
    def test_go_to_feed(self, driver, base_url):
        header = Header(driver, base_url)
        header.open("/")
        header.go_to_feed()

        assert "/feed" in driver.current_url

    @allure.title("Клик по ингредиенту открывает модальное окно с деталями")
    def test_ingredient_modal_opens(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_main()
        main.click_first_ingredient()

        assert main.ingredient_modal_is_open() is True

    @allure.title("Модальное окно закрывается кликом по крестику")
    def test_ingredient_modal_closes_by_cross(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_main()
        main.click_first_ingredient()
        assert main.ingredient_modal_is_open() is True

        main.close_modal()
        assert main.ingredient_modal_is_open() is False

    @allure.title("При добавлении ингредиента в заказ увеличивается каунтер")
    def test_add_ingredient_increases_counter(self, driver, base_url):
        main = MainPage(driver, base_url)
        main.open_main()

        before = main.get_first_ingredient_counter()
        main.drag_first_ingredient_to_constructor()
        after = main.get_first_ingredient_counter()

        assert after > before

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_in_user_can_place_order(self, driver, base_url):
        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)

        main = MainPage(driver, base_url)
        main.open_main()
        main.drag_first_ingredient_to_constructor()
        main.click_place_order()

        order_number = main.wait_order_number()
        assert order_number.strip() != ""
