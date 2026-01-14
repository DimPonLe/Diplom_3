from pages.base_page import BasePage
from locators.orders_page_locators import *
from locators.design_page_locators import *
from urls import *

class OrdersPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def open_order_page(self):
        self.open_url(ORDERS_URL)
        self.wait_for_element_visible(title_list_orders, 15)
        return self
    
    def get_total_orders_count(self):
        """Получает общее количество выполненных заказов за всё время"""
        text = self.get_text(all_finish_orders) 
    
    def get_today_orders_count(self):
        """Получает количество выполненных заказов за сегодня"""
        text = self.get_text(all_finish_today_orders)
        return int(text)
    
    def get_in_work_orders(self):
        """
        Получает номера заказов из раздела 'В работе'
        Возвращает список строк
        """
        try:
            elements = self.find_elements(in_work_order)
            return [elem.text.strip() for elem in elements]
        except:
            return []
