import openpyxl

def read_excel(file_path="data_vinabook.xlsx", sheet_name="Sheet1"):
    """
    Đọc dữ liệu từ một sheet cụ thể trong file Excel.

    Args:
        file_path (str): Đường dẫn đến file Excel (mặc định: data_vinabook.xlsx).
        sheet_name (str): Tên sheet cần đọc (ví dụ: LoginTest, RegisterTest, SearchTest).

    Returns:
        list: Danh sách các hàng dữ liệu, mỗi hàng là một tuple chứa tất cả cột.
    """
    try:
        wb = openpyxl.load_workbook(file_path)
        sheet = wb[sheet_name]
        data = []
        for row in sheet.iter_rows(min_row=2, values_only=True):  # Bỏ qua hàng tiêu đề
            if row and any(cell is not None for cell in row):  # Chỉ lấy hàng có dữ liệu
                data.append(row)  # Lấy tất cả cột trong hàng
        wb.close()
        return data
    except Exception as e:
        print(f"Lỗi khi đọc sheet {sheet_name} từ file {file_path}: {e}")
        return []

def read_login_data():
    """Đọc dữ liệu từ sheet LoginTest."""
    return read_excel("data_vinabook.xlsx", "login")

def read_register_data():
    """Đọc dữ liệu từ sheet RegisterTest."""
    return read_excel("data_vinabook.xlsx", "register")

def read_search_data():
    """Đọc dữ liệu từ sheet SearchTest."""
    return read_excel("data_vinabook.xlsx", "Search")