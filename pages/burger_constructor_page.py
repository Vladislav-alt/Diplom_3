import allure
import logging
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage
from locators.burger_constructor_page_locators import MainPageLocators

logger = logging.getLogger(__name__)


class MainPage(BasePage):
    @allure.step('Нажать на кнопку "Личный кабинет"')
    def click_on_personal_acc_button(self):
        self.page_loading_wait()
        self.click_on_element(MainPageLocators.LK_BUTTON)

    @allure.step('Нажать на кнопку "Конструктор"')
    def click_on_constructor_button(self):
        self.page_loading_wait()
        self.click_on_element(MainPageLocators.CONSTRUCT_BUTTON)

    @allure.step('Нажать на кнопку "Лента заказов"')
    def click_on_order_feed_button(self):
        self.page_loading_wait()
        self.click_on_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step('Нажать на кнопку "Войти в аккаунт"')
    def click_on_login_button(self):
        self.page_loading_wait()
        self.click_on_element(MainPageLocators.BTN_LOGIN_MAIN)

    @allure.step('Нажать на изображение ингредиента')
    def click_on_first_ingredient(self):
        self.page_loading_wait()
        self.click_on_element(MainPageLocators.INGREDIENT)

    @allure.step('Закрыть модальное окно деталей ингредиента')
    def click_on_close_button_details_ingredient_screen(self):
        self.page_loading_wait()
        self.click_on_element(MainPageLocators.WINDOW_WITH_DETAILS_CLOSE_BUTTON)

    @allure.step('Нажать на кнопку "Оформить заказ"')
    def click_on_create_order_button(self):
        self.page_loading_wait()
        self.click_on_element(MainPageLocators.ORDER_BUTTON)

    @allure.step('Перетащить булку в конструктор бургера')
    def drop_bun_into_order_sector(self):
        self.page_loading_wait()
        
        self.wait_for_element_present(MainPageLocators.INGREDIENT)
        
        source_element = self.wait_and_find_element(MainPageLocators.INGREDIENT)
        target_element = self.wait_and_find_element(MainPageLocators.CONSTRUCTOR_BASKET)
        self.drag_and_drop_element(source_element, target_element)
        
        self.wait_until(
            lambda driver: self.get_counter_number() != "0",
            timeout=10
        )

    @allure.step('Получить значение счётчика ингредиента')
    def get_counter_number(self):
        try:
            counter = self.wait_and_find_element(MainPageLocators.INGREDIENT_COUNTER, timeout=5)
            return counter.text
        except TimeoutException:
            return "0"

    @allure.step('Получить заголовок модального окна ингредиента')
    def get_title_text_detail_ingredient_screen(self):
        return self.get_text_on_element(MainPageLocators.WINDOW_WITH_DETAILS_TITLE)

    @allure.step('Получить текст подтверждения заказа')
    def get_successful_text_popup_order_screen(self):
        return self.get_text_on_element(MainPageLocators.WINDOW_ORDER_TITLE)

    @allure.step('Оформить заказ')
    def create_order(self):
        self.drop_bun_into_order_sector()
        self.click_on_create_order_button()

    @allure.step("Закрыть модальное окно заказа")
    def close_order_popup_screen(self):
        self.click_on_element(MainPageLocators.WINDOW_ORDER_CLOSE_BUTTON)

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        try:
            return self.get_text_on_element(MainPageLocators.WINDOW_ORDER_NUMBER)
        except TimeoutException:
            return "0000"

    @allure.step("Дождаться окончания загрузки")
    def wait_for_loading_animation_end(self, timeout=30):
        try:
            self.wait_for_element_disappear(MainPageLocators.IMG_LOADING_ANIMATION, timeout)
        except TimeoutException:
            logger.debug("Анимация загрузки не исчезла в течение таймаута")

    @allure.step('Ожидание загрузки главной страницы')
    def wait_home_page_loading(self):
        self.wait_element_loading(MainPageLocators.TITLE)

    @allure.step("Проверить, что пользователь авторизован")
    def is_user_authorized(self):
        return self.is_element_present(MainPageLocators.LK_BUTTON, timeout=5) and \
               not self.is_element_present(MainPageLocators.BTN_LOGIN_MAIN, timeout=2)

    @allure.step("Закрыть окно деталей ингредиента и дождаться исчезновения")
    def close_ingredient_details_and_wait(self):
        self.click_on_close_button_details_ingredient_screen()
        self.wait_element_invisible(MainPageLocators.WINDOW_WITH_DETAILS_TITLE)