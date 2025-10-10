from tests.data.test_data import INVALID_EMAILS
import allure
from pages.login_page import LoginPage
from pages.password_pages import PasswordPage
from utils.data import ExpectedText
from utils.urls import Url
from locators.password_pages_locators import PasswordLocators


class TestPasswordPage:
    """
    Тесты страниц восстановления пароля.
    """

    @allure.title("Проверка успешного ввода почты для восстановления пароля")
    def test_send_email_for_recover_password(self, new_user, to_forgot_password_page):
        page = PasswordPage(to_forgot_password_page)
        page.fill_email_input(new_user["user_body"]["email"])
        page.click_on_recover_button()
        actual_text = page.get_text_of_code_input()
        assert actual_text == ExpectedText.MAIL_CODE_PLACEHOLDER_TEXT

    @allure.title("Проверка перехода на страницу восстановления пароля")
    def test_open_recover_password_page_from_login(self, to_login_page):
        page = LoginPage(to_login_page)
        page.click_on_forgot_password_button()
        current_url = page.get_current_url().rstrip("/")
        expected_url = Url.PASSWORD_URL.rstrip("/")
        assert current_url == expected_url

    @allure.title("Проверка активности поля пароля при клике на иконку")
    def test_click_hide_password_icon_makes_active_password_field(self, to_login_page):
        page = LoginPage(to_login_page)
        page.click_on_hide_password_icon()
        assert page.check_active_password_field()

    @allure.title("Проверка перехода со страницы восстановления на страницу логина")
    def test_navigate_to_login_from_password_recovery(self, to_forgot_password_page):
        page = PasswordPage(to_forgot_password_page)
        page.click_on_login_link()
        current_url = page.get_current_url().rstrip("/")
        expected_url = Url.LOGIN_URL.rstrip("/")
        assert current_url == expected_url

    @allure.title("Проверка ввода невалидного email для восстановления")
    def test_recover_password_with_invalid_email(self, to_forgot_password_page):
        page = PasswordPage(to_forgot_password_page)
        page.fill_email_input(INVALID_EMAILS[0])
        page.click_on_recover_button()

        current_url = page.get_current_url().rstrip("/")
        expected_url = Url.PASSWORD_URL.rstrip("/")
        assert current_url == expected_url
