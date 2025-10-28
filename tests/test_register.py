import pytest
import logging
from pages.register_page import RegisterPage
from utils.excel_reader import read_excel
import allure

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DATA_FILE = '../data/register_data.xlsx'

@pytest.mark.parametrize("last_name, first_name, email, password, expected_result", read_excel(DATA_FILE))
@allure.feature("Registration Feature")
@allure.story("User Registration on Vinabook")
def test_vinabook_register(driver, last_name, first_name, email, password, expected_result, request):
    logger.info(f"Testing register with email: {email}, expected: {expected_result}")
    with allure.step(f"Register with email: {email}"):
        register_page = RegisterPage(driver)
        try:
            register_page.perform_register(last_name, first_name, email, password)
            name_error = register_page.get_name_validation_error()
            email_error = register_page.get_validation_error()
            if name_error or email_error:
                allure.attach(f"Validation Error: {name_error or email_error}", name="Validation Error", attachment_type=allure.attachment_type.TEXT)
                assert expected_result.lower() == "failure", f"Unexpected validation error: {name_error or email_error}"
                assert ("Please include an @" in (email_error or "") or "không được để trống" in (name_error or "")), f"Validation mismatch: {name_error or email_error}"
                logger.info(f"Validation failed as expected: {name_error or email_error}")
            elif expected_result.lower() == "success":
                assert register_page.is_register_success(), f"Register failed for valid data: {email}"
                allure.attach(driver.get_screenshot_as_png(), name=f"Success_Screenshot_{email}", attachment_type=allure.attachment_type.PNG)
                logger.info("Register successful")
            else:
                error_msg = register_page.get_error_message()
                allure.attach(f"Error Message: {error_msg}", name="Error Message", attachment_type=allure.attachment_type.TEXT)
                assert error_msg is not None, f"No error message for invalid data: {email}"
                assert any(keyword in error_msg for keyword in ["không hợp lệ", "đã tồn tại"]), f"Unexpected error: {error_msg}"
                allure.attach(driver.get_screenshot_as_png(), name=f"Failure_Screenshot_{email}", attachment_type=allure.attachment_type.PNG)
                logger.info(f"Register failed as expected: {error_msg}")
        except Exception as e:
            allure.attach(f"Exception: {str(e)}", name="Exception Details", attachment_type=allure.attachment_type.TEXT)
            driver.save_screenshot(f"screenshots/register_error_{email}_{request.node.name}.png")
            allure.attach(open(f"screenshots/register_error_{email}_{request.node.name}.png", "rb").read(), name=f"Error_Screenshot_{email}", attachment_type=allure.attachment_type.PNG)
            logger.error(f"Test failed: {str(e)}")
            raise