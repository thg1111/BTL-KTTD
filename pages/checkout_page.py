from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.url = "https://www.vinabook.com/checkout"  # Giả định URL, cần thay bằng URL thực tế
        # Locators (cần điều chỉnh sau khi inspect)
        self.full_name_field = (By.ID, "fullname")  # Ô nhập họ tên
        self.phone_field = (By.ID, "phone")        # Ô nhập số điện thoại
        self.address_field = (By.ID, "address")    # Ô nhập địa chỉ
        self.payment_method_dropdown = (By.ID, "payment-method")  # Dropdown phương thức thanh toán
        self.submit_button = (By.ID, "submit-order")  # Nút đặt hàng
        self.success_message = (By.XPATH, "//div[contains(text(), 'Đặt hàng thành công')]")  # Thông báo thành công
        self.error_message = (By.XPATH, "//div[contains(@class, 'error-message')]")  # Thông báo lỗi

    def open(self):
        self.driver.get(self.url)
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    def fill_checkout_form(self, full_name, phone, address, payment_method):
        if full_name:
            name_elem = self.wait.until(EC.visibility_of_element_located(self.full_name_field))
            name_elem.clear()
            name_elem.send_keys(full_name)
        if phone:
            phone_elem = self.wait.until(EC.visibility_of_element_located(self.phone_field))
            phone_elem.clear()
            phone_elem.send_keys(phone)
        if address:
            address_elem = self.wait.until(EC.visibility_of_element_located(self.address_field))
            address_elem.clear()
            address_elem.send_keys(address)
        if payment_method:
            payment_elem = self.wait.until(EC.visibility_of_element_located(self.payment_method_dropdown))
            payment_elem = self.select_payment_method(payment_method)
            payment_elem.click()  # Giả định chọn phương thức, cần điều chỉnh

    def select_payment_method(self, method):
        # Giả định dropdown có option value, cần thay bằng logic thực tế
        return self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//option[contains(text(), '{method}')]")))

    def submit_order(self):
        submit_button = self.wait.until(EC.element_to_be_clickable(self.submit_button))
        submit_button.click()
        return self

    def perform_checkout(self, full_name, phone, address, payment_method):
        self.open()
        self.fill_checkout_form(full_name, phone, address, payment_method)
        self.submit_order()
        return self

    def is_checkout_success(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.success_message), 5)
            return True
        except TimeoutException:
            return False

    def get_error_message(self):
        try:
            error_elem = self.wait.until(EC.presence_of_element_located(self.error_message), 5)
            return error_elem.text
        except TimeoutException:
            return None