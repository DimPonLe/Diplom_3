from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.design_page_locators import *
from locators.login_page_locators import *
from urls import *
import time
from helpers.register_user import register_user

class LoginPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def login(self, email, password):
        self.open_url(LOGIN_URL)
        
        # Просто ждём дольше для Firefox

        time.sleep(2 if "firefox" in self.driver.name.lower() else 1)
        
        # Используем базовые методы с увеличенными таймаутами
        timeout = 20 if "firefox" in self.driver.name.lower() else 10
        
        # Email
        email_elem = self.wait_for_element_visible(input_email_login, timeout)
        email_elem.click()
        email_elem.clear()
        email_elem.send_keys(email)
        
        # Password
        password_elem = self.wait_for_element_visible(input_password_login, timeout)
        password_elem.click()
        password_elem.clear()
        password_elem.send_keys(password)
        
        # Button
        button_elem = self.wait_for_element_visible(button_login, timeout)
        button_elem.click()
        
        # Ожидание успешного входа
        self.wait_for_element_visible(title_design_burger, timeout)
        return self
    
    def login_with_new_user(self):
        # Регистрируем пользователя
        user_data = register_user()
        
        # Логинимся с этими данными
        self.login(user_data['email'], user_data['password'])
        
        return user_data