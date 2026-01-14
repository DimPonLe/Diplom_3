import pytest
import urls
import allure
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.chrome.options import Options as ChromeOptions
from pages.login_page import LoginPage
from pages.order_page import OrdersPage

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    """Фикстура драйвера с поддержкой нескольких браузеров"""
    if request.param == "firefox":
        firefox_options = Options()
        firefox_options.set_preference("browser.privatebrowsing.autostart", True)
        driver = webdriver.Firefox(options=firefox_options)
    elif request.param == "chrome":
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--incognito")
        driver = webdriver.Chrome(options=chrome_options)
    else:
        raise ValueError(f"Unsupported browser: {request.param}")

    driver.get(urls.HOME_URL)

    yield driver
    driver.quit()

@pytest.fixture
def prepared_test_environment(mocker, driver):
    with allure.step("Подготовка тестовой среды"):
        # Авторизация
        login_page = LoginPage(driver)
        user_data = login_page.login_with_new_user()
        
        # Открытие страницы заказов
        orders_page = OrdersPage(driver)
        orders_page.open_order_page()
        
        allure.attach(
            f"Пользователь: {user_data['email']}",
            name="User Info"
        )
        
        return {
            'driver': driver,
            'orders_page': orders_page,
            'access_token': user_data['access_token'],
            'mocker': mocker,
            'user_data': user_data
        }