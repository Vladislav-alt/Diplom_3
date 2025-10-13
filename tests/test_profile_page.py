import allure
import pytest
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

        page.wait_for_url_contains("/account")

        current_url = page.get_current_url()
        assert "/account" in current_url, f"URL не содержит /account: {current_url}"

    @allure.title("Проверка открытия истории заказов из Личного кабинета")
    def test_open_order_history_from_personal_acc_page(self, to_personal_page):
        page = ProfilePage(to_personal_page)
        page.click_on_order_history_button()

        page.wait_for_url_contains("/account/order-history")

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

        has_key_elements, elements_status = page.check_key_profile_elements_presence()

        assert has_key_elements, f"Не найдены ключевые элементы профиля. Статус: {elements_status}"

        if has_key_elements:
            allure.attach(
                str(elements_status),
                name="Статус элементов профиля",
                attachment_type=allure.attachment_type.TEXT,
            )