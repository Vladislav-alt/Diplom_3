import allure
import logging
from locators.profile_page_locators import ProfilePageLocators
from pages.burger_constructor_page import MainPage

logger = logging.getLogger(__name__)


class ProfilePage(MainPage):
    @allure.step('Нажать на кнопку "История заказов"')
    def click_on_order_history_button(self):
        self.page_loading_wait()
        self.click_on_element(ProfilePageLocators.BTN_ORDER_HISTORY)

    @allure.step('Нажать на кнопку "Выход"')
    def click_on_logout_button(self):
        self.page_loading_wait()
        
        self.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        
        self.click_on_element(ProfilePageLocators.BTN_LOGOUT)
        
        self.wait_for_url_contains("/login")
        self.wait_for_element(ProfilePageLocators.TEXT_LOGIN, timeout=10)

    @allure.step("Проверить, что отображается страница профиля")
    def is_profile_page_displayed(self):
        current_url = self.get_current_url()
        if "/account" not in current_url:
            return False

        key_elements = [
            ProfilePageLocators.BTN_LOGOUT,
            ProfilePageLocators.BTN_ORDER_HISTORY,
        ]

        found_elements = 0
        for element in key_elements:
            if self.is_element_present(element, timeout=5):
                found_elements += 1

        return found_elements >= 1

    @allure.step("Проверить наличие элементов на странице")
    def check_profile_elements_presence(self):
        elements_status = {}

        elements_to_check = [
            (ProfilePageLocators.BTN_LOGOUT, "Кнопка выхода"),
            (ProfilePageLocators.BTN_ORDER_HISTORY, "Кнопка истории заказов"),
            (ProfilePageLocators.INPUT_NAME, "Поле имени"),
            (ProfilePageLocators.INPUT_EMAIL, "Поле email"),
            (ProfilePageLocators.BTN_SAVE, "Кнопка сохранения"),
            (ProfilePageLocators.ANY_PROFILE_ELEMENT, "Любой элемент профиля"),
        ]

        for locator, description in elements_to_check:
            try:
                is_present = self.is_element_present(locator, timeout=3)
                elements_status[description] = is_present
            except Exception as e:
                elements_status[description] = False
                logger.debug(f"Ошибка при поиске {description}: {e}")

        return elements_status

    @allure.step("Проверить наличие ключевых элементов профиля")
    def check_key_profile_elements_presence(self):
        elements_status = self.check_profile_elements_presence()
        
        key_elements_found = [
            desc
            for desc, status in elements_status.items()
            if status
            and any(keyword in desc for keyword in ["выхода", "истории", "элемент"])
        ]
        
        return len(key_elements_found) > 0, elements_status