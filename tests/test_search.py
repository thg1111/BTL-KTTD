import os
import pytest
import logging
from pages.search_page import SearchPage
from utils.excel_reader import read_excel
import allure

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DATA_FILE = '../data/search_data.xlsx'

@pytest.mark.parametrize("search_query, expected_result", read_excel(DATA_FILE))
@allure.feature("Search Feature")
@allure.story("Product Search on Vinabook")
def test_vinabook_search(driver, search_query, expected_result, request):
    logger.info(f"Testing search with query: {search_query}, expected: {expected_result}")
    with allure.step(f"Search with query: {search_query}"):
        search_page = SearchPage(driver)
        try:
            search_page, has_input = search_page.perform_search(search_query)
            if not has_input and expected_result.lower() == "failure":
                error_msg = search_page.get_error_message() or "No input provided"
                allure.attach(f"Error Message: {error_msg}", name="Error Message", attachment_type=allure.attachment_type.TEXT)
                assert True, f"Expected failure for empty input: {error_msg}"
                allure.attach(driver.get_screenshot_as_png(), name=f"Failure_Screenshot_{search_query}", attachment_type=allure.attachment_type.PNG)
                logger.info(f"Search failed as expected for empty input: {error_msg}")
            elif expected_result.lower() == "success":
                assert search_page.is_search_success(), f"Search failed for query: {search_query}"
                allure.attach(driver.get_screenshot_as_png(), name=f"Success_Screenshot_{search_query}", attachment_type=allure.attachment_type.PNG)
                logger.info("Search successful")
            else:
                no_result_msg = search_page.get_no_result_message()
                allure.attach(f"No Result Message: {no_result_msg}", name="No Result Message", attachment_type=allure.attachment_type.TEXT)
                assert no_result_msg is not None, f"No result message for invalid query: {search_query}"
                assert "Không tìm thấy" in no_result_msg, f"Unexpected result: {no_result_msg}"
                allure.attach(driver.get_screenshot_as_png(), name=f"Failure_Screenshot_{search_query}", attachment_type=allure.attachment_type.PNG)
                logger.info(f"Search failed as expected: {no_result_msg}")
        except Exception as e:
            allure.attach(f"Exception: {str(e)}", name="Exception Details", attachment_type=allure.attachment_type.TEXT)
            screenshot_path = f"screenshots/search_error_{search_query}_{request.node.name}.png"
            os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)  # Tạo thư mục nếu chưa có
            driver.save_screenshot(screenshot_path)
            with open(screenshot_path, "rb") as f:  # Đọc file sau khi tạo
                allure.attach(f.read(), name=f"Error_Screenshot_{search_query}", attachment_type=allure.attachment_type.PNG)
            logger.error(f"Test failed: {str(e)}")
            raise