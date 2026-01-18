import logging
from pages.base_page import BasePage
from locators.design_page_locators import *
from locators.base_page_locators import *
import allure
from urls import *

# Создаем логгер для модуля DesignPage
logger = logging.getLogger(__name__)

class DesignPage(BasePage):
    """Page Object для страницы конструктора бургеров"""
    
    def __init__(self, driver):
        super().__init__(driver)
        logger.debug(f"DesignPage инициализирован")
    
    def wait_for_ingredient_details(self, timeout=10):
        logger.debug(f"Ожидание деталей ингредиента, timeout={timeout}")
        self.wait_for_element_visible(title_info_window, timeout)
        return self
    
    def is_info_window_visible(self, timeout=3):
        visible = self.is_element_visible(window_info, timeout)
        logger.debug(f"Окно информации видимо: {visible}")
        return visible
    
    def close_ingredient_window(self):
        logger.info("Закрытие окна информации об ингредиенте")
        self.wait_for_element_clickable(close_button, timeout=10)
        self.click(close_button)
        return self
    
    def is_info_window_not_visible(self, timeout=3):
        not_visible = not self.is_element_visible(window_info, timeout)
        logger.debug(f"Окно информации не видимо: {not_visible}")
        return not_visible
    
    def drag_ingredient_to_constructor(self, drag_locator):
        logger.info(f"Перетаскивание ингредиента {drag_locator} в конструктор")
        self.drag_and_drop(drag_locator, area_constructor)
        return self
    
    def add_ingredient_with_js(self, drag_locator):
        logger.info(f"Добавление ингредиента {drag_locator} через JS")
        source = self.wait_for_element_visible(drag_locator)
        target = self.wait_for_element_visible(area_constructor)
        
        js_script = """
        var dataTransfer = new DataTransfer();
        var source = arguments[0];
        var target = arguments[1];
        
        var dragStartEvent = new DragEvent('dragstart', {
            dataTransfer: dataTransfer,
            bubbles: true
        });
        source.dispatchEvent(dragStartEvent);
        
        var dragOverEvent = new DragEvent('dragover', {
            dataTransfer: dataTransfer,
            bubbles: true
        });
        target.dispatchEvent(dragOverEvent);
        
        var dropEvent = new DragEvent('drop', {
            dataTransfer: dataTransfer,
            bubbles: true
        });
        target.dispatchEvent(dropEvent);
        
        var dragEndEvent = new DragEvent('dragend', {
            dataTransfer: dataTransfer,
            bubbles: true
        });
        source.dispatchEvent(dragEndEvent);
        """
        self.execute_script(js_script, source, target)
        return self
    
    def get_counter_value(self, counter_locator):
        try:
            counter_text = self.get_text(counter_locator, timeout=2)
            value = int(counter_text) if counter_text else 0
            logger.debug(f"Получено значение счетчика {counter_locator}: {value}")
            return value
        except:
            logger.warning(f"Не удалось получить значение счетчика {counter_locator}")
            return 0
        
    def wait_for_modal_to_close(self, timeout=5):
        logger.debug(f"Ожидание закрытия модального окна, timeout={timeout}")
        self.wait_for_element_invisible(modal_overlay, timeout)
        return self
    
    def is_modal_visible(self, timeout=2):
        visible = self.is_element_visible(modal_overlay, timeout)
        logger.debug(f"Модальное окно видимо: {visible}")
        return visible
    
    def wait_for_element_clickable_no_overlay(self, locator, timeout=10):
        logger.debug(f"Ожидание кликабельности элемента {locator} без оверлея")
        self.wait_for_modal_to_close(timeout=3)
        element = self.wait_for_element_clickable(locator, timeout)
        self.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element
    
    def wait_for_real_order_number(self, timeout=30):
        logger.info("Ожидание реального номера заказа (не 9999)")
        self.wait_for_text_not_equal(
            order_number, 
            "9999", 
            timeout=timeout
        )
        number = self.get_text(order_number)
        logger.info(f"Получен реальный номер заказа: {number}")
        return number