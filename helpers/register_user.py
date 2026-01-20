import requests
from faker import Faker
import logging
from urls import *

fake = Faker()

logger = logging.getLogger(__name__)

def register_user(max_attempts=5):

    for attempt in range(1, max_attempts + 1):
        registration_data = {
            'name': fake.first_name()[:10],
            'email': f"{fake.user_name()[:7]}@ya.ru",
            'password': fake.password(length=10, special_chars=False, digits=False)
        }
        
        logger.info(f"Попытка {attempt}: Регистрация {registration_data['email']}")
        
        try:
            register_response = requests.post(REGISTER_ENDPOINT, json=registration_data, timeout=10)
            
            if register_response.status_code == 200:
                response_data = register_response.json()
                access_token = response_data.get("accessToken")
                
                if not access_token:
                    logger.error("Access Token отсутствует в ответе!")
                    raise ValueError("Access Token отсутствует в ответе!")
                
                logger.info(f"Успешная регистрация: {registration_data['email']}")
                
                return {
                    'email': registration_data['email'],
                    'password': registration_data['password'],
                    'name': registration_data['name'],
                    'access_token': access_token
                }
            
            elif register_response.status_code == 403:
                logger.warning(f"Пользователь {registration_data['email']} уже существует")
                continue  # Переходим к следующей попытке
            
            else:
                logger.warning(f"Ошибка регистрации: {register_response.status_code}")
                logger.debug(f"Ответ сервера: {register_response.text[:100]}...")
                continue
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Ошибка соединения: {e}")
            continue
    
    # Если все попытки исчерпаны
    error_msg = f"Не удалось зарегистрировать пользователя после {max_attempts} попыток"
    logger.error(error_msg)
    raise Exception(error_msg)