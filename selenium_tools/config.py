"""
Configuration file for Selenium Login Tool
Cấu hình thông tin đăng nhập và URL
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for login tool"""
    
    # URL của trang web Laravel
    LOGIN_URL = os.getenv('LOGIN_URL', 'http://localhost:8000/login')
    
    # Thông tin đăng nhập
    USERNAME = os.getenv('USERNAME', 'admin@example.com')
    PASSWORD = os.getenv('PASSWORD', 'password')
    
    # Selectors cho các trường input (có thể cần điều chỉnh tùy theo trang web)
    USERNAME_SELECTOR = os.getenv('USERNAME_SELECTOR', 'input[name="email"]')
    PASSWORD_SELECTOR = os.getenv('PASSWORD_SELECTOR', 'input[name="password"]')
    LOGIN_BUTTON_SELECTOR = os.getenv('LOGIN_BUTTON_SELECTOR', 'button[type="submit"]')
    
    # Selector để kiểm tra đăng nhập thành công
    SUCCESS_SELECTOR = os.getenv('SUCCESS_SELECTOR', '.dashboard, .user-menu, .logout')
    
    # Timeout settings
    IMPLICIT_WAIT = int(os.getenv('IMPLICIT_WAIT', '10'))
    PAGE_LOAD_TIMEOUT = int(os.getenv('PAGE_LOAD_TIMEOUT', '30'))
    
    # Browser settings
    HEADLESS = os.getenv('HEADLESS', 'False').lower() == 'true'
    BROWSER = os.getenv('BROWSER', 'chrome')  # chrome, firefox, edge
    
    # Screenshot settings
    SCREENSHOT_ON_SUCCESS = os.getenv('SCREENSHOT_ON_SUCCESS', 'True').lower() == 'true'
    SCREENSHOT_ON_ERROR = os.getenv('SCREENSHOT_ON_ERROR', 'True').lower() == 'true'
    SCREENSHOT_DIR = os.getenv('SCREENSHOT_DIR', 'screenshots')
