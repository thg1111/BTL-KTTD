from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)  # Timeout 15s để an toàn
        self.url = "https://www.vinabook.com/account/login"
        # Locators chính xác dựa trên HTML
        self.email_input = (By.ID, "customer_email")  # ID của trường email
        self.password_input = (By.ID, "customer_password")  # ID của trường mật khẩu
        self.submit_button = (By.XPATH, "//input[@type='submit' and @value='Đăng nhập']")  # Locator cho nút đăng nhập
        self.error_message = (By.XPATH, "//li[contains(text(), 'Thông tin đăng nhập không hợp lệ')]")  # Locator cho thông báo lỗi
        self.success_indicator = (By.XPATH, "//a[contains(text(), 'Tài khoản')] | //div[contains(@class, 'user-profile')]")  # Giữ nguyên, cần kiểm tra sau

    def open(self):
        self.driver.get(self.url)
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))  # Đợi trang tải hoàn toàn

    def enter_email(self, email):
        if email is None:  # Xử lý trường hợp email là None
            email = ""
        email_elem = self.wait.until(EC.visibility_of_element_located(self.email_input))
        email_elem.clear()
        email_elem.send_keys(email)

    def enter_password(self, password):
        if password is None:  # Xử lý trường hợp password là None
            password = ""
        password_elem = self.wait.until(EC.visibility_of_element_located(self.password_input))
        password_elem.clear()
        password_elem.send_keys(password)

    def click_login(self):
        submit_elem = self.wait.until(EC.element_to_be_clickable(self.submit_button))
        submit_elem.click()

    def perform_login(self, email, password):
        self.open()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
        return self

    def is_login_success(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.success_indicator))
            return True
        except TimeoutException:
            return False

    def get_error_message(self):
        try:
            error_elem = self.wait.until(EC.presence_of_element_located(self.error_message))
            return error_elem.text
        except TimeoutException:
            return None