import pytest
import allure
import logging
from locators.design_page_locators import *
from locators.orders_page_locators import *
from locators.base_page_locators import *
from urls import *
from pages.design_page import DesignPage
from pages.order_page import OrdersPage

# Создаем логгер для тестового модуля
logger = logging.getLogger(__name__)

@allure.suite("Тесты обновления счётчиков")
class TestOrderCountersUpdate:

    @allure.title("Общий счётчик увеличивается после создания заказа")
    def test_total_counter_increases_after_order_creation_optimized(self, driver, login_page):
        """Тест общего счетчика заказов"""
        logger.info("Тест: Общий счетчик увеличивается после создания заказа")
        
        design_page = DesignPage(driver)
        
        # 1. Логин
        with allure.step("1. Авторизация пользователя"):
            logger.info("Шаг 1: Авторизация пользователя")
            user_data = login_page.login_with_new_user()
            design_page.wait_for_page_loaded()
            logger.debug("Пользователь успешно авторизован")
        
        # 2. Начальный счетчик
        with allure.step("2. Получение начального значения счетчика"):
            logger.info("Шаг 2: Получение начального значения счетчика")
            design_page.open_url(ORDERS_URL)
            design_page.wait_for_page_loaded()
            logger.debug("Страница заказов загружена")
            
            initial_counter = design_page.wait_for_element_visible(all_finish_orders)
            initial_count = int(initial_counter.text)
            logger.info(f"Начальный счетчик заказов: {initial_count}")
        
        # 3. Переход на главную
        with allure.step("3. Переход на главную страницу"):
            logger.info("Шаг 3: Переход на главную страницу")
            design_page.open_url(HOME_URL)
            design_page.wait_for_element_visible(title_design_burger)
            logger.debug("Главная страница загружена")
        
        # 4. Добавление ингредиентов
        with allure.step("4. Добавление ингредиентов в конструктор"):
            logger.info("Шаг 4: Добавление ингредиентов")
            design_page.wait_for_element_visible(first_bun)
            logger.debug("Ингредиенты доступны")
            
            if design_page.is_firefox():
                logger.debug("Использую JS метод для Firefox")
                design_page.add_ingredient_with_js(first_bun)
                design_page.add_ingredient_with_js(first_sauce)
            else:
                logger.debug("Использую drag-and-drop для Chrome")
                design_page.drag_ingredient_to_constructor(first_bun)
                design_page.drag_ingredient_to_constructor(first_sauce)
            logger.info("Ингредиенты добавлены в конструктор")
        
        # 5. Оформление заказа
        with allure.step("5. Оформление заказа"):
            logger.info("Шаг 5: Оформление заказа")
            if design_page.is_firefox():
                logger.debug("Клик через JS для Firefox")
                design_page.click_with_js(order_button)
            else:
                logger.debug("Обычный клик для Chrome")
                design_page.click(order_button)
            
            logger.debug("Ожидание номера заказа")
            design_page.wait_for_element_visible(order_number, timeout=20)
            logger.info("✅ Заказ создан успешно")
        
        # 6. Проверка счетчика
        with allure.step("6. Проверка обновленного счетчика"):
            logger.info("Шаг 6: Проверка обновленного счетчика")
            design_page.open_url(ORDERS_URL)
            design_page.wait_for_page_loaded()
            
            final_counter = design_page.wait_for_element_visible(all_finish_orders)
            final_count = int(final_counter.text)
            logger.info(f"Конечный счетчик заказов: {final_count}")
        
        # 7. Проверка результата
        with allure.step("7. Проверка увеличения счетчика"):
            logger.info(f"Проверка: было {initial_count}, стало {final_count}")
            
            if final_count == initial_count + 1:
                logger.info("✅ Счетчик увеличился на 1 - тест пройден")
            else:
                logger.error(f"❌ Ошибка: счетчик {initial_count} → {final_count}, ожидалось +1")
            
            assert final_count == initial_count + 1, \
                f"Счетчик не увеличился на 1. Было: {initial_count}, стало: {final_count}"

    
    @allure.title("Счётчик за сегодня увеличивается после создания заказа")
    def test_today_counter_increases(self, driver, login_page):
        logger.info("Тест: Счетчик за сегодня увеличивается после создания заказа")
        
        design_page = DesignPage(driver)
        
        # 1. Логин
        with allure.step("1. Авторизация пользователя"):
            logger.info("Шаг 1: Авторизация")
            login_page.login_with_new_user()
            design_page.wait_for_element_visible(title_design_burger)
            logger.debug("Пользователь авторизован")
        
        # 2. Начальный счетчик за сегодня
        with allure.step("2. Получение начального значения счетчика за сегодня"):
            logger.info("Шаг 2: Получение начального счетчика за сегодня")
            design_page.open_url(ORDERS_URL)
            today_counter_before = design_page.wait_for_element_visible(all_finish_today_orders)
            count_before = int(today_counter_before.text)
            logger.info(f"Начальный счетчик за сегодня: {count_before}")
        
        # 3. Переход на главную
        with allure.step("3. Переход на главную страницу"):
            logger.info("Шаг 3: Переход на главную")
            design_page.open_url(HOME_URL)
            design_page.wait_for_element_visible(title_design_burger)
            logger.debug("Главная страница загружена")
        
        # 4. Добавление ингредиентов
        with allure.step("4. Добавление ингредиентов"):
            logger.info("Шаг 4: Добавление ингредиентов")
            if design_page.is_firefox():
                logger.debug("Firefox: добавление через JS")
                design_page.add_ingredient_with_js(first_bun)
                design_page.add_ingredient_with_js(first_sauce)
            else:
                logger.debug("Chrome: добавление через drag-and-drop")
                design_page.drag_ingredient_to_constructor(first_bun)
                design_page.drag_ingredient_to_constructor(first_sauce)
            logger.info("Ингредиенты добавлены")
        
        # 5. Оформление заказа
        with allure.step("5. Оформление заказа"):
            logger.info("Шаг 5: Оформление заказа")
            if design_page.is_firefox():
                design_page.click_with_js(order_button)
            else:
                design_page.click(order_button)
            
            design_page.wait_for_element_visible(order_number)
            logger.info("✅ Заказ создан")
        
        # 6. Проверка счетчика за сегодня
        with allure.step("6. Проверка обновленного счетчика за сегодня"):
            logger.info("Шаг 6: Проверка счетчика за сегодня")
            design_page.open_url(ORDERS_URL)
            today_counter_after = design_page.wait_for_element_visible(all_finish_today_orders)
            count_after = int(today_counter_after.text)
            logger.info(f"Конечный счетчик за сегодня: {count_after}")
        
        # 7. Проверка результата
        with allure.step("7. Проверка увеличения счетчика за сегодня"):
            logger.info(f"Проверка: было {count_before}, стало {count_after}")
            
            if count_after == count_before + 1:
                logger.info("✅ Счетчик за сегодня увеличился на 1")
            else:
                logger.error(f"❌ Ошибка: счетчик за сегодня {count_before} → {count_after}")
            
            assert count_after == count_before + 1, \
                f"Счетчик за сегодня не увеличился на 1. Было: {count_before}, стало: {count_after}"
    
    @allure.title("Заказ появляется в 'В работе' с ведущим нулём")
    def test_order_in_work_with_base_page_methods(self, driver, login_page):
        logger.info("Тест: Заказ появляется в 'В работе' с ведущим нулём")
        
        design_page = DesignPage(driver)
        order_page = OrdersPage(driver)
        
        # 1. Логин
        with allure.step("1. Авторизация"):
            logger.info("Шаг 1: Авторизация")
            login_page.login_with_new_user()
            design_page.wait_for_element_visible(title_design_burger)
            logger.debug("Пользователь авторизован")
        
        # 2. Создание заказа
        with allure.step("2. Создание заказа"):
            logger.info("Шаг 2: Создание заказа")
            design_page.open_url(HOME_URL)
            design_page.wait_for_element_visible(title_design_burger)
            logger.debug("Главная страница загружена")
            
            if design_page.is_firefox():
                logger.debug("Firefox: добавление ингредиентов")
                design_page.add_ingredient_with_js(first_bun)
                design_page.add_ingredient_with_js(first_sauce)
            else:
                logger.debug("Chrome: добавление ингредиентов")
                design_page.drag_ingredient_to_constructor(first_bun)
                design_page.drag_ingredient_to_constructor(first_sauce)
            logger.info("Ингредиенты добавлены")
            
            if design_page.is_firefox():
                logger.debug("Firefox: оформление через JS")
                design_page.click_with_js(order_button)
            else:
                logger.debug("Chrome: обычное оформление")
                design_page.click(order_button)

            logger.info("Ожидание реального номера заказа")
            modal_order_number = design_page.wait_for_real_order_number()
            expected_order_number = f"0{modal_order_number}"
            logger.info(f"Создан заказ: {modal_order_number}, ожидаем в UI: {expected_order_number}")
        
        # 3. Проверка в разделе "В работе"
        with allure.step("3. Проверка в 'В работе'"):
            logger.info("Шаг 3: Проверка в разделе 'В работе'")
            order_page.open_url(ORDERS_URL)
            order_page.wait_for_page_loaded()
            logger.debug("Страница заказов загружена")
            
            logger.info(f"Ожидание заказа {expected_order_number} в разделе 'В работе'")
            found_element = order_page.wait_for_order_in_work_section(expected_order_number)
            logger.info(f"✅ Заказ найден: {found_element.text}")
            
            assert found_element.text == expected_order_number, \
                f"Найденный заказ имеет неправильный номер: {found_element.text}"
            logger.info("✅ Номер заказа совпадает с ожидаемым")