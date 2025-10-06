from selenium.webdriver.common.by import By


class OrderFeedPageLocators:
    CONSTRUCT_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    LK_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")

    ORDER = (By.XPATH, "//li[contains(@class,'OrderHistory_listItem__2x95r')][1]")
    ORDER_NUMBER_FROM_FEED = (
        By.XPATH,
        "//a[@class='OrderHistory_link__1iNby'][1]//p[contains(text(), 'Сегодня')]/preceding-sibling::p",
    )

    WINDOW_WITH_INFO = (By.XPATH, "//div[contains(@class, 'Modal_orderBox__1xWdi')]")

    COUNTER_ALL_ORDERS = (
        By.XPATH,
        "//p[text()='Выполнено за все время:']/following-sibling::p",
    )
    COUNTER_TODAY_ORDERS = (
        By.XPATH,
        "//p[text()='Выполнено за сегодня:']/following-sibling::p",
    )

    ORDER_IN_WORK = (
        By.CSS_SELECTOR,
        "ul.OrderFeed_orderListReady__1YFem li.text_type_digits-default",
    )
