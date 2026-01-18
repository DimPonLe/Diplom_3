import logging
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.design_page_locators import *
from locators.login_page_locators import *
from locators.orders_page_locators import *
from urls import *
import time
from helpers.register_user import register_user

# Создаем логгер для модуля LoginPage
logger = logging.getLogger(__name__)

class LoginPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        logger.debug(f"LoginPage инициализирован для драйвера: {driver.name}")
    
    def login(self, email, password):
        logger.info(f"Начало логина для пользователя: {email}")
        self.open_url(LOGIN_URL)
        
        # Просто ждём дольше для Firefox
        logger.debug("Короткая пауза для стабилизации страницы")
        time.sleep(2 if "firefox" in self.driver.name.lower() else 1)
        
        # Используем базовые методы с увеличенными таймаутами
        timeout = 20 if "firefox" in self.driver.name.lower() else 10
        logger.debug(f"Браузер: {'Firefox' if 'firefox' in self.driver.name.lower() else 'Chrome'}, timeout: {timeout}")
        
        # Email
        logger.debug("Заполнение поля email")
        email_elem = self.wait_for_element_visible(input_email_login, timeout)
        email_elem.click()
        email_elem.clear()
        email_elem.send_keys(email)
        
        # Password
        logger.debug("Заполнение поля password")
        password_elem = self.wait_for_element_visible(input_password_login, timeout)
        password_elem.click()
        password_elem.clear()
        password_elem.send_keys(password)
        
        # Button
        logger.info("Нажатие кнопки входа")
        button_elem = self.wait_for_element_visible(button_login, timeout)
        button_elem.click()
        
        # Ожидание успешного входа
        logger.debug("Ожидание успешного входа и загрузки главной страницы")
        self.wait_for_element_visible(title_design_burger, timeout)
        
        logger.info(f"✅ Логин успешен для пользователя: {email}")
        return self
    
    def login_with_new_user(self):
        logger.info("Регистрация и логин нового пользователя")
        
        # Регистрируем пользователя
        logger.debug("Вызов register_user() для создания нового пользователя")
        user_data = register_user()
        logger.info(f"Зарегистрирован пользователь: {user_data['email']}")
        
        # Логинимся с этими данными
        logger.debug(f"Логин с email: {user_data['email']}")
        self.login(user_data['email'], user_data['password'])
        
        logger.info(f"✅ Новый пользователь успешно залогинен: {user_data['email']}")
        return user_data