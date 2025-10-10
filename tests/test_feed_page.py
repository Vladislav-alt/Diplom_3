import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.feed_page_locators import OrderFeedPageLocators
from pages.feed_page import OrderFeedPage


class TestOrderFeed:
    @allure.title('Увеличение счётчика "Выполнено за все время" после нового заказа')
    def test_all_time_counter_increase_after_new_order(self, login):
        page = OrderFeedPage(login)

        page.click_on_order_feed_button()
        WebDriverWait(page.driver, 10).until(
            EC.visibility_of_element_located(OrderFeedPageLocators.ALL_TIME_COUNTER)
        )

        counter_before = int(page.get_number_of_all_orders_counter())

        page.click_on_constructor_button()
        page.create_order()
        page.wait_for_loading_animation_end(timeout=60)
        page.close_order_popup_screen()

        page.click_on_order_feed_button()
        WebDriverWait(page.driver, 10).until(
            EC.visibility_of_element_located(OrderFeedPageLocators.ALL_TIME_COUNTER)
        )

        counter_after = int(page.get_number_of_all_orders_counter())
        assert counter_after > counter_before

    @allure.title('Увеличение счётчика "Выполнено за сегодня" после нового заказа')
    def test_today_counter_increase_after_new_order(self, login):
        page = OrderFeedPage(login)

        page.click_on_order_feed_button()
        WebDriverWait(page.driver, 10).until(
            EC.visibility_of_element_located(OrderFeedPageLocators.TODAY_COUNTER)
        )

        counter_before = int(page.get_number_of_today_orders_counter())

        page.click_on_constructor_button()
        page.create_order()
        page.wait_for_loading_animation_end(timeout=60)
        page.close_order_popup_screen()

        page.click_on_order_feed_button()
        WebDriverWait(page.driver, 10).until(
            EC.visibility_of_element_located(OrderFeedPageLocators.TODAY_COUNTER)
        )

        counter_after = int(page.get_number_of_today_orders_counter())
        assert counter_after > counter_before

    @allure.title('Появление нового заказа в списке "В работе"')
    def test_new_order_visible_in_working_list(self, login):
        page = OrderFeedPage(login)

        page.create_order()
        page.wait_for_loading_animation_end(timeout=60)
        order_number = page.get_order_number()
        page.close_order_popup_screen()

        page.click_on_order_feed_button()
        WebDriverWait(page.driver, 10).until(
            EC.visibility_of_element_located(OrderFeedPageLocators.WORKING_ORDER_LIST)
        )

        working_orders = page.get_number_of_last_order_in_working_list()

        assert working_orders
        assert order_number in working_orders
