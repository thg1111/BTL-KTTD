import pytest
import logging
from pages.checkout_page import CheckoutPage
from utils.excel_reader import read_excel
import allure

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DATA_FILE = '../data/checkout_data.xlsx'

@pytest.mark.parametrize("full_name, phone, address, payment_method, expected_result", read_excel(DATA_FILE))
@allure.feature("Checkout Feature")
@allure.story("Order Placement on Vinabook")
def test_vinabook_checkout(driver, full_name, phone, address, payment_method, expected_result, request):
    logger.info(f"Testing checkout with name: {full_name}, phone: {phone}, expected: {expected_result}")
    with allure.step(f"Checkout with name: {full_name}, phone: {phone}"):
        checkout_page = CheckoutPage(driver)
        try:
            checkout_page.perform_checkout(full_name, phone, address, payment_method)
            if expected_result.lower() == "success":
                assert checkout_page.is_checkout_success(), f"Checkout failed for valid data: {full_name}"
                allure.attach(driver.get_screenshot_as_png(), name=f"Success_Screenshot_{full_name}", attachment_type=allure.attachment_type.PNG)
                logger.info("Checkout successful")
            else:
                error_msg = checkout_page.get_error_message()
                allure.attach(f"Error Message: {error_msg}", name="Error Message", attachment_type=allure.attachment_type.TEXT)
                assert error_msg is not None, f"No error message for invalid data: {full_name}"
                assert any(keyword in error_msg for keyword in ["không hợp lệ", "bắt buộc"]), f"Unexpected error: {error_msg}"
                allure.attach(driver.get_screenshot_as_png(), name=f"Failure_Screenshot_{full_name}", attachment_type=allure.attachment_type.PNG)
                logger.info(f"Checkout failed as expected: {error_msg}")
        except Exception as e:
            allure.attach(f"Exception: {str(e)}", name="Exception Details", attachment_type=allure.attachment_type.TEXT)
            screenshot_path = f"screenshots/checkout_error_{full_name}_{request.node.name}.png"
            os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
            driver.save_screenshot(screenshot_path)
            with open(screenshot_path, "rb") as f:
                allure.attach(f.read(), name=f"Error_Screenshot_{full_name}", attachment_type=allure.attachment_type.PNG)
            logger.error(f"Test failed: {str(e)}")
            raise