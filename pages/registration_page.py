import logging
from pages.base_page import BasePage
from locators.registr_page_locators import *
from urls import *

logger = logging.getLogger(__name__)

class RegistrPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        logger.debug(f"RegistrPage инициализирован")
    
    def open_registr_url(self):
        """Открывает страницу регистрации"""
        logger.info("Открытие страницы регистрации")
        self.open_url(REGISTER_URL)
        logger.debug("Страница регистрации загружена")
        return self
    
    def register_user(self, name, email, password):
        """Регистрирует нового пользователя"""
        logger.info(f"Регистрация пользователя: {name} ({email})")
        
        logger.debug(f"Заполнение имени: {name}")
        self.fill_field(input_name_registr, name)
        
        logger.debug(f"Заполнение email: {email}")
        self.fill_field(input_email_registr, email)
        
        logger.debug("Заполнение пароля")
        self.fill_field(input_password_registr, password)
        
        logger.info("Нажатие кнопки регистрации")
        self.click(button_registr)
        
        logger.info(f"✅ Регистрация отправлена для: {email}")
        return self