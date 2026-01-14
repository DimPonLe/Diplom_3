from selenium.webdriver.common.by import By

input_name_registr = [By.XPATH, "//fieldset[1]//input[contains(@class, 'text input__textfield text_type_main-default')]"]
input_email_registr = [By.XPATH, "//fieldset[2]//input[contains(@class, 'text input__textfield text_type_main-default')]"]
input_password_registr = [By.XPATH, "//fieldset[3]//input[contains(@class, 'text input__textfield text_type_main-default')]"]
button_registr = [By.XPATH, "//button[text()='Зарегистрироваться']"]