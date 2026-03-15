import allure

from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.main_page import MainPage
from utils.config import BASE_URL
from utils.test_credentials import TEST_USER_EMAIL, TEST_USER_PASSWORD


def _login(driver):
    login = LoginPage(driver, BASE_URL)
    login.open_login()
    login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)


def _create_order(driver) -> str:
    main = MainPage(driver, BASE_URL)
    main.open_main()
    main.drag_first_ingredient_to_constructor()
    main.click_place_order()
    order_number = main.wait_order_number().strip()
    main.close_modal()
    return order_number


@allure.feature("Лента заказов")
class TestFeed:
    @allure.title("Клик по заказу в ленте открывает окно с деталями")
    def test_click_order_opens_details_modal(self, driver):
        feed = FeedPage(driver, BASE_URL)
        feed.open_feed()
        feed.click_first_order()

        assert feed.modal_is_open() is True

    @allure.title("Заказы пользователя отображаются в истории заказов")
    def test_user_orders_are_visible_in_order_history(self, driver):
        _login(driver)
        _create_order(driver)

        profile = ProfilePage(driver, BASE_URL)
        profile.open_profile()
        profile.go_to_order_history()

        assert profile.has_orders_in_history() is True

    @allure.title("При создании нового заказа увеличивается счётчик 'Выполнено за все время'")
    def test_total_all_time_increases_after_order(self, driver):
        feed = FeedPage(driver, BASE_URL)
        feed.open_feed()
        before = feed.total_all_time()

        _login(driver)
        _create_order(driver)

        feed.open_feed()
        after = feed.total_all_time()

        assert after >= before + 1

    @allure.title("При создании нового заказа увеличивается счётчик 'Выполнено за сегодня'")
    def test_total_today_increases_after_order(self, driver):
        feed = FeedPage(driver, BASE_URL)
        feed.open_feed()
        before = feed.total_today()

        _login(driver)
        _create_order(driver)

        feed.open_feed()
        after = feed.total_today()

        assert after >= before + 1

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_new_order_number_appears_in_work(self, driver):
        _login(driver)
        order_number = _create_order(driver)

        feed = FeedPage(driver, BASE_URL)
        feed.open_feed()
        in_work = feed.in_work_numbers()

        assert order_number in in_work
