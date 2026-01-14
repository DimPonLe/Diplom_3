from selenium.webdriver.common.by import By

title_login = (By.XPATH, ".//h2[normalize-space()='Вход']")

input_email_login = [By.XPATH, "//fieldset[1]//input[contains(@class, 'text input__textfield text_type_main-default')]"]
input_password_login = [By.XPATH, "//fieldset[2]//input[contains(@class, 'text input__textfield text_type_main-default')]"]
button_login = [By.XPATH, "//button[text()='Войти']"]
div_entrance = [By.XPATH, "//div[contains(@class, 'Auth_login__3hAey')]"]
