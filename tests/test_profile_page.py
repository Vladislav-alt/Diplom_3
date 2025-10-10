import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.profile_page import ProfilePage
from pages.burger_constructor_page import MainPage
from utils.urls import Url


class TestProfilePage:
    """
    Тесты функциональности личного кабинета.
    """

    @allure.title("Проверка перехода в Личный кабинет с главной страницы")
    def test_open_personal_acc_page_from_main_page(self, login):
        page = MainPage(login)

        assert page.is_user_authorized(), "Пользователь не авторизован"

        page.click_on_personal_acc_button()

        WebDriverWait(page.driver, 15).until(EC.url_contains("/account"))

        current_url = page.get_current_url()
        assert "/account" in current_url, f"URL не содержит /account: {current_url}"

    @allure.title("Проверка открытия истории заказов из Личного кабинета")
    def test_open_order_history_from_personal_acc_page(self, to_personal_page):
        page = ProfilePage(to_personal_page)
        page.click_on_order_history_button()

        WebDriverWait(page.driver, 15).until(EC.url_contains("/account/order-history"))

        current_url = page.get_current_url()
        assert (
            "/account/order-history" in current_url
        ), f"URL не содержит order-history: {current_url}"

    @allure.title("Проверка выхода из аккаунта со страницы Личного кабинета")
    def test_logout_from_personal_page(self, to_personal_page):
        page = ProfilePage(to_personal_page)
        page.click_on_logout_button()

        current_url = page.get_current_url()
        assert "/login" in current_url, f"URL не содержит /login: {current_url}"

    @allure.title("Проверка загрузки страницы профиля")
    def test_user_data_displayed_in_profile(self, to_personal_page):
        page = ProfilePage(to_personal_page)
        current_url = page.get_current_url()
        assert "/account" in current_url, f"URL не содержит /account: {current_url}"
        assert page.is_profile_page_displayed(), "Страница профиля не загрузилась"

    @allure.title("Проверка наличия элементов в профиле")
    def test_update_profile_data(self, to_personal_page):
        page = ProfilePage(to_personal_page)

        current_url = page.get_current_url()
        assert "/account" in current_url, f"Неверный URL: {current_url}"

        elements_status = page.check_profile_elements_presence()

        key_elements_found = [
            desc
            for desc, status in elements_status.items()
            if status
            and any(keyword in desc for keyword in ["выхода", "истории", "элемент"])
        ]

        assert (
            len(key_elements_found) > 0
        ), f"Не найдены ключевые элементы профиля. Статус: {elements_status}"

        allure.attach(
            "\n".join(key_elements_found),
            name="Найденные ключевые элементы профиля",
            attachment_type=allure.attachment_type.TEXT,
        )
