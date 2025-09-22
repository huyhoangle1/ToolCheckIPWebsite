"""
Selenium Tools Form
Form giao diện cho các công cụ Selenium
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import sys
import subprocess

# Thêm đường dẫn để import từ thư mục selenium_tools
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'selenium_tools'))

class SeleniumForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Selenium Tools - Auto Login")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Tạo style
        style = ttk.Style()
        style.theme_use('clam')
        
        self.create_widgets()
    
    def create_widgets(self):
        """Tạo các widget cho form"""
        
        # Frame chính
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Tiêu đề
        title_label = ttk.Label(main_frame, text="🔐 Selenium Auto Login Tools", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Notebook để tạo tabs
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Tab 1: Cấu hình cơ bản
        self.create_config_tab(notebook)
        
        # Tab 2: Chạy tool
        self.create_run_tab(notebook)
        
        # Tab 3: Ví dụ sử dụng
        self.create_example_tab(notebook)
        
        # Tab 4: Logs
        self.create_log_tab(notebook)
        
        # Cấu hình grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
    
    def create_config_tab(self, parent):
        """Tạo tab cấu hình"""
        config_frame = ttk.Frame(parent, padding="10")
        parent.add(config_frame, text="⚙️ Cấu hình")
        
        # URL
        ttk.Label(config_frame, text="URL đăng nhập:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.url_var = tk.StringVar(value="http://localhost:8000/login")
        url_entry = ttk.Entry(config_frame, textvariable=self.url_var, width=50)
        url_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Username
        ttk.Label(config_frame, text="Username:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.username_var = tk.StringVar(value="admin@example.com")
        username_entry = ttk.Entry(config_frame, textvariable=self.username_var, width=50)
        username_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Password
        ttk.Label(config_frame, text="Password:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.password_var = tk.StringVar(value="password")
        password_entry = ttk.Entry(config_frame, textvariable=self.password_var, show="*", width=50)
        password_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Browser
        ttk.Label(config_frame, text="Browser:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.browser_var = tk.StringVar(value="chrome")
        browser_combo = ttk.Combobox(config_frame, textvariable=self.browser_var, 
                                   values=["chrome", "firefox", "edge"], width=47)
        browser_combo.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Headless
        self.headless_var = tk.BooleanVar(value=False)
        headless_check = ttk.Checkbutton(config_frame, text="Chạy ẩn (Headless)", 
                                        variable=self.headless_var)
        headless_check.grid(row=4, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Delay
        ttk.Label(config_frame, text="Delay (giây):").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.delay_var = tk.StringVar(value="1")
        delay_entry = ttk.Entry(config_frame, textvariable=self.delay_var, width=10)
        delay_entry.grid(row=5, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Selectors
        ttk.Label(config_frame, text="Username Selector:").grid(row=6, column=0, sticky=tk.W, pady=5)
        self.username_selector_var = tk.StringVar(value='input[name="email"]')
        username_selector_entry = ttk.Entry(config_frame, textvariable=self.username_selector_var, width=50)
        username_selector_entry.grid(row=6, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        ttk.Label(config_frame, text="Password Selector:").grid(row=7, column=0, sticky=tk.W, pady=5)
        self.password_selector_var = tk.StringVar(value='input[name="password"]')
        password_selector_entry = ttk.Entry(config_frame, textvariable=self.password_selector_var, width=50)
        password_selector_entry.grid(row=7, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        ttk.Label(config_frame, text="Login Button Selector:").grid(row=8, column=0, sticky=tk.W, pady=5)
        self.login_button_selector_var = tk.StringVar(value='button[type="submit"]')
        login_button_selector_entry = ttk.Entry(config_frame, textvariable=self.login_button_selector_var, width=50)
        login_button_selector_entry.grid(row=8, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Nút lưu cấu hình
        save_btn = ttk.Button(config_frame, text="💾 Lưu cấu hình", command=self.save_config)
        save_btn.grid(row=9, column=1, sticky=tk.W, pady=10, padx=(10, 0))
        
        config_frame.columnconfigure(1, weight=1)
    
    def create_run_tab(self, parent):
        """Tạo tab chạy tool"""
        run_frame = ttk.Frame(parent, padding="10")
        parent.add(run_frame, text="🚀 Chạy tool")
        
        # Nút chạy
        run_btn = ttk.Button(run_frame, text="▶️ Chạy Auto Login", 
                            command=self.run_selenium_tool, style="Accent.TButton")
        run_btn.grid(row=0, column=0, pady=10)
        
        # Nút chạy với cấu hình tùy chỉnh
        run_custom_btn = ttk.Button(run_frame, text="⚙️ Chạy với cấu hình tùy chỉnh", 
                                   command=self.run_custom_config)
        run_custom_btn.grid(row=1, column=0, pady=5)
        
        # Nút chạy ví dụ
        run_example_btn = ttk.Button(run_frame, text="📝 Chạy ví dụ", 
                                    command=self.run_example)
        run_example_btn.grid(row=2, column=0, pady=5)
        
        # Progress bar
        self.progress_var = tk.StringVar(value="Sẵn sàng")
        progress_label = ttk.Label(run_frame, textvariable=self.progress_var)
        progress_label.grid(row=3, column=0, pady=10)
        
        self.progress_bar = ttk.Progressbar(run_frame, mode='indeterminate')
        self.progress_bar.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=5)
    
    def create_example_tab(self, parent):
        """Tạo tab ví dụ sử dụng"""
        example_frame = ttk.Frame(parent, padding="10")
        parent.add(example_frame, text="📝 Ví dụ")
        
        # Text widget để hiển thị code
        self.code_text = tk.Text(example_frame, height=20, width=70, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(example_frame, orient=tk.VERTICAL, command=self.code_text.yview)
        self.code_text.configure(yscrollcommand=scrollbar.set)
        
        self.code_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Nút load ví dụ
        load_example_btn = ttk.Button(example_frame, text="📖 Load ví dụ code", 
                                     command=self.load_example_code)
        load_example_btn.grid(row=1, column=0, pady=10)
        
        example_frame.columnconfigure(0, weight=1)
        example_frame.rowconfigure(0, weight=1)
    
    def create_log_tab(self, parent):
        """Tạo tab logs"""
        log_frame = ttk.Frame(parent, padding="10")
        parent.add(log_frame, text="📋 Logs")
        
        # Text widget để hiển thị logs
        self.log_text = tk.Text(log_frame, height=20, width=70, wrap=tk.WORD)
        log_scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        log_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Nút refresh logs
        refresh_log_btn = ttk.Button(log_frame, text="🔄 Refresh logs", 
                                    command=self.refresh_logs)
        refresh_log_btn.grid(row=1, column=0, pady=10)
        
        # Nút clear logs
        clear_log_btn = ttk.Button(log_frame, text="🗑️ Clear logs", 
                                  command=self.clear_logs)
        clear_log_btn.grid(row=1, column=1, pady=10)
        
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
    
    def save_config(self):
        """Lưu cấu hình vào file .env"""
        try:
            config_content = f"""# Selenium Login Tool Configuration
LOGIN_URL={self.url_var.get()}
USERNAME={self.username_var.get()}
PASSWORD={self.password_var.get()}
USERNAME_SELECTOR={self.username_selector_var.get()}
PASSWORD_SELECTOR={self.password_selector_var.get()}
LOGIN_BUTTON_SELECTOR={self.login_button_selector_var.get()}
BROWSER={self.browser_var.get()}
HEADLESS={str(self.headless_var.get()).lower()}
IMPLICIT_WAIT={self.delay_var.get()}
"""
            
            with open('selenium_tools/.env', 'w', encoding='utf-8') as f:
                f.write(config_content)
            
            messagebox.showinfo("Thành công", "Đã lưu cấu hình vào file .env")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu cấu hình: {str(e)}")
    
    def run_selenium_tool(self):
        """Chạy selenium tool"""
        try:
            self.progress_var.set("Đang chạy...")
            self.progress_bar.start()
            
            # Chạy tool
            result = subprocess.run([
                'python', 'selenium_tools/selenium_login_tool.py'
            ], capture_output=True, text=True, cwd=os.path.dirname(os.path.dirname(__file__)))
            
            self.progress_bar.stop()
            
            if result.returncode == 0:
                self.progress_var.set("Hoàn thành!")
                self.log_text.insert(tk.END, result.stdout)
            else:
                self.progress_var.set("Có lỗi xảy ra!")
                self.log_text.insert(tk.END, f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}")
            
        except Exception as e:
            self.progress_bar.stop()
            self.progress_var.set("Lỗi!")
            messagebox.showerror("Lỗi", f"Không thể chạy tool: {str(e)}")
    
    def run_custom_config(self):
        """Chạy với cấu hình tùy chỉnh"""
        self.save_config()
        self.run_selenium_tool()
    
    def run_example(self):
        """Chạy ví dụ"""
        try:
            self.progress_var.set("Đang chạy ví dụ...")
            self.progress_bar.start()
            
            result = subprocess.run([
                'python', 'selenium_tools/example.py'
            ], capture_output=True, text=True, cwd=os.path.dirname(os.path.dirname(__file__)))
            
            self.progress_bar.stop()
            
            if result.returncode == 0:
                self.progress_var.set("Ví dụ hoàn thành!")
                self.log_text.insert(tk.END, result.stdout)
            else:
                self.progress_var.set("Có lỗi trong ví dụ!")
                self.log_text.insert(tk.END, f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}")
            
        except Exception as e:
            self.progress_bar.stop()
            self.progress_var.set("Lỗi!")
            messagebox.showerror("Lỗi", f"Không thể chạy ví dụ: {str(e)}")
    
    def load_example_code(self):
        """Load ví dụ code"""
        example_code = '''# Ví dụ sử dụng Selenium Login Tool

from selenium_tools.selenium_login_tool import LaravelLoginTool

# Cách 1: Sử dụng cơ bản
tool = LaravelLoginTool()
success = tool.login()
if success:
    print("Đăng nhập thành công!")
else:
    print("Đăng nhập thất bại!")
tool.close()

# Cách 2: Sử dụng với Context Manager
with LaravelLoginTool() as tool:
    success = tool.login()
    if success:
        print("Đăng nhập thành công!")
        print(f"URL hiện tại: {tool.get_current_url()}")

# Cách 3: Đăng nhập với thông tin tùy chỉnh
tool = LaravelLoginTool()
success = tool.login(
    username="user@example.com",
    password="mypassword",
    login_url="http://example.com/login"
)
tool.close()

# Cách 4: Sử dụng với cấu hình tùy chỉnh
from selenium_tools.config import Config

custom_config = Config()
custom_config.LOGIN_URL = "http://localhost:8000/login"
custom_config.USERNAME = "admin@example.com"
custom_config.PASSWORD = "password123"
custom_config.HEADLESS = True

tool = LaravelLoginTool(custom_config)
success = tool.login()
tool.close()
'''
        
        self.code_text.delete(1.0, tk.END)
        self.code_text.insert(1.0, example_code)
    
    def refresh_logs(self):
        """Refresh logs"""
        try:
            if os.path.exists('selenium_tools/selenium_login.log'):
                with open('selenium_tools/selenium_login.log', 'r', encoding='utf-8') as f:
                    log_content = f.read()
                self.log_text.delete(1.0, tk.END)
                self.log_text.insert(1.0, log_content)
            else:
                self.log_text.delete(1.0, tk.END)
                self.log_text.insert(1.0, "Không có file log nào.")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể đọc log: {str(e)}")
    
    def clear_logs(self):
        """Clear logs"""
        self.log_text.delete(1.0, tk.END)

def main():
    """Hàm main để chạy form"""
    root = tk.Tk()
    app = SeleniumForm(root)
    root.mainloop()

if __name__ == "__main__":
    main()
