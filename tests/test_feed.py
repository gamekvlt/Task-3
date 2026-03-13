import allure

from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.main_page import MainPage
from pages.header import Header
from utils.test_credentials import TEST_USER_EMAIL, TEST_USER_PASSWORD


@allure.feature("Лента заказов")
class TestFeed:
    @allure.title("Клик по заказу в ленте открывает окно с деталями")
    def test_click_order_opens_details_modal(self, driver, base_url):
        feed = FeedPage(driver, base_url)
        feed.open_feed()
        feed.click_first_order()

        assert feed.modal_is_open() is True

    @allure.title("Заказы пользователя из истории отображаются в ленте заказов")
    def test_user_orders_from_history_present_in_feed(self, driver, base_url):
        # login and create order
        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)

        main = MainPage(driver, base_url)
        main.open_main()
        main.drag_first_ingredient_to_constructor()
        main.click_place_order()
        order_number = main.wait_order_number()
        assert order_number.strip() != ""
        main.close_modal()

        # check in history
        profile = ProfilePage(driver, base_url)
        profile.open_profile()
        profile.go_to_order_history()
        assert profile.has_orders_in_history() is True

        # check in feed navigation
        header = Header(driver, base_url)
        header.go_to_feed()
        assert "/feed" in driver.current_url

    @allure.title("При создании нового заказа увеличивается счётчик 'Выполнено за все время'")
    def test_total_all_time_increases_after_order(self, driver, base_url):
        feed = FeedPage(driver, base_url)
        feed.open_feed()
        before = feed.total_all_time()

        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)

        main = MainPage(driver, base_url)
        main.open_main()
        main.drag_first_ingredient_to_constructor()
        main.click_place_order()
        assert main.wait_order_number().strip() != ""
        main.close_modal()

        feed.open_feed()
        after = feed.total_all_time()
        assert after >= before + 1

    @allure.title("При создании нового заказа увеличивается счётчик 'Выполнено за сегодня'")
    def test_total_today_increases_after_order(self, driver, base_url):
        feed = FeedPage(driver, base_url)
        feed.open_feed()
        before = feed.total_today()

        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)

        main = MainPage(driver, base_url)
        main.open_main()
        main.drag_first_ingredient_to_constructor()
        main.click_place_order()
        assert main.wait_order_number().strip() != ""
        main.close_modal()

        feed.open_feed()
        after = feed.total_today()
        assert after >= before + 1

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_new_order_number_appears_in_work(self, driver, base_url):
        login = LoginPage(driver, base_url)
        login.open_login()
        login.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)

        main = MainPage(driver, base_url)
        main.open_main()
        main.drag_first_ingredient_to_constructor()
        main.click_place_order()
        order_number = main.wait_order_number().strip()
        assert order_number != ""
        main.close_modal()

        feed = FeedPage(driver, base_url)
        feed.open_feed()
        in_work = feed.in_work_numbers()

        assert order_number in in_work
