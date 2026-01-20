import logging
from pages.base_page import BasePage
import time
from locators.orders_page_locators import *
from locators.design_page_locators import *
from urls import *

# Создаем логгер для модуля OrdersPage
logger = logging.getLogger(__name__)

class OrdersPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        logger.debug(f"OrdersPage инициализирован")
    
    def open_order_page(self):
        logger.info("Открытие страницы заказов")
        self.open_url(ORDERS_URL)
        self.wait_for_element_visible(title_list_orders, 15)
        logger.debug("Страница заказов загружена")
        return self
    
    def get_total_orders_count(self):
        """Получает общее количество выполненных заказов за всё время"""
        logger.debug("Получение общего количества заказов")
        text = self.get_text(all_finish_orders)
        count = int(text) if text else 0
        logger.debug(f"Общее количество заказов: {count}")
        return count
    
    def get_today_orders_count(self):
        logger.debug("Получение количества заказов за сегодня")
        text = self.get_text(all_finish_today_orders)
        count = int(text) if text else 0
        logger.debug(f"Заказов за сегодня: {count}")
        return count
    
    def get_in_work_orders(self):
        logger.debug("Получение заказов в работе")
        try:
            elements = self.find_elements(in_work_order)
            orders = [elem.text.strip() for elem in elements]
            logger.debug(f"Найдено заказов в работе: {len(orders)} - {orders}")
            return orders
        except Exception as e:
            logger.warning(f"Ошибка при получении заказов в работе: {e}")
            return []
    
    def wait_for_order_in_work_section(self, expected_order_number, timeout=30):
        logger.info(f"Ожидание заказа {expected_order_number} в разделе 'В работе'")
        start_time = time.time()
        attempt = 0
        
        while time.time() - start_time < timeout:
            attempt += 1
            
            # Если все заказы готовы - обновляем страницу
            if self.is_element_visible(all_orders_done, timeout=1):
                logger.debug("Обнаружено 'все заказы готовы', обновляем страницу")
                self.open_url(self.driver.current_url)
                self.wait_for_page_loaded()
                continue
            
            # Пытаемся найти заказ
            try:
                element = self.wait_for_element_with_text(
                    in_work_order,
                    expected_order_number,
                    timeout=2
                )
                if element:
                    logger.info(f"✅ Заказ {expected_order_number} найден на попытке {attempt}")
                    return element
            except:
                logger.debug(f"Попытка {attempt}: заказ не найден")
                pass
            
            # Короткая пауза
            time.sleep(1)
        
        logger.error(f"❌ Заказ {expected_order_number} не найден за {timeout} секунд")
        raise TimeoutError(
            f"Заказ {expected_order_number} не появился в разделе 'В работе'"
        )
    
    def wait_for_any_order_in_work(self, timeout=10):
        logger.info(f"Ожидание любого заказа в разделе 'В работе' (таймаут: {timeout} сек)")
        try:
            result = self.wait_for_any_element_with_text_in_list(
                in_work_order,
                timeout=timeout
            )
            logger.debug(f"Найдены заказы в работе: {len(result)} шт")
            return result
        except Exception as e:
            logger.warning(f"Не удалось найти заказы в работе: {e}")
            raise