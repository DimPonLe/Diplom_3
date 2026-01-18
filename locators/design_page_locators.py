from selenium.webdriver.common.by import By

title_design_burger = [By.XPATH, "//h1[normalize-space()='Соберите бургер']"]

# ингредиенты по категориям
first_bun = [By.XPATH, "//ul[1]/a[1]/p[contains(@class, 'BurgerIngredient_ingredient__text')]"]
last_bun = [By.XPATH, "//ul[1]/a[last()]/p[contains(@class, 'BurgerIngredient_ingredient__text')]"]
first_sauce = [By.XPATH, "//ul[2]/a[1]/p[contains(@class, 'BurgerIngredient_ingredient__text')]"]
last_sauce = [By.XPATH, "//ul[2]/a[last()]/p[contains(@class, 'BurgerIngredient_ingredient__text')]"]
first_topping = [By.XPATH, "//ul[3]/a[1]/p[contains(@class, 'BurgerIngredient_ingredient__text')]"]
last_topping = [By.XPATH, "//ul[3]/a[last()]/p[contains(@class, 'BurgerIngredient_ingredient__text')]"]

# всплывающее окно
window_info = [By.XPATH, "//div[contains(@class, 'Modal_modal__container__Wo2l')]"]
title_info_window = [By.XPATH, ".//h2[normalize-space()='Детали ингредиента']"]
name_component = [By.XPATH, "//section[contains(@class, 'Modal_modal_opened__')]//p[contains(@class, 'text text_type_main-medium')]"]

# логотип крестик
close_button = [By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified')]"]

# заголовок Детали ингредиента
title_info_ingredient = [By.XPATH, "//h2[normalize-space()='Детали ингредиента']"]

# область, куда надо перетащить ингредиенты
area_constructor = [By.XPATH, "//img[contains(@class, 'constructor-element__image')]"]

# счётчики у ингредиентов
first_bun_counter = [By.XPATH, "//ul[1]/a[1]//p[contains(@class, 'counter_counter__num')]"]
last_bun_counter = [By.XPATH, "//ul[1]/a[last()]//p[contains(@class, 'counter_counter__num')]"]
first_sauce_counter = [By.XPATH, "//ul[2]/a[1]//p[contains(@class, 'counter_counter__num')]"]
last_sauce_counter = [By.XPATH, "//ul[2]/a[last()]//p[contains(@class, 'counter_counter__num')]"]
first_topping_counter = [By.XPATH, "//ul[3]/a[1]//p[contains(@class, 'counter_counter__num')]"]
last_topping_counter = [By.XPATH, "//ul[3]/a[last()]//p[contains(@class, 'counter_counter__num')]"]

# Кнопка Оформить заказ
order_button = [By.XPATH, "//button[text()='Оформить заказ']"]
# номер заказа
order_number = [By.XPATH, ".//h2[contains(@class, 'Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8')]"]

modal_overlay = [By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]"]

element_1 = [By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]"]
