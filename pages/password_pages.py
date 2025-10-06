import allure
from pages.base_page import BasePage
from locators.password_pages_locators import PasswordLocators

class PasswordPage(BasePage):
    """
    Page Object страниц восстановления пароля.
    """

    @allure.step('Ввести email для восстановления пароля')
    def fill_email_input(self, email: str):
        self.send_keys_to_input(PasswordLocators.INPUT_EMAIL, email)

    @allure.step('Нажать кнопку "Восстановить"')
    def click_on_recover_button(self):
        self.click_on_element(PasswordLocators.BTN_RECOVER)

    @allure.step('Получить текст подсказки поля ввода кода')
    def get_text_of_code_input(self) -> str:
        try:
            placeholder = self.get_attribute(PasswordLocators.CODE_INPUT, "placeholder")
            if placeholder:
                return placeholder
        except:
            pass
        
        return self.get_text_on_element(PasswordLocators.LABEL_CODE_HINT)

    @allure.step('Нажать на ссылку "Войти"')
    def click_on_login_link(self):
        self.click_on_element(PasswordLocators.LINK_LOGIN)