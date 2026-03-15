import allure

from pages.header import Header
from pages.main_page import MainPage
from pages.login_page import LoginPage
from utils.config import BASE_URL
from utils.test_credentials import TEST_USER_EMAIL, TEST_USER_PASSWORD


@allure.feature("Основной функционал")
class TestMainFunctionality:
    @allure.title("Переход по клику на 'Конструктор'")
    def test_go_to_constructor(self, driver):
        header = Header(driver, BASE_URL)
        header.open("/feed")
        header.go_to_constructor()

        assert header.url_endswith(BASE_URL) is True

    @allure.title("Переход по клику на 'Лента заказов'")
    def test_go_to_feed(self, driver):
        header = Header(driver, BASE_URL)
        header.open("/")
        header.go_to_feed()

        assert header.url_contains("/feed") is True

    @allure.title("Клик по ингредиенту открывает модальное окно с деталями")
    def test_ingredient_modal_opens(self, driver):
        main = MainPage(driver, BASE_URL)
        main.open_main()
        main.click_first_ingredient()

        assert main.modal_is_open() is True

    @allure.title("Модальное окно закрывается кликом по крестику")
    def test_ingredient_modal_closes_by_cross(self, driver):
        main = MainPage(driver, BASE_URL)
        main.open_main()
        main.click_first_ingredient()
        assert main.modal_is_open() is True

        main.close_modal()
        assert main.modal_is_open() is False

    @allure.title("При добавлении ингредиента в заказ увеличивается каунтер")
    def test_add_ingredient_increases_counter(self, driver):
        main = MainPage(driver, BASE_URL)
        main.open_main()

        before = main.get_first_ingredient_counter()
        main.drag_first_ingredient_to_constructor()
        after = main.get_first_ingredient_counter()

        assert after > before

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_in_user_can_place_order(self, driver):
        login = LoginPage(driver, BASE_URL)
        login.open_login()
        login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)

        main = MainPage(driver, BASE_URL)
        main.open_main()
        main.drag_first_ingredient_to_constructor()
        main.click_place_order()

        order_number = main.wait_order_number()
        assert order_number.strip() != ""
