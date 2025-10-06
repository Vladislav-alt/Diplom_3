import allure
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from seletools.actions import drag_and_drop


class BasePage:
    """
    Базовый класс страницы. Содержит общие методы взаимодействия с элементами UI.
    """

    def __init__(self, driver):
        self.driver = driver

    def wait_element_loading(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_element_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def wait_and_find_element(self, locator, timeout=10):
        self.wait_element_loading(locator, timeout)
        return self.driver.find_element(*locator)

    def click_element(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    def drag_and_drop_element(self, source_element, target_element):
        drag_and_drop(self.driver, source_element, target_element)

    def wait_url_change(self, old_url, timeout=5):
        return WebDriverWait(self.driver, timeout).until(EC.url_changes(old_url))

    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Кликнуть на элемент")
    def click_on_element(self, locator, timeout=30):
        element = self.wait_and_find_element(locator, timeout)
        self.click_element(element)

    @allure.step("Получить текст элемента")
    def get_text_on_element(self, locator):
        element = self.wait_and_find_element(locator)
        return element.text

    @allure.step("Ввести текст в поле ввода")
    def send_keys_to_input(self, locator, keys, clear_first=True):
        element = self.wait_and_find_element(locator)
        if clear_first:
            element.clear()
            time.sleep(0.5)
        element.send_keys(keys)

    @allure.step("Получить значение атрибута элемента")
    def get_attribute(self, locator, attribute, timeout=10):
        element = self.wait_and_find_element(locator, timeout)
        return element.get_attribute(attribute)

    @allure.step("Ожидаем исчезновения оверлея и загрузок")
    def page_loading_wait(self, timeout=15):
        try:
            self.wait_element_invisible(
                (By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay')]"), timeout
            )
        except:
            pass
        time.sleep(1)

    @allure.step("Подождать видимости элемента")
    def wait_for_element(self, locator, timeout=30):
        return self.wait_element_loading(locator, timeout)

    @allure.step("Подождать исчезновение элемента")
    def wait_for_element_disappear(self, locator, timeout=10):
        return self.wait_element_invisible(locator, timeout)

    @allure.step("Проверить наличие элемента на странице")
    def is_element_present(self, locator, timeout=5):
        try:
            self.wait_element_loading(locator, timeout)
            return True
        except:
            return False
