from selenium.webdriver.common.by import By


class MainPageLocators:
    INGREDIENT_CARD = (By.XPATH, "//a[contains(@class,'BurgerIngredient')]")
    INGREDIENT_NAME_IN_MODAL = (By.XPATH, "//h2[contains(text(),'Детали ингредиента')]/..//p[contains(@class,'text_type_main-medium')]")
    MODAL = (By.XPATH, "//section[contains(@class,'Modal_modal__')]")
    MODAL_CLOSE = (By.XPATH, "//section[contains(@class,'Modal_modal__')]//button[contains(@class,'Modal_modal__close')]")
    ADD_TO_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class,'Modal_modal__title') and string-length(normalize-space())>0]")
    # Counter inside card (selected ingredient)
    INGREDIENT_COUNTER = (By.XPATH, ".//p[contains(@class,'counter_counter__num')]")
    # Drag&drop target area (constructor)
    CONSTRUCTOR_DROP_AREA = (By.XPATH, "//section[contains(@class,'BurgerConstructor_basket')]")
