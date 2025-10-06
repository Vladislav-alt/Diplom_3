from selenium.webdriver.common.by import By

class ProfilePageLocators:
    """Локаторы страницы личного кабинета пользователя."""

    # Основные элементы профиля 
    PROFILE_SECTION = (By.XPATH, '//section[contains(@class, "Account") or contains(@class, "Profile")]')
    INPUT_NAME = (By.XPATH, '//input[@name="Name" or @placeholder="Имя"]')
    INPUT_EMAIL = (By.XPATH, '//input[@type="email" or contains(@name, "email") or @placeholder="Логин"]')
    INPUT_PASSWORD = (By.XPATH, '//input[@type="password"]')
    
    # Кнопки
    BTN_SAVE = (By.XPATH, '//button[contains(text(), "Сохранить")]')
    BTN_CANCEL = (By.XPATH, '//button[contains(text(), "Отмена")]')
    BTN_LOGOUT = (By.XPATH, '//button[contains(text(), "Выход")]')
    
    # Навигация
    BTN_ORDER_HISTORY = (By.XPATH, '//a[contains(text(), "История заказов")]')
    BTN_PROFILE = (By.XPATH, '//a[contains(text(), "Профиль")]')
    
    # Элементы для проверок
    TEXT_LOGIN = (By.XPATH, '//h2[contains(text(), "Вход")]')
    
    # Универсальные локаторы для любого элемента на странице профиля
    ANY_PROFILE_ELEMENT = (By.XPATH, '//*[contains(text(), "Профиль") or contains(text(), "История заказов") or contains(text(), "Выход")]')
    PROFILE_CONTAINER = (By.XPATH, '//main | //section | //div[contains(@class, "container")]')