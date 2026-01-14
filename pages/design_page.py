from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.design_page_locators import *
from locators.base_page_locators import *
from locators.login_page_locators import *
import allure
from urls import *
import time
from selenium.webdriver.support.ui import WebDriverWait

class DesignPage(BasePage):
    """Page Object для страницы конструктора бургеров"""
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def navigate_to_login_and_back_to_design(self):
        """Перейти со страницы логина на конструктор"""
        self.driver.get(LOGIN_URL)
        time.sleep(3)
        self.click(designer_button)
        time.sleep(1)
        return self
    
    def navigate_to_login_and_back_to_order(self):
        """Перейти со страницы логина на страницу заказов"""
        self.driver.get(LOGIN_URL)
        time.sleep(3)
        self.click(list_order_button)
        time.sleep(1)
        return self
    
    def get_current_url(self):
        """Получить текущий URL"""
        return self.driver.current_url
    
    def wait_for_ingredient_details(self, timeout=10):
        self.wait_for_element_visible(title_info_window, timeout)
        return self

    def click_ingredient_by_index(self, category_index, ingredient_index=1):
        locator = [By.XPATH, f"//ul[{category_index}]/a[{ingredient_index}]/p[contains(@class, 'BurgerIngredient_ingredient__text')]"]
        self.click(locator)
        self.wait_for_ingredient_details()
        return self
    
    def is_info_window_visible(self, timeout=3):
        return self.is_element_visible(window_info, timeout)
    
    def close_ingredient_window(self):
        """Закрыть окно деталей ингредиента крестиком"""
        self.wait_for_element_clickable(close_button, timeout=10)
        self.click(close_button)
        return self
    
    def is_info_window_not_visible(self, timeout=3):
        """Проверить, что окно с деталями не видно"""
        return not self.is_element_visible(window_info, timeout)
    
    def drag_ingredient_to_constructor(self, category_index):

        source_locator = [By.XPATH, f"//ul[{category_index}]/a[1]"]
        self.drag_and_drop(source_locator, area_constructor)
        return self
    
    def add_ingredient_with_js(self, category_index):
        """
        Альтернатива drag&drop через JavaScript (работает везде)
        """
        # Находим элемент для перетаскивания
        source = self.wait_for_element_visible([By.XPATH, f"//ul[{category_index}]/a[1]"])
        target = self.wait_for_element_visible(area_constructor)
        
        # JavaScript для симуляции drag&drop
        js_script = """
        var dataTransfer = new DataTransfer();
        var source = arguments[0];
        var target = arguments[1];
        
        // Симулируем начало перетаскивания
        var dragStartEvent = new DragEvent('dragstart', {
            dataTransfer: dataTransfer,
            bubbles: true
        });
        source.dispatchEvent(dragStartEvent);
        
        // Симулируем перетаскивание над целью
        var dragOverEvent = new DragEvent('dragover', {
            dataTransfer: dataTransfer,
            bubbles: true
        });
        target.dispatchEvent(dragOverEvent);
        
        // Симулируем отпускание
        var dropEvent = new DragEvent('drop', {
            dataTransfer: dataTransfer,
            bubbles: true
        });
        target.dispatchEvent(dropEvent);
        
        // Симулируем конец перетаскивания
        var dragEndEvent = new DragEvent('dragend', {
            dataTransfer: dataTransfer,
            bubbles: true
        });
        source.dispatchEvent(dragEndEvent);
        """
        
        self.driver.execute_script(js_script, source, target)
        time.sleep(1)
        return self
    
    def get_counter_value_by_category(self, category_index):
            """
            Получить значение счетчика по категории
            
            Args:
                category_index: 1 - булки, 2 - соусы, 3 - начинки
            """
            counter_locators = {
                1: first_bun_counter,
                2: first_sauce_counter,
                3: first_topping_counter
            }
            
            try:
                counter_text = self.get_text(counter_locators[category_index], timeout=2)
                return int(counter_text) if counter_text else 0
            except:
                return 0
    
    def add_ingredient_and_check_counter(self, category_index):

        # Получаем начальное значение счетчика
        initial_counter = self.get_counter_value_by_category(category_index)
        print(f"Начальное значение счетчика: {initial_counter}")
        
        # Добавляем ингредиент
        if "firefox" in self.driver.name.lower():
            self.add_ingredient_with_js(category_index)
        else:
            self.drag_ingredient_to_constructor(category_index)
        
        time.sleep(1)  # Ждем обновления счетчика
        
        # Получаем конечное значение
        final_counter = self.get_counter_value_by_category(category_index)
        print(f"Конечное значение счетчика: {final_counter}")
        
        # Проверяем увеличение
        expected_increase = 2 if category_index == 1 else 1  # Булки +2, остальные +1
        
        if final_counter == initial_counter + expected_increase:
            print(f"✓ Счетчик увеличился правильно: +{expected_increase}")
        else:
            print(f"✗ Счетчик изменился некорректно. Ожидалось: {initial_counter + expected_increase}, Получено: {final_counter}")
        
        return final_counter