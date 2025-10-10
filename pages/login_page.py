import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.burger_constructor_page import MainPage
from locators.login_page_locators import LoginPageLocators
from locators.burger_constructor_page_locators import MainPageLocators


class LoginPage(MainPage):
    @allure.step("Авторизоваться")
    def authorize_user(self, email, password):
        self.wait_for_element(LoginPageLocators.INPUT_EMAIL)
        self.send_keys_to_input(LoginPageLocators.INPUT_EMAIL, email)
        self.send_keys_to_input(LoginPageLocators.INPUT_PASSWORD, password)
        self.click_on_element(LoginPageLocators.BTN_LOGIN)

        WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(MainPageLocators.LK_BUTTON)
        )

    @allure.step('Нажать на кнопку "Восстановить пароль"')
    def click_on_forgot_password_button(self):
        self.page_loading_wait()
        self.click_on_element(LoginPageLocators.BTN_FORGOT_PASSWORD)

    @allure.step("Нажать на иконку скрытия пароля")
    def click_on_hide_password_icon(self):
        self.page_loading_wait()
        self.click_on_element(LoginPageLocators.ICON_HIDE_PASSWORD)

    @allure.step("Проверить активность поля ввода пароля")
    def check_active_password_field(self):
        element = self.wait_for_element(LoginPageLocators.INPUT_PASSWORD)
        return element.get_attribute("type") == "text"
