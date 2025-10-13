from selenium.webdriver.common.by import By

class PasswordLocators:
    """Локаторы страниц восстановления и сброса пароля."""

    # Страница "Восстановление пароля"
    INPUT_EMAIL = (By.XPATH, './/input[@type="text"]')
    BTN_RECOVER = (By.XPATH, './/button[text()="Восстановить"]')
    LINK_LOGIN = (By.XPATH, './/a[text()="Войти"]')
    
    # Страница "Ввод кода из письма"
    CODE_INPUT = (By.XPATH, './/input[@name="code"]')
    LABEL_CODE_HINT = (By.XPATH, './/label[text()="Введите код из письма"]')
    
    # Страница "Ввод нового пароля"
    INPUT_NEW_PASSWORD = (By.XPATH, './/input[@name="Введите новый пароль"]')
    BTN_SAVE_PASSWORD = (By.XPATH, './/button[text()="Сохранить"]')
    ICON_SHOW_PASSWORD = (By.XPATH, './/div[contains(@class, "input__icon-action")]')
    
    # Сообщения
    SUCCESS_MESSAGE = (By.XPATH, './/p[contains(text(), "пароль изменен")]')
    ERROR_MESSAGE = (By.XPATH, './/p[contains(@class, "error")]')