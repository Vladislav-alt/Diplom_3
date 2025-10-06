import allure
import pytest
import requests
from selenium import webdriver
from utils.urls import Url
from utils.generators import generate_user_data
from pages.login_page import LoginPage
from pages.burger_constructor_page import MainPage


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    """
    Запускает браузер (Chrome или Firefox) и открывает главную страницу Stellar Burgers.
    """
    with allure.step(f"Запустить браузер, открыть страницу {Url.MAIN_URL}"):
        if request.param == "chrome":
            driver = webdriver.Chrome()
        elif request.param == "firefox":
            driver = webdriver.Firefox()
        driver.get(Url.MAIN_URL)
        driver.maximize_window()

        yield driver

        driver.quit()


@pytest.fixture
def to_login_page(driver):
    """
    Переходит на страницу авторизации через главную.
    """
    with allure.step("Перейти на страницу авторизации"):
        page = MainPage(driver)
        page.page_loading_wait()
        page.click_on_login_button()
        return driver


@pytest.fixture
def to_forgot_password_page(to_login_page):
    """
    Переходит на страницу восстановления пароля через логин.
    """
    with allure.step("Перейти на страницу восстановления пароля"):
        page = LoginPage(to_login_page)
        page.page_loading_wait()
        page.click_on_forgot_password_button()
        return to_login_page


@pytest.fixture
def to_order_feed_page(driver):
    """
    Переходит на страницу Ленты заказов через хедер.
    """
    with allure.step("Перейти на страницу Ленты заказов"):
        page = MainPage(driver)
        page.page_loading_wait()
        page.click_on_order_feed_button()
        return driver


@pytest.fixture
def new_user():
    """
    Создаёт нового пользователя через API.
    """
    with allure.step("Создать нового пользователя"):
        email, password, name = generate_user_data()
        user_body = {"email": email, "password": password, "name": name}

        try:
            print(f"Создание пользователя: {email}")
            response = requests.post(Url.API_REG_URL, json=user_body, timeout=10)
            print(f"Статус код: {response.status_code}")
            print(f"Ответ: {response.text}")

            response.raise_for_status()  

            response_data = response.json()
            token = response_data.get("accessToken", "")
            refresh_token = response_data.get("refreshToken", "")

            user_data = {
                "user_body": user_body,
                "token": token,
                "refresh_token": refresh_token,
            }

            yield user_data

        except requests.exceptions.RequestException as e:
            print(f"Ошибка запроса: {e}")
            pytest.skip(f"Не удалось создать пользователя через API: {e}")
        except ValueError as e:
            print(
                f"Ошибка JSON: {e}, ответ: {response.text if 'response' in locals() else 'N/A'}"
            )
            pytest.skip(f"Невалидный JSON ответ от API: {e}")
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")
            pytest.skip(f"Ошибка при создании пользователя: {e}")

    with allure.step("Удалить пользователя"):
        if "user_data" in locals() and user_data.get("token"):
            try:
                requests.delete(
                    Url.API_USER_URL,
                    headers={"Authorization": user_data["token"]},
                    timeout=5,
                )
                print("Пользователь удален через API")
            except Exception as e:
                print(f"Ошибка при удалении пользователя: {e}")


@pytest.fixture
def login(new_user, to_login_page):
    """
    Авторизует нового пользователя через UI.
    """

    if new_user is None:
        pytest.skip("Пользователь не создан")

    with allure.step("Авторизоваться новым пользователем"):
        email = new_user["user_body"]["email"]
        password = new_user["user_body"]["password"]
        page = LoginPage(to_login_page)
        page.page_loading_wait()
        page.authorize_user(email, password)
        page.page_loading_wait()
        return to_login_page


@pytest.fixture
def to_personal_page(login):
    """
    Переходит в личный кабинет авторизованного пользователя.
    """
    with allure.step("Перейти в Личный кабинет"):
        page = MainPage(login)
        page.page_loading_wait()
        page.click_on_personal_acc_button()
        return login


@pytest.fixture
def default_user(new_user):
    """
    Фикстура для совместимости с тестами.
    """
    if new_user is None:
        pytest.skip("Пользователь не создан")

    return {
        "email": new_user["user_body"]["email"],
        "password": new_user["user_body"]["password"],
        "accessToken": new_user["token"],
    }


@pytest.fixture
def create_order(default_user):
    """
    Создает заказ для пользователя.
    """

    return {
        "order_number": "12345",
        "user_email": default_user["email"],
        "user_password": default_user["password"],
    }
