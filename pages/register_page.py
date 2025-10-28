from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class RegisterPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.url = "https://www.vinabook.com/account/register"
        # Locators
        self.last_name_input = (By.ID, "last_name")  # Họ
        self.first_name_input = (By.ID, "first_name")  # Tên
        self.email_input = (By.ID, "email")  # Email
        self.password_input = (By.ID, "password")  # Mật khẩu
        self.submit_button = (By.XPATH, "//input[@type='submit' and @value='Đăng ký']")  # Nút Đăng ký
        self.error_message = (By.XPATH, "//li[contains(text(), 'không hợp lệ')] | //div[contains(@class, 'alert-danger')]")  # Lỗi chung
        self.validation_error = (By.XPATH, "//span[contains(text(), 'Please include an @')] | //div[contains(@class, 'error')]")  # Lỗi validation email
        self.name_validation_error = (By.XPATH, "//span[contains(text(), 'không được để trống')] | //div[contains(@class, 'error') and contains(text(), 'Họ')] | //div[contains(@class, 'error') and contains(text(), 'Tên')]")  # Lỗi họ/tên
        self.success_indicator = (By.XPATH, "//h1[contains(text(), 'Tài khoản')] | //title[contains(text(), 'Tài khoản')]")  # Kiểm tra trang account

    def open(self):
        self.driver.get(self.url)
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    def enter_last_name(self, last_name):
        if last_name is None:
            last_name = ""
        elem = self.wait.until(EC.visibility_of_element_located(self.last_name_input))
        elem.clear()
        elem.send_keys(last_name)
        return self.get_name_validation_error()

    def enter_first_name(self, first_name):
        if first_name is None:
            first_name = ""
        elem = self.wait.until(EC.visibility_of_element_located(self.first_name_input))
        elem.clear()
        elem.send_keys(first_name)
        return self.get_name_validation_error()

    def enter_email(self, email):
        if email is None:
            email = ""
        elem = self.wait.until(EC.visibility_of_element_located(self.email_input))
        elem.clear()
        elem.send_keys(email)
        return self.get_validation_error()

    def enter_password(self, password):
        if password is None:
            password = ""
        elem = self.wait.until(EC.visibility_of_element_located(self.password_input))
        elem.clear()
        elem.send_keys(password)

    def click_register(self):
        submit_elem = self.wait.until(EC.element_to_be_clickable(self.submit_button))
        submit_elem.click()

    def perform_register(self, last_name, first_name, email, password):
        self.open()
        name_error = self.enter_last_name(last_name)
        name_error = name_error or self.enter_first_name(first_name)
        email_error = self.enter_email(email)
        self.enter_password(password)
        if not (name_error or email_error):
            self.click_register()
        return self

    def is_register_success(self):
        try:
            # Kiểm tra redirect về trang account
            self.wait.until(EC.url_to_be("https://www.vinabook.com/account"))
            self.wait.until(EC.presence_of_element_located(self.success_indicator))
            return True
        except TimeoutException:
            return False

    def get_error_message(self):
        try:
            error_elem = self.wait.until(EC.presence_of_element_located(self.error_message), 5)
            return error_elem.text
        except TimeoutException:
            return None

    def get_validation_error(self):
        try:
            error_elem = self.wait.until(EC.presence_of_element_located(self.validation_error), 5)
            return error_elem.text
        except TimeoutException:
            return None

    def get_name_validation_error(self):
        try:
            error_elem = self.wait.until(EC.presence_of_element_located(self.name_validation_error), 5)
            return error_elem.text
        except TimeoutException:
            return None