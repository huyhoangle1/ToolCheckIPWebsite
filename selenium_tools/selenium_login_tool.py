"""
Selenium Login Tool for Laravel Websites
Tool tự động đăng nhập vào trang web Laravel sử dụng Selenium
"""

import os
import time
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException

from config import Config

class LaravelLoginTool:
    """Tool để đăng nhập tự động vào trang web Laravel"""
    
    def __init__(self, config=None):
        """
        Khởi tạo tool với cấu hình
        
        Args:
            config: Object Config, nếu None sẽ sử dụng Config mặc định
        """
        self.config = config or Config()
        self.driver = None
        self.wait = None
        self.setup_logging()
        self.setup_screenshot_dir()
    
    def setup_logging(self):
        """Thiết lập logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('selenium_login.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def setup_screenshot_dir(self):
        """Tạo thư mục screenshots nếu chưa có"""
        if not os.path.exists(self.config.SCREENSHOT_DIR):
            os.makedirs(self.config.SCREENSHOT_DIR)
    
    def create_driver(self):
        """Tạo WebDriver dựa trên cấu hình browser"""
        try:
            if self.config.BROWSER.lower() == 'chrome':
                return self._create_chrome_driver()
            elif self.config.BROWSER.lower() == 'firefox':
                return self._create_firefox_driver()
            elif self.config.BROWSER.lower() == 'edge':
                return self._create_edge_driver()
            else:
                raise ValueError(f"Unsupported browser: {self.config.BROWSER}")
        except Exception as e:
            self.logger.error(f"Error creating driver: {str(e)}")
            raise
    
    def _create_chrome_driver(self):
        """Tạo Chrome WebDriver"""
        options = ChromeOptions()
        if self.config.HEADLESS:
            options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        return driver
    
    def _create_firefox_driver(self):
        """Tạo Firefox WebDriver"""
        options = FirefoxOptions()
        if self.config.HEADLESS:
            options.add_argument('--headless')
        
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
        return driver
    
    def _create_edge_driver(self):
        """Tạo Edge WebDriver"""
        options = EdgeOptions()
        if self.config.HEADLESS:
            options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        service = EdgeService(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service, options=options)
        return driver
    
    def take_screenshot(self, filename_prefix="screenshot"):
        """Chụp ảnh màn hình"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{filename_prefix}_{timestamp}.png"
            filepath = os.path.join(self.config.SCREENSHOT_DIR, filename)
            self.driver.save_screenshot(filepath)
            self.logger.info(f"Screenshot saved: {filepath}")
            return filepath
        except Exception as e:
            self.logger.error(f"Error taking screenshot: {str(e)}")
            return None
    
    def login(self, username=None, password=None, login_url=None):
        """
        Thực hiện đăng nhập
        
        Args:
            username: Tên đăng nhập (nếu None sẽ dùng config)
            password: Mật khẩu (nếu None sẽ dùng config)
            login_url: URL đăng nhập (nếu None sẽ dùng config)
        
        Returns:
            bool: True nếu đăng nhập thành công, False nếu thất bại
        """
        username = username or self.config.USERNAME
        password = password or self.config.PASSWORD
        login_url = login_url or self.config.LOGIN_URL
        
        try:
            # Tạo driver
            self.logger.info("Creating WebDriver...")
            self.driver = self.create_driver()
            self.wait = WebDriverWait(self.driver, self.config.IMPLICIT_WAIT)
            
            # Thiết lập timeout
            self.driver.implicitly_wait(self.config.IMPLICIT_WAIT)
            self.driver.set_page_load_timeout(self.config.PAGE_LOAD_TIMEOUT)
            
            # Truy cập trang đăng nhập
            self.logger.info(f"Navigating to login page: {login_url}")
            self.driver.get(login_url)
            
            # Chụp ảnh trang đăng nhập
            if self.config.SCREENSHOT_ON_SUCCESS:
                self.take_screenshot("login_page")
            
            # Tìm và điền username
            self.logger.info("Filling username...")
            username_field = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, self.config.USERNAME_SELECTOR))
            )
            username_field.clear()
            username_field.send_keys(username)
            
            # Tìm và điền password
            self.logger.info("Filling password...")
            password_field = self.driver.find_element(By.CSS_SELECTOR, self.config.PASSWORD_SELECTOR)
            password_field.clear()
            password_field.send_keys(password)
            
            # Chụp ảnh trước khi submit
            if self.config.SCREENSHOT_ON_SUCCESS:
                self.take_screenshot("before_submit")
            
            # Click nút đăng nhập
            self.logger.info("Clicking login button...")
            login_button = self.driver.find_element(By.CSS_SELECTOR, self.config.LOGIN_BUTTON_SELECTOR)
            login_button.click()
            
            # Chờ và kiểm tra kết quả đăng nhập
            self.logger.info("Waiting for login result...")
            time.sleep(2)  # Chờ một chút để trang load
            
            # Kiểm tra xem có lỗi đăng nhập không
            if self._check_login_error():
                self.logger.error("Login failed - invalid credentials")
                if self.config.SCREENSHOT_ON_ERROR:
                    self.take_screenshot("login_error")
                return False
            
            # Kiểm tra đăng nhập thành công
            if self._check_login_success():
                self.logger.info("Login successful!")
                if self.config.SCREENSHOT_ON_SUCCESS:
                    self.take_screenshot("login_success")
                return True
            else:
                self.logger.warning("Login status unclear - check selectors")
                if self.config.SCREENSHOT_ON_ERROR:
                    self.take_screenshot("login_unclear")
                return False
                
        except TimeoutException as e:
            self.logger.error(f"Timeout error: {str(e)}")
            if self.config.SCREENSHOT_ON_ERROR:
                self.take_screenshot("timeout_error")
            return False
        except NoSuchElementException as e:
            self.logger.error(f"Element not found: {str(e)}")
            if self.config.SCREENSHOT_ON_ERROR:
                self.take_screenshot("element_not_found")
            return False
        except WebDriverException as e:
            self.logger.error(f"WebDriver error: {str(e)}")
            if self.config.SCREENSHOT_ON_ERROR:
                self.take_screenshot("webdriver_error")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error: {str(e)}")
            if self.config.SCREENSHOT_ON_ERROR:
                self.take_screenshot("unexpected_error")
            return False
    
    def _check_login_error(self):
        """Kiểm tra xem có lỗi đăng nhập không"""
        error_selectors = [
            '.alert-danger',
            '.error',
            '.invalid-feedback',
            '[class*="error"]',
            '[class*="danger"]'
        ]
        
        for selector in error_selectors:
            try:
                error_element = self.driver.find_element(By.CSS_SELECTOR, selector)
                if error_element.is_displayed():
                    self.logger.error(f"Login error found: {error_element.text}")
                    return True
            except NoSuchElementException:
                continue
        return False
    
    def _check_login_success(self):
        """Kiểm tra xem đăng nhập có thành công không"""
        success_selectors = self.config.SUCCESS_SELECTOR.split(',')
        
        for selector in success_selectors:
            selector = selector.strip()
            try:
                success_element = self.driver.find_element(By.CSS_SELECTOR, selector)
                if success_element.is_displayed():
                    self.logger.info(f"Success indicator found: {selector}")
                    return True
            except NoSuchElementException:
                continue
        
        # Kiểm tra URL có thay đổi không (thường chuyển từ /login sang /dashboard)
        current_url = self.driver.current_url
        if 'login' not in current_url.lower():
            self.logger.info(f"URL changed to: {current_url}")
            return True
        
        return False
    
    def get_current_url(self):
        """Lấy URL hiện tại"""
        if self.driver:
            return self.driver.current_url
        return None
    
    def get_page_title(self):
        """Lấy title của trang hiện tại"""
        if self.driver:
            return self.driver.title
        return None
    
    def close(self):
        """Đóng browser"""
        if self.driver:
            self.logger.info("Closing browser...")
            self.driver.quit()
            self.driver = None
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()

def main():
    """Hàm main để test tool"""
    print("=== Laravel Login Tool ===")
    print("Tool tự động đăng nhập vào trang web Laravel")
    print()
    
    # Tạo tool instance
    tool = LaravelLoginTool()
    
    try:
        # Thực hiện đăng nhập
        success = tool.login()
        
        if success:
            print("✅ Đăng nhập thành công!")
            print(f"URL hiện tại: {tool.get_current_url()}")
            print(f"Title trang: {tool.get_page_title()}")
        else:
            print("❌ Đăng nhập thất bại!")
            print("Vui lòng kiểm tra:")
            print("- Thông tin đăng nhập trong file .env")
            print("- Selectors trong file config.py")
            print("- Screenshots trong thư mục screenshots/")
    
    except KeyboardInterrupt:
        print("\n⏹️ Đã dừng bởi người dùng")
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")
    finally:
        tool.close()

if __name__ == "__main__":
    main()
