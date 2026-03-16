import allure

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step("Открываем главную страницу")
    def open_main(self):
        self.open("/")

    @allure.step("Кликаем по ингредиенту")
    def click_first_ingredient(self):
        self.click(MainPageLocators.INGREDIENT_CARD)

    @allure.step("Закрываем модальное окно")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE)
        self.wait_for_invisibility(MainPageLocators.MODAL)

    @allure.step("Модалка открыта")
    def modal_is_open(self) -> bool:
        return self.is_visible(MainPageLocators.MODAL)

    @allure.step("Перетаскиваем ингредиент в конструктор")
    def drag_first_ingredient_to_constructor(self):
        self.drag_and_drop(MainPageLocators.INGREDIENT_CARD, MainPageLocators.CONSTRUCTOR_DROP_AREA)

    @allure.step("Считываем каунтер ингредиента")
    def get_first_ingredient_counter(self) -> int:
        ingredient = self.find_element(MainPageLocators.INGREDIENT_CARD)
        counters = ingredient.find_elements(*MainPageLocators.INGREDIENT_COUNTER)
        if not counters:
            return 0
        return int(counters[0].text)

    @allure.step("Нажимаем 'Оформить заказ'")
    def click_place_order(self):
        self.click(MainPageLocators.ADD_TO_ORDER_BUTTON)

    @allure.step("Ждём номера заказа")
    def wait_order_number(self) -> str:
        return self.get_text(MainPageLocators.ORDER_NUMBER)
