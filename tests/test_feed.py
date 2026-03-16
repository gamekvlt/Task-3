import allure

from pages.feed_page import FeedPage
from pages.app_actions import AppActions
from utils.config import BASE_URL
from utils.test_credentials import TEST_USER_EMAIL, TEST_USER_PASSWORD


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
        actions = AppActions(driver, BASE_URL)
        actions.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)
        actions.create_order()

        profile = actions.open_order_history()
        assert profile.has_orders_in_history() is True

    @allure.title("При создании нового заказа увеличивается счётчик 'Выполнено за все время'")
    def test_total_all_time_increases_after_order(self, driver):
        feed = FeedPage(driver, BASE_URL)
        feed.open_feed()
        before = feed.total_all_time()

        actions = AppActions(driver, BASE_URL)
        actions.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)
        actions.create_order()

        feed.open_feed()
        after = feed.total_all_time()

        assert after >= before + 1

    @allure.title("При создании нового заказа увеличивается счётчик 'Выполнено за сегодня'")
    def test_total_today_increases_after_order(self, driver):
        feed = FeedPage(driver, BASE_URL)
        feed.open_feed()
        before = feed.total_today()

        actions = AppActions(driver, BASE_URL)
        actions.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)
        actions.create_order()

        feed.open_feed()
        after = feed.total_today()

        assert after >= before + 1

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_new_order_number_appears_in_work(self, driver):
        actions = AppActions(driver, BASE_URL)
        actions.login(TEST_USER_EMAIL, TEST_USER_PASSWORD)
        order_number = actions.create_order()

        feed = FeedPage(driver, BASE_URL)
        feed.open_feed()
        in_work = feed.in_work_numbers()

        assert order_number in in_work
