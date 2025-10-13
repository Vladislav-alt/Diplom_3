class Url:
    """
    Константы с URL-адресами веб-приложения и его API.
    """

    MAIN_URL = 'https://stellarburgers.education-services.ru'
    """Главная страница приложения."""

    # Веб-страницы
    PASSWORD_URL = f'{MAIN_URL}/forgot-password'
    """Страница восстановления пароля."""

    LOGIN_URL = f'{MAIN_URL}/login'
    """Страница авторизации."""

    PERSONAL_ACC_URL = f'{MAIN_URL}/account'
    """Страница личного кабинета."""

    ORDER_HISTORY_URL = f'{MAIN_URL}/account/order-history'
    """Страница истории заказов."""

    ORDER_FEED_URL = f'{MAIN_URL}/feed'
    """Публичная лента заказов."""

    # API endpoints - полные пути
    API_REG_URL = f'{MAIN_URL}/api/auth/register'
    """Эндпоинт API для регистрации пользователя."""

    API_USER_URL = f'{MAIN_URL}/api/auth/user'
    """Эндпоинт API для получения, изменения и удаления пользователя."""

    API_ORDER_URL = f'{MAIN_URL}/api/orders'
    """Эндпоинт API для создания заказов."""

    API_LOGIN_URL = f'{MAIN_URL}/api/auth/login'
    """Эндпоинт API для авторизации."""

    API_LOGOUT_URL = f'{MAIN_URL}/api/auth/logout'
    """Эндпоинт API для выхода."""