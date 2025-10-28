import pytest
import logging
from pages.login_page import LoginPage
from utils.excel_reader import read_excel

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DATA_FILE = '../data/login_vinabook.xlsx'

@pytest.mark.parametrize("email, password, expected_result", read_excel(DATA_FILE))
def test_vinabook_login(driver, email, password, expected_result, request):
    logger.info(f"Testing login with email: {email}, expected: {expected_result}")
    login_page = LoginPag
    e(driver)
    try:
        login_page.perform_login(email, password)
        if expected_result.lower() == "success":
            assert login_page.is_login_success(), f"Login failed for valid credentials: {email}"
            logger.info("Login successful")
        else:
            error_msg = login_page.get_error_message()
            assert error_msg is not None, f"No error message displayed for invalid credentials: {email}"
            assert "Thông tin đăng nhập không hợp lệ" in error_msg, f"Unexpected error: {error_msg}"
            logger.info(f"Login failed as expected: {error_msg}")
    except Exception as e:
        driver.save_screenshot(f"screenshots/error_{email}_{request.node.name}.png")
        logger.error(f"Test failed: {str(e)}")
        raise