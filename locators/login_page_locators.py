from selenium.webdriver.common.by import By

class LoginPageLocators:
    """Локаторы страницы входа (логина)."""

    INPUT_EMAIL = (By.XPATH, "//input[@name='name']")
    INPUT_PASSWORD = (By.XPATH, "//input[@name='Пароль']")
    BTN_LOGIN = (By.XPATH, "//button[text()='Войти']")
    BTN_FORGOT_PASSWORD = (By.XPATH, "//a[text()='Восстановить пароль']")
    ICON_HIDE_PASSWORD = (By.XPATH, "//div[@class='input__icon input__icon-action']")
    TEXT_LOGIN = (By.XPATH, "//h2[text()='Вход']")