from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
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
    
    ####
    
    def wait_for_page_loaded(self, timeout=10):
        """Ожидание полной загрузки страницы"""
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script('return document.readyState') == 'complete'
        )