from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.registr_page_locators import *
from urls import *

class RegistrPage(BasePage):
    """Page Object для страницы регистрации"""
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def open_registr_url(self):
        """Открывает страницу регистрации"""
        self.open_url(REGISTER_URL)
        return self
    
    def register_user(self, name, email, password):
        """Регистрирует нового пользователя"""
        self.fill_field(input_name_registr, name)
        self.fill_field(input_email_registr, email)
        self.fill_field(input_password_registr, password)
        self.click(button_registr)
        return self
