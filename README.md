Автоматические UI-тесты для веб-приложения Stellar Burgers.
Тесты написаны с использованием Page Object и запускаются в браузерах Google Chrome и Mozilla Firefox.

# Запуск всех тестов
pytest -v

# Запуск тестов с генерацией отчетов
pytest --alluredir=allure-results
allure serve allure-results

Структура проекта

Все page_object -> в пакете page_objects

Фикстуры -> в файле conftest.py

Все тесты -> в пакете tests

Все локаторы -> в пакете locators