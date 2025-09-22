"""
Example usage of Laravel Login Tool
Ví dụ sử dụng tool đăng nhập Laravel
"""

from selenium_login_tool import LaravelLoginTool
from config import Config
import time

def example_basic_usage():
    """Ví dụ sử dụng cơ bản"""
    print("=== Ví dụ sử dụng cơ bản ===")
    
    # Tạo tool instance
    tool = LaravelLoginTool()
    
    try:
        # Đăng nhập
        success = tool.login()
        
        if success:
            print("✅ Đăng nhập thành công!")
            print(f"URL hiện tại: {tool.get_current_url()}")
            print(f"Title trang: {tool.get_page_title()}")
            
            # Có thể thực hiện các thao tác khác ở đây
            time.sleep(2)  # Chờ 2 giây để xem kết quả
        else:
            print("❌ Đăng nhập thất bại!")
    
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")
    finally:
        tool.close()

def example_custom_config():
    """Ví dụ sử dụng với cấu hình tùy chỉnh"""
    print("\n=== Ví dụ với cấu hình tùy chỉnh ===")
    
    # Tạo cấu hình tùy chỉnh
    custom_config = Config()
    custom_config.LOGIN_URL = "http://localhost:8000/login"
    custom_config.USERNAME = "admin@example.com"
    custom_config.PASSWORD = "password123"
    custom_config.HEADLESS = False  # Hiển thị browser
    custom_config.BROWSER = "chrome"
    
    tool = LaravelLoginTool(custom_config)
    
    try:
        success = tool.login()
        if success:
            print("✅ Đăng nhập thành công với cấu hình tùy chỉnh!")
        else:
            print("❌ Đăng nhập thất bại!")
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")
    finally:
        tool.close()

def example_context_manager():
    """Ví dụ sử dụng với Context Manager"""
    print("\n=== Ví dụ với Context Manager ===")
    
    try:
        with LaravelLoginTool() as tool:
            success = tool.login()
            if success:
                print("✅ Đăng nhập thành công!")
                print(f"URL hiện tại: {tool.get_current_url()}")
                
                # Thực hiện các thao tác khác...
                time.sleep(2)
            else:
                print("❌ Đăng nhập thất bại!")
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")

def example_custom_credentials():
    """Ví dụ đăng nhập với thông tin tùy chỉnh"""
    print("\n=== Ví dụ với thông tin đăng nhập tùy chỉnh ===")
    
    tool = LaravelLoginTool()
    
    try:
        # Đăng nhập với thông tin khác
        success = tool.login(
            username="user@example.com",
            password="mypassword",
            login_url="http://localhost:8000/login"
        )
        
        if success:
            print("✅ Đăng nhập thành công với thông tin tùy chỉnh!")
        else:
            print("❌ Đăng nhập thất bại!")
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")
    finally:
        tool.close()

def example_multiple_logins():
    """Ví dụ đăng nhập nhiều tài khoản"""
    print("\n=== Ví dụ đăng nhập nhiều tài khoản ===")
    
    # Danh sách tài khoản
    accounts = [
        {"username": "admin@example.com", "password": "admin123"},
        {"username": "user@example.com", "password": "user123"},
        {"username": "test@example.com", "password": "test123"},
    ]
    
    for i, account in enumerate(accounts, 1):
        print(f"\n--- Đăng nhập tài khoản {i}: {account['username']} ---")
        
        tool = LaravelLoginTool()
        try:
            success = tool.login(
                username=account["username"],
                password=account["password"]
            )
            
            if success:
                print(f"✅ Tài khoản {i} đăng nhập thành công!")
            else:
                print(f"❌ Tài khoản {i} đăng nhập thất bại!")
        
        except Exception as e:
            print(f"❌ Lỗi với tài khoản {i}: {str(e)}")
        finally:
            tool.close()
        
        # Chờ một chút trước khi đăng nhập tài khoản tiếp theo
        time.sleep(1)

def example_error_handling():
    """Ví dụ xử lý lỗi"""
    print("\n=== Ví dụ xử lý lỗi ===")
    
    tool = LaravelLoginTool()
    
    try:
        # Thử đăng nhập với URL không tồn tại
        success = tool.login(login_url="http://nonexistent-site.com/login")
        
        if success:
            print("✅ Đăng nhập thành công!")
        else:
            print("❌ Đăng nhập thất bại (như mong đợi)")
    
    except Exception as e:
        print(f"❌ Lỗi được xử lý: {str(e)}")
    finally:
        tool.close()

def main():
    """Hàm main chạy tất cả ví dụ"""
    print("🚀 Laravel Login Tool - Examples")
    print("=" * 50)
    
    # Chạy các ví dụ
    example_basic_usage()
    example_custom_config()
    example_context_manager()
    example_custom_credentials()
    # example_multiple_logins()  # Uncomment để test nhiều tài khoản
    example_error_handling()
    
    print("\n✅ Hoàn thành tất cả ví dụ!")

if __name__ == "__main__":
    main()
