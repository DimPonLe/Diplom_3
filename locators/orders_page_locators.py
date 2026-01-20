from selenium.webdriver.common.by import By

# Заголовок
title_list_orders = (By.XPATH, ".//h1[normalize-space()='Лента заказов']")

# Количество выполненных за всё время
all_finish_orders = (By.XPATH, ".//div[contains(@class, 'undefined mb-15')]/p[contains(@class, 'OrderFeed_number__2MbrQ')]")

# Количество выполненных за сегодня
all_finish_today_orders = (By.XPATH, ".//div[3]/p[contains(@class, 'OrderFeed_number__2MbrQ')]")

# Номер в работе с нулём
in_work_order = (By.XPATH, ".//ul[contains(@class, 'OrderFeed_orderListReady__1YFem')]/li[contains(@class, 'text text_type_digits-default mb-2')]")

# все текущие заказы готовы
all_orders_done = (By.XPATH, "/li[contains(@class, 'text text_type_main-small')]")

