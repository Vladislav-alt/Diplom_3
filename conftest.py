import logging
import allure
import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.urls import Url
from utils.generators import generate_user_data
from pages.login_page import LoginPage
from pages.burger_constructor_page import MainPage
from locators.burger_constructor_page_locators import MainPageLocators

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("ui-tests")


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    with allure.step(f"Запустить браузер {request.param}"):
        if request.param == "chrome":
            options = ChromeOptions()
            options.add_argument("--headless=new")
            options.add_argument("--disable-gpu")
            options.add_argument("--no-sandbox")
            options.add_argument("--window-size=1920,1080")
            driver = webdriver.Chrome(options=options)

        elif request.param == "firefox":
            options = FirefoxOptions()
            options.add_argument("--headless")
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")
            driver = webdriver.Firefox(options=options)

        driver.get(Url.MAIN_URL)

        yield driver
        driver.quit()


@pytest.fixture
def to_login_page(driver):
    with allure.step("Перейти на страницу авторизации"):
        page = MainPage(driver)
        page.page_loading_wait()
        page.click_on_login_button()
        return driver


@pytest.fixture
def to_forgot_password_page(to_login_page):
    with allure.step("Перейти на страницу восстановления пароля"):
        page = LoginPage(to_login_page)
        page.page_loading_wait()
        page.click_on_forgot_password_button()
        return to_login_page


@pytest.fixture
def to_order_feed_page(driver):
    with allure.step("Перейти на страницу Ленты заказов"):
        page = MainPage(driver)
        page.page_loading_wait()
        page.click_on_order_feed_button()
        return driver


@pytest.fixture
def new_user():
    with allure.step("Создать нового пользователя через API"):
        email, password, name = generate_user_data()
        user_body = {"email": email, "password": password, "name": name}

        try:
            logger.info(f"Создание пользователя: {email}")
            response = requests.post(Url.API_REG_URL, json=user_body, timeout=10)
            response.raise_for_status()
            response_data = response.json()

            yield {
                "user_body": user_body,
                "token": response_data.get("accessToken", ""),
                "refresh_token": response_data.get("refreshToken", ""),
            }

        except Exception as e:
            logger.error(f"Ошибка при создании пользователя: {e}")
            pytest.skip(f"Не удалось создать пользователя через API: {e}")

    with allure.step("Удалить пользователя"):
        try:
            requests.delete(
                Url.API_USER_URL,
                headers={"Authorization": response_data.get("accessToken", "")},
                timeout=5,
            )
            logger.info("Пользователь удалён через API")
        except Exception as e:
            logger.error(f"Ошибка при удалении пользователя: {e}")


@pytest.fixture
def login(driver, new_user):
    if new_user is None:
        pytest.skip("Пользователь не создан")

    with allure.step("Авторизоваться новым пользователем"):
        page = MainPage(driver)
        page.page_loading_wait()

        page.click_on_login_button()

        login_page = LoginPage(driver)
        email = new_user["user_body"]["email"]
        password = new_user["user_body"]["password"]
        login_page.authorize_user(email, password)

        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located(MainPageLocators.LK_BUTTON)
        )
        return driver


@pytest.fixture
def to_personal_page(login):
    with allure.step("Перейти в Личный кабинет"):
        page = MainPage(login)
        page.page_loading_wait()

        if page.is_element_present(MainPageLocators.BTN_LOGIN_MAIN, timeout=3):
            pytest.skip("Пользователь не авторизован")

        page.click_on_personal_acc_button()

        WebDriverWait(page.driver, 15).until(EC.url_contains("/account"))
        return login


@pytest.fixture
def default_user(new_user):
    if new_user is None:
        pytest.skip("Пользователь не создан")

    return {
        "email": new_user["user_body"]["email"],
        "password": new_user["user_body"]["password"],
        "accessToken": new_user["token"],
    }


@pytest.fixture
def create_order(default_user):
    return {
        "order_number": "12345",
        "user_email": default_user["email"],
        "user_password": default_user["password"],
    }
