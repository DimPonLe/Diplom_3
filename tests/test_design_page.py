import pytest
import time
import allure
from pages.design_page import DesignPage
from urls import HOME_URL, ORDERS_URL

@allure.epic("Stellar Burgers - Конструктор")
@allure.feature("Основные функции конструктора")
class TestDesignPage:

    @allure.title("Переход на страницу конструктора по кнопке 'Конструктор'")
    @allure.description("Тест проверяет, что кнопка 'Конструктор' в header переводит на главную страницу")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_click_design_going_to_url_desing(self, driver):
        with allure.step("Инициализировать страницу конструктора"):
            design_page = DesignPage(driver)
        
        with allure.step("Перейти со страницы логина на конструктор"):
            design_page.navigate_to_login_and_back_to_design()
        
        with allure.step("Получить текущий URL"):
            current_url = design_page.get_current_url()
        
        with allure.step(f"Проверить, что текущий URL равен {HOME_URL}"):
            assert current_url == HOME_URL, \
                f"Ожидался URL {HOME_URL}, получен {current_url}"
        
        allure.attach(f"Текущий URL: {current_url}", name="URL проверка", 
                      attachment_type=allure.attachment_type.TEXT)

    @allure.title("Переход на страницу заказов по кнопке 'Лента Заказов'")
    @allure.description("Тест проверяет, что кнопка 'Лента Заказов' в header переводит на страницу заказов")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_click_order_going_to_url_order(self, driver):
        with allure.step("Инициализировать страницу конструктора"):
            design_page = DesignPage(driver)
        
        with allure.step("Перейти со страницы логина на страницу заказов"):
            design_page.navigate_to_login_and_back_to_order()
        
        with allure.step("Получить текущий URL"):
            current_url = design_page.get_current_url()
        
        with allure.step(f"Проверить, что текущий URL равен {ORDERS_URL}"):
            assert current_url == ORDERS_URL, \
                f"Ожидался URL {ORDERS_URL}, получен {current_url}"

    @allure.title("Открытие окна деталей ингредиента")
    @allure.description("Тест проверяет, что при клике на ингредиент появляется окно с деталями")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("category", [1, 2, 3], 
                             ids=["булка", "соус", "начинка"])
    def test_click_ingredient_visible_info_window(self, driver, category):
        with allure.step("Инициализировать страницу конструктора"):
            design_page = DesignPage(driver)
        
        with allure.step(f"Кликнуть на ингредиент категории {category}"):
            design_page.click_ingredient_by_index(category)
        
        with allure.step("Проверить видимость окна с деталями"):
            is_visible = design_page.is_info_window_visible()
            allure.attach(f"Окно видимо: {is_visible}", name="Видимость окна",
                         attachment_type=allure.attachment_type.TEXT)
            
            assert is_visible, f"Инфо-окно не видно после клика на категорию {category}"

    @allure.title("Закрытие окна деталей ингредиента крестиком")
    @allure.description("Тест проверяет, что окно с деталями закрывается при клике на крестик")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("category", [1, 2, 3],
                             ids=["булка", "соус", "начинка"])
    def test_click_cross_close_info_window(self, driver, category):
        with allure.step("Инициализировать страницу конструктора"):
            design_page = DesignPage(driver)
        
        with allure.step(f"Открыть окно деталей для категории {category}"):
            design_page.click_ingredient_by_index(category)
        
        with allure.step("Кликнуть на крестик для закрытия окна"):
            design_page.close_ingredient_window()
        
        with allure.step("Короткая пауза для анимации закрытия"):
            time.sleep(0.5)
        
        with allure.step("Проверить, что окно больше не видно"):
            is_not_visible = design_page.is_info_window_not_visible()
            allure.attach(f"Окно не видимо: {is_not_visible}", name="Закрытие окна",
                         attachment_type=allure.attachment_type.TEXT)
            
            assert is_not_visible, "Окно с деталями не закрылось"

    @allure.title("Проверка увеличения счетчиков ингредиентов")
    @allure.description("Тест проверяет корректное увеличение счетчиков при добавлении ингредиентов")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("category,expected_increase", [
        (1, 2),  # Булки: +2
        (2, 1),  # Соусы: +1
        (3, 1)   # Начинки: +1
    ], ids=["булка +2", "соус +1", "начинка +1"])
    def test_counter_increases_correctly(self, driver, category, expected_increase):
        category_names = {1: "булки", 2: "соуса", 3: "начинки"}
        category_name = category_names.get(category, f"категория {category}")
        
        with allure.step("Инициализировать страницу конструктора"):
            design_page = DesignPage(driver)
        
        with allure.step(f"Перейти на главную страницу {HOME_URL}"):
            design_page.driver.get(HOME_URL)
            time.sleep(3)
        
        with allure.step(f"Получить начальное значение счетчика для {category_name}"):
            initial = design_page.get_counter_value_by_category(category)
            allure.attach(f"Начальное значение: {initial}", name="Счетчик до",
                         attachment_type=allure.attachment_type.TEXT)
        
        with allure.step(f"Добавить ингредиент категории {category_name}"):
            final = design_page.add_ingredient_and_check_counter(category)
            allure.attach(f"Конечное значение: {final}", name="Счетчик после",
                         attachment_type=allure.attachment_type.TEXT)
        
        with allure.step(f"Проверить увеличение счетчика на {expected_increase}"):
            expected = initial + expected_increase
            allure.attach(
                f"Было: {initial}, Стало: {final}, Ожидалось: {expected}",
                name="Результат проверки счетчика",
                attachment_type=allure.attachment_type.TEXT
            )
            
            assert final == expected, (
                f"Счетчик {category_name} должен увеличиться на {expected_increase}. "
                f"Было: {initial}, Стало: {final}, Ожидалось: {expected}"
            )