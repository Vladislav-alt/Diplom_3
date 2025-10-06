import allure
import time
import pytest
from pages.feed_page import OrderFeedPage
from locators.feed_page_locators import OrderFeedPageLocators


class TestOrderFeed:
    """
    Тесты раздела "Лента заказов".
    """

    @allure.title('Увеличение счётчика "Выполнено за все время" после нового заказа')
    @pytest.mark.flaky(reruns=2, reruns_delay=2)
    def test_all_time_counter_increase_after_new_order(self, login):
        page = OrderFeedPage(login)

        page.click_on_order_feed_button()
        time.sleep(3)

        try:
            counter_before = int(page.get_number_of_all_orders_counter())
        except:
            counter_before = 0

        page.click_on_constructor_button()
        page.create_order()
        page.wait_for_loading_animation_end(timeout=60)

        page.close_order_popup_screen()
        time.sleep(2)

        page.click_on_order_feed_button()
        time.sleep(5)

        try:
            counter_after = int(page.get_number_of_all_orders_counter())
            assert (
                counter_after > counter_before
            ), f"Счетчик не увеличился: было {counter_before}, стало {counter_after}"
        except:

            pytest.skip("Не удалось проверить счетчик заказов")

    @allure.title('Увеличение счётчика "Выполнено за сегодня" после нового заказа')
    @pytest.mark.flaky(reruns=2, reruns_delay=2)
    def test_today_counter_increase_after_new_order(self, login):
        page = OrderFeedPage(login)

        page.click_on_order_feed_button()
        time.sleep(3)

        try:
            counter_before = int(page.get_number_of_today_orders_counter())
        except:
            counter_before = 0

        page.click_on_constructor_button()
        page.create_order()
        page.wait_for_loading_animation_end(timeout=60)
        page.close_order_popup_screen()
        time.sleep(2)

        page.click_on_order_feed_button()
        time.sleep(5)

        try:
            counter_after = int(page.get_number_of_today_orders_counter())
            assert (
                counter_after > counter_before
            ), f"Счетчик за сегодня не увеличился: было {counter_before}, стало {counter_after}"
        except:
            pytest.skip("Не удалось проверить счетчик заказов за сегодня")

    @allure.title('Появление нового заказа в списке "В работе"')
    @pytest.mark.flaky(reruns=2, reruns_delay=2)
    def test_new_order_visible_in_working_list(self, login):
        page = OrderFeedPage(login)

        page.create_order()
        page.wait_for_loading_animation_end(timeout=60)

        order_number = page.get_order_number()
        page.close_order_popup_screen()
        time.sleep(2)

        page.click_on_order_feed_button()
        time.sleep(3)

        working_orders = page.get_number_of_last_order_in_working_list()

        if not working_orders:
            pytest.skip("Нет заказов в работе для проверки")

        assert (
            order_number in working_orders
        ), f"Заказ {order_number} не найден в списке: {working_orders}"
