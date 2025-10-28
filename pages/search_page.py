from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class SearchPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.url = "https://www.vinabook.com/"
        # Cập nhật locator dựa trên HTML thực tế
        self.search_input = (By.ID, "inputSearchAuto-3")  # Ô tìm kiếm
        self.search_button = (By.ID, "btnSearchAuto-3")   # Nút tìm kiếm
        self.search_results = (By.XPATH, "//div[contains(@class, 'product-list')]//a")  # Danh sách sản phẩm (cần kiểm tra)
        self.no_result_message = (By.XPATH, "//div[contains(text(), 'Không tìm thấy')]")  # Thông báo không có kết quả (cần kiểm tra)
        self.error_message = (By.XPATH, "//div[contains(@class, 'error-message')]")  # Thông báo lỗi (cần kiểm tra)

    def open(self):
        self.driver.get(self.url)
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    def enter_search_query(self, search_query):
        if search_query is None:
            search_query = ""
        search_elem = self.wait.until(EC.visibility_of_element_located(self.search_input))
        search_elem.clear()
        search_elem.send_keys(search_query)
        return len(search_query) > 0

    def click_search(self):
        search_button = self.wait.until(EC.element_to_be_clickable(self.search_button))
        search_button.click()

    def perform_search(self, search_query):
        self.open()
        has_input = self.enter_search_query(search_query)
        self.click_search()
        return self, has_input

    def is_search_success(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.search_results))
            return True
        except TimeoutException:
            return False

    def get_no_result_message(self):
        try:
            no_result_elem = self.wait.until(EC.presence_of_element_located(self.no_result_message), 5)
            return no_result_elem.text
        except TimeoutException:
            return None

    def get_error_message(self):
        try:
            error_elem = self.wait.until(EC.presence_of_element_located(self.error_message), 5)
            return error_elem.text
        except TimeoutException:
            return None