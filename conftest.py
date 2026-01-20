import pytest
import urls
import allure
import logging
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.chrome.options import Options as ChromeOptions
from pages.login_page import LoginPage
from pages.order_page import OrdersPage

# Настройка логгирования для всего проекта
def pytest_configure(config):
    """Настройка логирования при старте pytest"""
    
    # Базовые настройки логгирования
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )
    
    # Уменьшаем уровень логирования для внешних библиотек
    logging.getLogger('urllib3').setLevel(logging.WARNING)
    logging.getLogger('selenium').setLevel(logging.WARNING)
    logging.getLogger('faker').setLevel(logging.WARNING)
    
    # Можно добавить файловый логгер для отладки (опционально)
    file_handler = logging.FileHandler('test_run.log', mode='w')
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_formatter)
    logging.getLogger().addHandler(file_handler)
    
    # Логирование старта тестовой сессии
    logger = logging.getLogger(__name__)
    logger.info("=" * 50)
    logger.info("НАЧАЛО ТЕСТОВОЙ СЕССИИ")
    logger.info("=" * 50)

def pytest_sessionfinish(session, exitstatus):
    """Логирование завершения тестовой сессии"""
    logger = logging.getLogger(__name__)
    logger.info("=" * 50)
    logger.info(f"ЗАВЕРШЕНИЕ ТЕСТОВОЙ СЕССИИ. Статус: {exitstatus}")
    logger.info("=" * 50)

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    """Фикстура драйвера с поддержкой нескольких браузеров"""
    logger = logging.getLogger(__name__)
    
    browser = request.param
    logger.info(f"Инициализация драйвера для браузера: {browser}")
    
    if browser == "firefox":
        firefox_options = Options()
        firefox_options.set_preference("browser.privatebrowsing.autostart", True)
        driver = webdriver.Firefox(options=firefox_options)
    elif browser == "chrome":
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--incognito")
        driver = webdriver.Chrome(options=chrome_options)
    else:
        error_msg = f"Неподдерживаемый браузер: {browser}"
        logger.error(error_msg)
        raise ValueError(error_msg)

    logger.info(f"Открытие URL: {urls.HOME_URL}")
    driver.get(urls.HOME_URL)

    yield driver
    
    logger.info(f"Закрытие браузера: {browser}")
    driver.quit()

@pytest.fixture
def prepared_test_environment(mocker, driver):
    logger = logging.getLogger(__name__)
    
    with allure.step("Подготовка тестовой среды"):
        logger.info("Начало подготовки тестовой среды")
        
        # Авторизация
        login_page = LoginPage(driver)
        user_data = login_page.login_with_new_user()
        logger.info(f"Авторизация пользователя: {user_data['email']}")
        
        # Открытие страницы заказов
        orders_page = OrdersPage(driver)
        orders_page.open_order_page()
        logger.info("Открыта страница заказов")
        
        allure.attach(
            f"Пользователь: {user_data['email']}",
            name="User Info"
        )
        
        logger.info("Подготовка тестовой среды завершена")
        
        return {
            'driver': driver,
            'orders_page': orders_page,
            'access_token': user_data['access_token'],
            'mocker': mocker,
            'user_data': user_data
        }

# Опционально: фикстура для логгера теста
@pytest.fixture
def test_logger(request):
    """Возвращает логгер с именем теста"""
    logger = logging.getLogger(request.node.name)
    return logger

# Опционально: хук для логирования начала/окончания теста
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_setup(item):
    """Логирование начала теста"""
    logger = logging.getLogger(item.name)
    logger.info("=" * 30)
    logger.info(f"НАЧАЛО ТЕСТА: {item.name}")
    yield

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_teardown(item, nextitem):
    """Логирование окончания теста"""
    yield
    logger = logging.getLogger(item.name)
    logger.info(f"ОКОНЧАНИЕ ТЕСТА: {item.name}")
    logger.info("=" * 30)

@pytest.fixture
def login_page(driver):
    """Фикстура для создания объекта LoginPage"""
    return LoginPage(driver)

@pytest.fixture
def registr_page(driver):
    """Фикстура для создания объекта RegistrPage"""
    from pages.registration_page import RegistrPage
    return RegistrPage(driver)