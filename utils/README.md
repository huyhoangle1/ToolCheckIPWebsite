# Laravel Login Tool

Tool tự động đăng nhập vào trang web Laravel sử dụng Selenium WebDriver.

## Tính năng

- ✅ Tự động đăng nhập vào trang web Laravel
- ✅ Hỗ trợ nhiều browser (Chrome, Firefox, Edge)
- ✅ Chế độ headless (chạy ẩn)
- ✅ Chụp ảnh màn hình tự động
- ✅ Logging chi tiết
- ✅ Cấu hình linh hoạt qua file .env
- ✅ Xử lý lỗi và timeout
- ✅ Kiểm tra đăng nhập thành công/thất bại

## Cài đặt

### 1. Cài đặt Python dependencies

```bash
pip install -r requirements.txt
```

### 2. Cấu hình

Copy file `env_example.txt` thành `.env` và cập nhật thông tin:

```bash
copy env_example.txt .env
```

Chỉnh sửa file `.env`:

```env
# URL của trang web Laravel
LOGIN_URL=http://localhost:8000/login

# Thông tin đăng nhập
USERNAME=admin@example.com
PASSWORD=your_password_here

# Selectors cho các trường input
USERNAME_SELECTOR=input[name="email"]
PASSWORD_SELECTOR=input[name="password"]
LOGIN_BUTTON_SELECTOR=button[type="submit"]

# Selector để kiểm tra đăng nhập thành công
SUCCESS_SELECTOR=.dashboard, .user-menu, .logout
```

### 3. Tìm selectors phù hợp

Để tool hoạt động chính xác, bạn cần tìm đúng CSS selectors cho trang web của mình:

1. Mở trang đăng nhập trong browser
2. Nhấn F12 để mở Developer Tools
3. Sử dụng công cụ Inspect Element để tìm:
   - Trường nhập email/username
   - Trường nhập password
   - Nút đăng nhập
   - Element xuất hiện sau khi đăng nhập thành công

## Sử dụng

### Cách 1: Chạy trực tiếp

```bash
python selenium_login_tool.py
```

### Cách 2: Sử dụng trong code

```python
from selenium_login_tool import LaravelLoginTool

# Tạo tool instance
tool = LaravelLoginTool()

# Đăng nhập
success = tool.login()

if success:
    print("Đăng nhập thành công!")
    print(f"URL hiện tại: {tool.get_current_url()}")
else:
    print("Đăng nhập thất bại!")

# Đóng browser
tool.close()
```

### Cách 3: Sử dụng với Context Manager

```python
from selenium_login_tool import LaravelLoginTool

with LaravelLoginTool() as tool:
    success = tool.login()
    if success:
        print("Đăng nhập thành công!")
        # Thực hiện các thao tác khác...
```

### Cách 4: Đăng nhập với thông tin tùy chỉnh

```python
from selenium_login_tool import LaravelLoginTool

tool = LaravelLoginTool()

# Đăng nhập với thông tin khác
success = tool.login(
    username="user@example.com",
    password="mypassword",
    login_url="http://example.com/login"
)

tool.close()
```

## Cấu hình nâng cao

### Browser settings

```env
# Chọn browser (chrome, firefox, edge)
BROWSER=chrome

# Chạy ở chế độ headless (không hiển thị browser)
HEADLESS=True
```

### Timeout settings

```env
# Thời gian chờ mặc định (giây)
IMPLICIT_WAIT=10

# Thời gian chờ tải trang (giây)
PAGE_LOAD_TIMEOUT=30
```

### Screenshot settings

```env
# Chụp ảnh khi thành công
SCREENSHOT_ON_SUCCESS=True

# Chụp ảnh khi có lỗi
SCREENSHOT_ON_ERROR=True

# Thư mục lưu ảnh
SCREENSHOT_DIR=screenshots
```

## Cấu trúc file

```
tool/
├── selenium_login_tool.py    # Tool chính
├── config.py                 # Cấu hình
├── requirements.txt          # Dependencies
├── env_example.txt          # File cấu hình mẫu
├── example.py               # Ví dụ sử dụng
├── README.md                # Hướng dẫn này
├── screenshots/             # Thư mục chứa ảnh chụp màn hình
└── selenium_login.log       # File log
```

## Xử lý sự cố

### 1. Lỗi "Element not found"

- Kiểm tra selectors trong file `.env`
- Đảm bảo trang web đã load hoàn toàn
- Tăng `IMPLICIT_WAIT` nếu cần

### 2. Lỗi "Timeout"

- Tăng `PAGE_LOAD_TIMEOUT`
- Kiểm tra kết nối mạng
- Kiểm tra URL có đúng không

### 3. Đăng nhập thất bại

- Kiểm tra thông tin đăng nhập
- Kiểm tra selectors
- Xem ảnh chụp màn hình trong thư mục `screenshots/`

### 4. Browser không mở được

- Cài đặt lại dependencies: `pip install -r requirements.txt`
- Kiểm tra phiên bản browser
- Thử browser khác (chrome, firefox, edge)

## Logs

Tool sẽ tạo file log `selenium_login.log` với thông tin chi tiết về quá trình đăng nhập.

## Screenshots

Tool tự động chụp ảnh màn hình tại các thời điểm:
- Trang đăng nhập
- Trước khi submit form
- Khi đăng nhập thành công
- Khi có lỗi xảy ra

Ảnh được lưu trong thư mục `screenshots/` với timestamp.

## Yêu cầu hệ thống

- Python 3.7+
- Chrome, Firefox, hoặc Edge browser
- Kết nối internet (để tải WebDriver)

## License

MIT License
