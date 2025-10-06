import allure
from pages.burger_constructor_page import MainPage
from pages.feed_page import OrderFeedPage
from utils.data import ExpectedText
from utils.urls import Url
from locators.burger_constructor_page_locators import MainPageLocators


class TestMainFeatures:
    """
    Тесты основной функциональности конструктора бургера.
    """

    @allure.title('Проверка перехода по клику на "Конструктор"')
    def test_click_constructor_button(self, driver):
        page = MainPage(driver)
        page.click_on_order_feed_button()
        page.click_on_constructor_button()

        current_url = page.get_current_url().rstrip("/")
        expected_url = Url.MAIN_URL.rstrip("/")
        assert current_url == expected_url

    @allure.title('Проверка перехода по клику на "Лента заказов"')
    def test_click_order_feed_button(self, driver):
        page = MainPage(driver)
        page.click_on_order_feed_button()
        current_url = page.get_current_url().rstrip("/")
        expected_url = Url.ORDER_FEED_URL.rstrip("/")
        assert current_url == expected_url

    @allure.title("Проверка открытия деталей ингредиента")
    def test_open_ingredient_details_popup(self, driver):
        page = MainPage(driver)
        page.click_on_first_ingredient()
        actual_text = page.get_title_text_detail_ingredient_screen()
        assert actual_text == ExpectedText.DETAILS_INGREDIENT_TEXT

    @allure.title("Проверка закрытия окна деталей ингредиента")
    def test_close_ingredient_details_by_close_button(self, driver):
        page = MainPage(driver)
        page.click_on_first_ingredient()
        page.click_on_close_button_details_ingredient_screen()
        page.wait_element_invisible(MainPageLocators.WINDOW_WITH_DETAILS_TITLE)

    @allure.title("Проверка увеличения счетчика ингредиентов")
    def test_add_ingredient_in_order_counter_increase(self, driver):
        page = MainPage(driver)
        page.drop_bun_into_order_sector()
        counter_number = page.get_counter_number()
        assert int(counter_number) > 0

    @allure.title("Проверка оформления заказа авторизованным пользователем")
    def test_authorized_user_create_order(self, login):
        page = MainPage(login)
        page.wait_home_page_loading()
        page.create_order()
        actual_text = page.get_successful_text_popup_order_screen()
        assert "идентификатор заказа" in actual_text
