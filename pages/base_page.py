import allure
import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from seletools.actions import drag_and_drop

logger = logging.getLogger(__name__)


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Ожидать загрузку элемента: {locator}")
    def wait_element_loading(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Ожидать видимость элемента: {locator}")
    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Ожидать исчезновение элемента: {locator}")
    def wait_element_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step("Найти элемент: {locator}")
    def wait_and_find_element(self, locator, timeout=10):
        self.wait_element_loading(locator, timeout)
        return self.driver.find_element(*locator)

    @allure.step("Кликнуть по элементу")
    def click_element(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Перетащить элемент")
    def drag_and_drop_element(self, source_element, target_element):
        drag_and_drop(self.driver, source_element, target_element)

    @allure.step("Ожидать смену URL")
    def wait_url_change(self, old_url, timeout=5):
        return WebDriverWait(self.driver, timeout).until(EC.url_changes(old_url))

    @allure.step("Ожидать, что URL содержит текст: {text}")
    def wait_for_url_contains(self, text, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.url_contains(text))

    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Кликнуть на элемент: {locator}")
    def click_on_element(self, locator, timeout=30):
        element = self.wait_and_find_element(locator, timeout)
        self.click_element(element)

    @allure.step("Получить текст элемента: {locator}")
    def get_text_on_element(self, locator):
        element = self.wait_and_find_element(locator)
        return element.text

    @allure.step("Ввести текст: {keys} в поле: {locator}")
    def send_keys_to_input(self, locator, keys, clear_first=True):
        element = self.wait_and_find_element(locator)
        if clear_first:
            element.clear()
            self.wait_for_element_clickable(locator, timeout=5)
        element.send_keys(keys)

    @allure.step("Получить атрибут: {attribute} элемента: {locator}")
    def get_attribute(self, locator, attribute, timeout=10):
        element = self.wait_and_find_element(locator, timeout)
        return element.get_attribute(attribute)

    @allure.step("Ожидать загрузки страницы")
    def page_loading_wait(self, timeout=15):
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        try:
            self.wait_element_invisible(
                (By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay')]"), timeout
            )
        except TimeoutException:
            logger.debug("Модальное окно не исчезло в течение таймаута")

    @allure.step("Ожидать элемент: {locator}")
    def wait_for_element(self, locator, timeout=30):
        return self.wait_element_loading(locator, timeout)

    @allure.step("Ожидать исчезновение элемента: {locator}")
    def wait_for_element_disappear(self, locator, timeout=10):
        return self.wait_element_invisible(locator, timeout)

    @allure.step("Проверить наличие элемента: {locator}")
    def is_element_present(self, locator, timeout=5):
        try:
            self.wait_element_loading(locator, timeout)
            return True
        except TimeoutException:
            return False

    @allure.step("Ожидать присутствие элемента: {locator}")
    def wait_for_element_present(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    @allure.step("Ожидать кликабельность элемента: {locator}")
    def wait_for_element_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Выполнить скрипт: {script}")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step("Ожидать выполнения условия: {condition}")
    def wait_until(self, condition, timeout=10, message=""):
        return WebDriverWait(self.driver, timeout).until(condition, message)