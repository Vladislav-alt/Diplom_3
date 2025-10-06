from selenium.webdriver.common.by import By

class MainPageLocators:
    """Локаторы главной страницы конструктора Stellar Burgers."""

    # Навигация
    LK_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    BTN_LOGIN_MAIN = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")
    CONSTRUCT_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    
    # Ингредиенты
    INGREDIENT = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient__1TVf6')]")
    INGREDIENT_COUNTER = (By.XPATH, "//p[@class='counter_counter__num__3nue1']")
    CONSTRUCTOR_BASKET = (By.XPATH, "//ul[@class='BurgerConstructor_basket__list__l9dp_']")
    
    # Модальные окна
    WINDOW_WITH_DETAILS_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")
    WINDOW_WITH_DETAILS_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened__3ISw4')]//button")
    
    # Заказы
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    WINDOW_ORDER_TITLE = (By.XPATH, "//p[text()='идентификатор заказа']")
    WINDOW_ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_shadow__3ikwq')]")
    WINDOW_ORDER_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified__3V5XS')]")
    
    # Загрузка
    TITLE = (By.XPATH, "//h1")  
    IMG_LOADING_ANIMATION = (By.XPATH, "//img[contains(@src, 'loading')]")