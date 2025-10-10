import allure
from pages.burger_constructor_page import MainPage
from locators.feed_page_locators import OrderFeedPageLocators
from locators.burger_constructor_page_locators import MainPageLocators


class OrderFeedPage(MainPage):
    @allure.step("Получить общее количество выполненных заказов")
    def get_number_of_all_orders_counter(self) -> int:
        text = self.wait_and_find_element(
            OrderFeedPageLocators.ALL_ORDERS_COUNTER
        ).text.strip()
        digits = "".join(ch for ch in text if ch.isdigit())
        return int(digits) if digits else 0

    @allure.step("Получить количество заказов за сегодня")
    def get_number_of_today_orders_counter(self) -> int:
        text = self.wait_and_find_element(
            OrderFeedPageLocators.TODAY_ORDERS_COUNTER
        ).text.strip()
        digits = "".join(ch for ch in text if ch.isdigit())
        return int(digits) if digits else 0

    @allure.step('Получить номер первого заказа в списке "В работе"')
    def get_number_of_last_order_in_working_list(self) -> str:
        order_num = self.wait_and_find_element(OrderFeedPageLocators.ORDER_IN_WORK)
        return order_num.text

    @allure.step("Получить номер заказа из модального окна")
    def get_order_number_from_modal(self) -> str:
        order_num = self.wait_and_find_element(MainPageLocators.WINDOW_ORDER_NUMBER)
        return order_num.text