from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
import time
from urls import *

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator):
        return self.driver.find_element(*locator)
    
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    def wait_for_element_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    
    def execute_js_scroll_into_view(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    def get_text(self, locator, timeout=10):
        element = self.wait_for_element_visible(locator, timeout)
        return element.text.strip()
    
    def click(self, locator, timeout=10):
        element = self.wait_for_element_clickable(locator, timeout)
        element.click()
        return element

    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_for_element_visible(source_locator)
        target = self.wait_for_element_visible(target_locator)
        
        actions = ActionChains(self.driver)
        actions.drag_and_drop(source, target).perform()
        
        time.sleep(1)
        return source, target
    
    def is_element_visible(self, locator, timeout=3):
        from selenium.common.exceptions import TimeoutException
        try:
            self.wait_for_element_visible(locator, timeout)
            return True
        except TimeoutException:
            return False
        
    def fill_field(self, locator, text, timeout=10):
        element = self.wait_for_element_clickable(locator, timeout)
        element.click()
        element.send_keys(str(text))
        return element
    
    def open_url(self, url):
        self.driver.get(url)
        return self
    
    def wait_for_page_loaded(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script('return document.readyState') == 'complete'
        )

    def get_current_url(self):
        return self.driver.current_url
    
    def execute_script(self, script, *args):
        """Выполнить JavaScript скрипт"""
        return self.driver.execute_script(script, *args)
    
    def is_firefox(self):
        return "firefox" in self.driver.name.lower()
    
    def wait_for_element_invisible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def wait_for_no_element(self, locator, timeout=5):
        return self.wait_for_element_invisible(locator, timeout)
    
    def click_with_js(self, locator, timeout=10):
        element = self.wait_for_element_visible(locator, timeout)
        self.driver.execute_script("arguments[0].click();", element)
        return element
    
    def wait_for_condition(self, condition_func, timeout=10, message="", poll_frequency=0.5):
        return WebDriverWait(
            self.driver, 
            timeout, 
            poll_frequency=poll_frequency
        ).until(condition_func, message=message)
    
    def wait_for_text_not_equal(self, locator, text_to_check, timeout=10):
        def condition(driver):
            element = self.find_element(locator)
            return element.text != text_to_check and element.text.strip() != ""
        
        return self.wait_for_condition(
            condition, 
            timeout=timeout,
            message=f"Текст элемента остался '{text_to_check}'"
        )
    
    def wait_for_text_equals(self, locator, expected_text, timeout=10):
        def condition(driver):
            element = self.find_element(locator)
            return element.text == expected_text
        
        return self.wait_for_condition(
            condition,
            timeout=timeout,
            message=f"Текст элемента не стал '{expected_text}'"
        )
    
    def wait_for_element_with_text(self, locator, expected_text, timeout=10):
        def condition(driver):
            elements = self.find_elements(locator)
            for element in elements:
                if element.text == expected_text:
                    return element
            return False
        
        return self.wait_for_condition(
            condition,
            timeout=timeout,
            message=f"Элемент с текстом '{expected_text}' не найден"
        )
    
    def wait_for_any_element_with_text_in_list(self, locator, timeout=10):
        def condition(driver):
            elements = self.find_elements(locator)
            for element in elements:
                if element.text.strip():
                    return elements
            return False
        
        return self.wait_for_condition(
            condition,
            timeout=timeout,
            message=f"Элементы по локатору {locator} не содержат текста"
        )