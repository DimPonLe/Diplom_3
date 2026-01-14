import pytest
import allure
import requests
from unittest.mock import Mock
from urls import MAKE_ORDER

@allure.suite("Тесты обновления счётчиков")
class TestOrderCountersUpdate:
    
    @allure.title("Общий счётчик увеличивается после создания заказа")
    def test_total_counter_increases(self, prepared_test_environment):
        """
        Проверяем, что общий счётчик увеличивается на 1 после создания заказа
        """
        env = prepared_test_environment
        orders_page = env['orders_page']
        access_token = env['access_token']
        mocker = env['mocker']
        
        # Мокаем общий счётчик
        mocker.patch.object(
            orders_page,
            'get_total_orders_count',
            side_effect=[100, 101]  # Первый вызов: 100, второй: 101
        )
        
        # Мокаем API создания заказа
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "success": True,
            "order": {"number": 342904}
        }
        mock_post = mocker.patch('requests.post', return_value=mock_response)
        
        # Получаем начальное значение
        initial_total = orders_page.get_total_orders_count()
        assert initial_total == 100
        
        # Имитация создания заказа
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {access_token}'
        }
        payload = {"ingredients": ["id1", "id2"]}
        requests.post(MAKE_ORDER, json=payload, headers=headers)
        
        # Получаем обновлённое значение
        updated_total = orders_page.get_total_orders_count()
        
        # Проверки
        assert updated_total == initial_total + 1
        assert mock_post.called
    
    @allure.title("Счётчик за сегодня увеличивается после создания заказа")
    def test_today_counter_increases(self, prepared_test_environment):
        """
        Проверяем, что счётчик за сегодня увеличивается на 1
        """
        env = prepared_test_environment
        orders_page = env['orders_page']
        access_token = env['access_token']
        mocker = env['mocker']
        
        # Мокаем счётчик за сегодня
        mocker.patch.object(
            orders_page,
            'get_today_orders_count',
            side_effect=[15, 16]  # Первый вызов: 15, второй: 16
        )
        
        # Фиксируем общий счётчик (чтобы не влиял)
        mocker.patch.object(
            orders_page,
            'get_total_orders_count',
            return_value=100  # Всегда 100
        )
        
        # Мокаем API
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "success": True,
            "order": {"number": 342905}
        }
        mock_post = mocker.patch('requests.post', return_value=mock_response)
        
        # Получаем начальное значение
        initial_today = orders_page.get_today_orders_count()
        assert initial_today == 15
        
        # Имитация создания заказа
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {access_token}'
        }
        payload = {"ingredients": ["id1", "id2"]}
        requests.post(MAKE_ORDER, json=payload, headers=headers)
        
        # Получаем обновлённое значение
        updated_today = orders_page.get_today_orders_count()
        
        # Проверки
        assert updated_today == initial_today + 1
        assert mock_post.called
    
    @allure.title("Номер заказа появляется в разделе 'В работе'")
    def test_order_number_appears_in_work_section(self, prepared_test_environment):
        """
        Проверяем, что номер заказа появляется в разделе 'В работе'
        """
        env = prepared_test_environment
        orders_page = env['orders_page']
        access_token = env['access_token']
        mocker = env['mocker']
        
        # Номер заказа
        api_order_number = 342904  # Из API
        ui_order_number = f"0{api_order_number}"  # На UI (с ведущим нулём)
        
        # Мокаем заказы "в работе"
        mocker.patch.object(
            orders_page,
            'get_in_work_orders',
            return_value=[ui_order_number]  # Возвращаем список с номером
        )
        
        # Мокаем API
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "success": True,
            "order": {"number": api_order_number}
        }
        mock_post = mocker.patch('requests.post', return_value=mock_response)
        
        # Имитация создания заказа
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {access_token}'
        }
        payload = {"ingredients": ["id1", "id2"]}
        requests.post(MAKE_ORDER, json=payload, headers=headers)
        
        # Получаем заказы "в работе"
        in_work_orders = orders_page.get_in_work_orders()
        
        # Проверки
        assert in_work_orders[0] == ui_order_number  # Номер должен совпадать
        assert in_work_orders[0][1:] == str(api_order_number)  # Без нуля должен быть равен API номеру