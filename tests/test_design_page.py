import pytest
import allure
import logging
from pages.design_page import DesignPage
from locators.base_page_locators import *
from urls import HOME_URL, ORDERS_URL, LOGIN_URL
from locators.design_page_locators import *

# Создаем логгер для тестового модуля
logger = logging.getLogger(__name__)

@allure.epic("Stellar Burgers - Конструктор")
@allure.feature("Основные функции конструктора")
class TestDesignPage:

    @allure.title("Переход со страницы логина на конструктор")
    def test_navigate_to_login_and_back_to_design(self, driver):
        logger.info("Тест: Переход со страницы логина на конструктор")
        
        with allure.step("Инициализировать страницу конструктора"):
            design_page = DesignPage(driver)
        
        with allure.step("Открыть страницу логина"):
            logger.debug("Открытие страницы логина")
            design_page.open_url(LOGIN_URL)
            design_page.wait_for_page_loaded()
            logger.debug("Страница логина загружена")
        
        with allure.step("Дождаться закрытия модального окна"):
            logger.debug("Ожидание закрытия модального окна")
            design_page.wait_for_modal_to_close(timeout=5)
        
        with allure.step("Дождаться кликабельности кнопки конструктора"):
            logger.debug("Ожидание кликабельности кнопки конструктора")
            element = design_page.wait_for_element_clickable_no_overlay(designer_button, timeout=10)
        
        with allure.step("Кликнуть на кнопку конструктора"):
            logger.info("Клик на кнопку конструктора")
            try:
                element.click()
                logger.debug("Обычный клик успешен")
            except Exception as e:
                logger.warning(f"Обычный клик не сработал, используем JS: {e}")
                design_page.execute_script("arguments[0].click();", element)
                logger.debug("Клик через JS выполнен")
            
            design_page.wait_for_page_loaded()
        
        with allure.step("Проверить URL страницы"):
            current_url = design_page.get_current_url()
            logger.info(f"Текущий URL: {current_url}")
            logger.info(f"Ожидаемый URL: {HOME_URL}")
            
            assert current_url == HOME_URL, f"Ожидался URL {HOME_URL}, получен {current_url}"
            logger.info("✅ URL соответствует ожидаемому")
    
    @allure.title("Переход со страницы логина на страницу заказов")
    def test_navigate_to_login_and_back_to_order(self, driver):
        logger.info("Тест: Переход на страницу заказов")
        
        with allure.step("Инициализировать страницу конструктора"):
            design_page = DesignPage(driver)
        
        with allure.step("Открыть страницу логина"):
            logger.debug("Открытие страницы логина")
            design_page.open_url(LOGIN_URL)
            design_page.wait_for_page_loaded()
        
        with allure.step("Дождаться закрытия модального окна"):
            logger.debug("Ожидание закрытия модального окна")
            design_page.wait_for_modal_to_close(timeout=5)
        
        with allure.step("Дождаться кликабельности кнопки заказов"):
            logger.debug("Ожидание кликабельности кнопки заказов")
            element = design_page.wait_for_element_clickable_no_overlay(list_order_button, timeout=10)
        
        with allure.step("Кликнуть на кнопку заказов"):
            logger.info("Клик на кнопку заказов")
            try:
                element.click()
                logger.debug("Обычный клик успешен")
            except Exception as e:
                logger.warning(f"Обычный клик не сработал: {e}")
                design_page.execute_script("arguments[0].click();", element)
                logger.debug("Клик через JS выполнен")
            
            design_page.wait_for_page_loaded()
        
        with allure.step("Проверить URL страницы заказов"):
            current_url = design_page.get_current_url()
            logger.info(f"Текущий URL: {current_url}")
            
            assert "/feed" in current_url, f"URL должен содержать '/feed', получен {current_url}"
            logger.info("✅ URL содержит '/feed'")

    @allure.title("Открытие окна деталей ингредиента")
    @pytest.mark.parametrize("ingredient_locator, ingredient_name", [
        (first_bun, "булка"),
        (first_sauce, "соус"),
        (first_topping, "начинка")
    ], ids=["булка", "соус", "начинка"])
    def test_click_ingredient_visible_info_window(self, driver, ingredient_locator, ingredient_name):
        logger.info(f"Тест: Открытие окна деталей для {ingredient_name}")
        
        with allure.step("Инициализировать страницу конструктора"):
            design_page = DesignPage(driver)
        
        with allure.step(f"Кликнуть на {ingredient_name}"):
            logger.info(f"Клик на {ingredient_name}")
            design_page.click(ingredient_locator)
        
        with allure.step("Ожидать появления окна деталей"):
            logger.debug("Ожидание окна деталей")
            design_page.wait_for_ingredient_details()
        
        with allure.step(f"Проверить видимость окна с деталями {ingredient_name}"):
            is_visible = design_page.is_info_window_visible()
            logger.info(f"Окно деталей видимо: {is_visible}")
            
            assert is_visible, f"Инфо-окно не видно после клика на {ingredient_name}"
            logger.info(f"✅ Окно деталей для {ingredient_name} успешно открыто")
    
    @allure.title("Закрытие окна деталей ингредиента крестиком")
    @pytest.mark.parametrize("ingredient_locator, ingredient_name", [
        (first_bun, "булка"),
        (first_sauce, "соус"),
        (first_topping, "начинка")
    ], ids=["булка", "соус", "начинка"])
    def test_click_cross_close_info_window(self, driver, ingredient_locator, ingredient_name):
        logger.info(f"Тест: Закрытие окна деталей для {ingredient_name}")
        
        with allure.step("Инициализировать страницу конструктора"):
            design_page = DesignPage(driver)
        
        with allure.step(f"Открыть окно деталей для {ingredient_name}"):
            logger.info(f"Открытие окна для {ingredient_name}")
            design_page.click(ingredient_locator)
            design_page.wait_for_ingredient_details()
            logger.debug("Окно деталей открыто")
        
        with allure.step("Кликнуть на крестик для закрытия окна"):
            logger.info("Клик на крестик для закрытия")
            design_page.close_ingredient_window()
        
        design_page.wait_for_element_invisible(title_info_ingredient, timeout=3)
        
        with allure.step(f"Проверить, что окно {ingredient_name} больше не видно"):
            is_not_visible = design_page.is_info_window_not_visible()
            logger.info(f"Окно не видимо: {is_not_visible}")
            
            assert is_not_visible, f"Окно с деталями {ingredient_name} не закрылось"
            logger.info(f"✅ Окно для {ingredient_name} успешно закрыто")
    
    @allure.title("Проверка увеличения счетчиков ингредиентов")
    @pytest.mark.parametrize("drag_locator, counter_locator, ingredient_name, expected_increase", [
        (first_bun, first_bun_counter, "булка", 2),
        (first_sauce, first_sauce_counter, "соус", 1),
        (first_topping, first_topping_counter, "начинка", 1)
    ], ids=["булка +2", "соус +1", "начинка +1"])
    def test_counter_increases_correctly(self, driver, drag_locator, counter_locator, 
                                         ingredient_name, expected_increase):
        logger.info(f"Тест: Проверка счетчика для {ingredient_name}")
        
        with allure.step("Инициализировать страницу конструктора"):
            design_page = DesignPage(driver)
        
        with allure.step(f"Перейти на главную страницу {HOME_URL}"):
            logger.debug("Переход на главную страницу")
            design_page.open_url(HOME_URL)
            design_page.wait_for_page_loaded()
        
        with allure.step(f"Получить начальное значение счетчика для {ingredient_name}"):
            initial = design_page.get_counter_value(counter_locator)
            logger.info(f"Начальное значение счетчика {ingredient_name}: {initial}")
        
        with allure.step(f"Добавить {ingredient_name}"):
            logger.info(f"Добавление {ingredient_name}")
            if design_page.is_firefox():
                logger.debug("Использую JS метод для Firefox")
                design_page.add_ingredient_with_js(drag_locator)
            else:
                logger.debug("Использую drag-and-drop для Chrome")
                design_page.drag_ingredient_to_constructor(drag_locator)
            logger.debug(f"{ingredient_name} добавлен")

        with allure.step(f"Получить конечное значение счетчика {ingredient_name}"):
            final = design_page.get_counter_value(counter_locator)
            logger.info(f"Конечное значение счетчика {ingredient_name}: {final}")
        
        with allure.step(f"Проверить увеличение счетчика на {expected_increase}"):
            expected = initial + expected_increase
            logger.info(f"Ожидаемое значение: {expected}")
            
            if final == expected:
                logger.info(f"✅ Счетчик {ingredient_name} увеличился правильно: {initial} → {final}")
            else:
                logger.error(f"❌ Счетчик {ingredient_name} неверный: {initial} → {final}, ожидалось {expected}")
            
            assert final == expected, (
                f"Счетчик {ingredient_name} должен увеличиться на {expected_increase}. "
                f"Было: {initial}, Стало: {final}, Ожидалось: {expected}"
            )