"""
Main Application - Tool Management System
Hệ thống quản lý các công cụ bảo mật và automation
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import os
import sys
import subprocess
import webbrowser

# Thêm đường dẫn để import từ thư mục forms
sys.path.append(os.path.join(os.path.dirname(__file__), 'forms'))

class MainApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("🛠️ Tool Management System")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Tạo style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Cấu hình icon cho các nút
        style.configure("Tool.TButton", font=('Arial', 10, 'bold'))
        style.configure("Selenium.TButton", background='#4CAF50')
        style.configure("Security.TButton", background='#f44336')
        style.configure("Domain.TButton", background='#2196F3')
        style.configure("Utils.TButton", background='#FF9800')
        
        self.create_widgets()
    
    def create_widgets(self):
        """Tạo các widget cho ứng dụng chính"""
        
        # Frame chính
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Header
        self.create_header(main_frame)
        
        # Tool categories
        self.create_tool_categories(main_frame)
        
        # Status bar
        self.create_status_bar(main_frame)
        
        # Cấu hình grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
    
    def create_header(self, parent):
        """Tạo header"""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Logo và tiêu đề
        title_label = ttk.Label(header_frame, text="🛠️ Tool Management System", 
                               font=('Arial', 24, 'bold'))
        title_label.grid(row=0, column=0, sticky=tk.W)
        
        # Subtitle
        subtitle_label = ttk.Label(header_frame, text="Hệ thống quản lý các công cụ bảo mật và automation", 
                                  font=('Arial', 12))
        subtitle_label.grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        
        # Version info
        version_label = ttk.Label(header_frame, text="Version 1.0.0", 
                                 font=('Arial', 10), foreground='gray')
        version_label.grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        
        # Quick actions
        quick_frame = ttk.Frame(header_frame)
        quick_frame.grid(row=0, column=1, rowspan=3, sticky=tk.E)
        
        ttk.Button(quick_frame, text="📖 Help", command=self.show_help).grid(row=0, column=0, padx=5)
        ttk.Button(quick_frame, text="⚙️ Settings", command=self.show_settings).grid(row=0, column=1, padx=5)
        ttk.Button(quick_frame, text="❌ Exit", command=self.root.quit).grid(row=0, column=2, padx=5)
        
        header_frame.columnconfigure(1, weight=1)
    
    def create_tool_categories(self, parent):
        """Tạo các danh mục công cụ"""
        categories_frame = ttk.Frame(parent)
        categories_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=20)
        
        # Selenium Tools
        self.create_selenium_section(categories_frame, 0, 0)
        
        # Security Tools
        self.create_security_section(categories_frame, 0, 1)
        
        # Domain Tools
        self.create_domain_section(categories_frame, 1, 0)
        
        # Database Tools
        self.create_database_section(categories_frame, 1, 1)
        
        # Utils
        self.create_utils_section(categories_frame, 2, 0)
        
        categories_frame.columnconfigure(0, weight=1)
        categories_frame.columnconfigure(1, weight=1)
        categories_frame.rowconfigure(0, weight=1)
        categories_frame.rowconfigure(1, weight=1)
        categories_frame.rowconfigure(2, weight=1)
    
    def create_selenium_section(self, parent, row, col):
        """Tạo section Selenium Tools"""
        selenium_frame = ttk.LabelFrame(parent, text="🔐 Selenium Tools", padding="15")
        selenium_frame.grid(row=row, column=col, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=10)
        
        # Mô tả
        desc_label = ttk.Label(selenium_frame, text="Công cụ tự động đăng nhập và thao tác web", 
                              font=('Arial', 10))
        desc_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        
        # Các nút
        ttk.Button(selenium_frame, text="🚀 Auto Login Tool", 
                  command=self.open_selenium_form, style="Selenium.TButton").grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Button(selenium_frame, text="📝 Examples", 
                  command=self.run_selenium_examples).grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5, padx=(0, 5))
        
        ttk.Button(selenium_frame, text="⚙️ Config", 
                  command=self.open_selenium_config).grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        ttk.Button(selenium_frame, text="📋 Logs", 
                  command=self.view_selenium_logs).grid(row=3, column=0, sticky=(tk.W, tk.E), pady=5, padx=(0, 5))
        
        ttk.Button(selenium_frame, text="📚 Docs", 
                  command=self.open_selenium_docs).grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        selenium_frame.columnconfigure(0, weight=1)
        selenium_frame.columnconfigure(1, weight=1)
    
    def create_security_section(self, parent, row, col):
        """Tạo section Security Tools"""
        security_frame = ttk.LabelFrame(parent, text="🔒 Security Tools", padding="15")
        security_frame.grid(row=row, column=col, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=10)
        
        # Mô tả
        desc_label = ttk.Label(security_frame, text="Công cụ kiểm tra bảo mật và penetration testing", 
                              font=('Arial', 10))
        desc_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        
        # Các nút
        ttk.Button(security_frame, text="🔍 Security Scanner", 
                  command=self.open_security_form, style="Security.TButton").grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Button(security_frame, text="💀 Penetration Tools", 
                  command=self.run_penetration_tools).grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5, padx=(0, 5))
        
        ttk.Button(security_frame, text="⚡ Exploit Toolkit", 
                  command=self.run_exploit_toolkit).grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        ttk.Button(security_frame, text="📊 Results", 
                  command=self.view_security_results).grid(row=3, column=0, sticky=(tk.W, tk.E), pady=5, padx=(0, 5))
        
        ttk.Button(security_frame, text="📚 Docs", 
                  command=self.open_security_docs).grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        security_frame.columnconfigure(0, weight=1)
        security_frame.columnconfigure(1, weight=1)
    
    def create_domain_section(self, parent, row, col):
        """Tạo section Domain Tools"""
        domain_frame = ttk.LabelFrame(parent, text="🌐 Domain Tools", padding="15")
        domain_frame.grid(row=row, column=col, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=10)
        
        # Mô tả
        desc_label = ttk.Label(domain_frame, text="Công cụ phân tích domain và IP", 
                              font=('Arial', 10))
        desc_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        
        # Các nút
        ttk.Button(domain_frame, text="🔍 Domain Analysis", 
                  command=self.open_domain_form, style="Domain.TButton").grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Button(domain_frame, text="⚡ Quick Tools", 
                  command=self.run_quick_domain_tools).grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5, padx=(0, 5))
        
        ttk.Button(domain_frame, text="🔬 Comprehensive", 
                  command=self.run_comprehensive_domain_scan).grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        ttk.Button(domain_frame, text="📊 Results", 
                  command=self.view_domain_results).grid(row=3, column=0, sticky=(tk.W, tk.E), pady=5, padx=(0, 5))
        
        ttk.Button(domain_frame, text="📚 Docs", 
                  command=self.open_domain_docs).grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        domain_frame.columnconfigure(0, weight=1)
        domain_frame.columnconfigure(1, weight=1)
    
    def create_database_section(self, parent, row, col):
        """Tạo section Database Tools"""
        database_frame = ttk.LabelFrame(parent, text="🗄️ Database Tools", padding="15")
        database_frame.grid(row=row, column=col, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=10)
        
        # Mô tả
        desc_label = ttk.Label(database_frame, text="Công cụ tìm IP database server", 
                              font=('Arial', 10))
        desc_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        
        # Các nút
        ttk.Button(database_frame, text="🔍 Database IP Finder", 
                  command=self.run_database_ip_finder, style="Domain.TButton").grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Button(database_frame, text="📊 Single Website", 
                  command=self.run_single_website_scan).grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5, padx=(0, 5))
        
        ttk.Button(database_frame, text="📋 Batch Scan", 
                  command=self.run_batch_website_scan).grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        ttk.Button(database_frame, text="📊 Results", 
                  command=self.view_database_results).grid(row=3, column=0, sticky=(tk.W, tk.E), pady=5, padx=(0, 5))
        
        ttk.Button(database_frame, text="📚 Docs", 
                  command=self.open_database_docs).grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        database_frame.columnconfigure(0, weight=1)
        database_frame.columnconfigure(1, weight=1)
    
    def create_utils_section(self, parent, row, col):
        """Tạo section Utils"""
        utils_frame = ttk.LabelFrame(parent, text="🔧 Utilities", padding="15")
        utils_frame.grid(row=row, column=col, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=10)
        
        # Mô tả
        desc_label = ttk.Label(utils_frame, text="Công cụ tiện ích và quản lý hệ thống", 
                              font=('Arial', 10))
        desc_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        
        # Các nút
        ttk.Button(utils_frame, text="📦 Install Dependencies", 
                  command=self.install_dependencies, style="Utils.TButton").grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Button(utils_frame, text="🧹 Clean Logs", 
                  command=self.clean_logs).grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5, padx=(0, 5))
        
        ttk.Button(utils_frame, text="📁 Open Folder", 
                  command=self.open_tool_folder).grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        ttk.Button(utils_frame, text="📋 System Info", 
                  command=self.show_system_info).grid(row=3, column=0, sticky=(tk.W, tk.E), pady=5, padx=(0, 5))
        
        ttk.Button(utils_frame, text="🔄 Update", 
                  command=self.update_tools).grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 0))
        
        utils_frame.columnconfigure(0, weight=1)
        utils_frame.columnconfigure(1, weight=1)
    
    def create_status_bar(self, parent):
        """Tạo status bar"""
        status_frame = ttk.Frame(parent)
        status_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(20, 0))
        
        self.status_var = tk.StringVar(value="Sẵn sàng")
        status_label = ttk.Label(status_frame, textvariable=self.status_var)
        status_label.grid(row=0, column=0, sticky=tk.W)
        
        # Progress bar
        self.progress_var = tk.StringVar(value="")
        progress_label = ttk.Label(status_frame, textvariable=self.progress_var)
        progress_label.grid(row=0, column=1, sticky=tk.E)
        
        status_frame.columnconfigure(1, weight=1)
    
    # Selenium Tools methods
    def open_selenium_form(self):
        """Mở form Selenium Tools"""
        try:
            self.status_var.set("Đang mở Selenium Tools...")
            subprocess.Popen([sys.executable, 'forms/selenium_form.py'])
            self.status_var.set("Selenium Tools đã mở")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở Selenium Tools: {str(e)}")
            self.status_var.set("Lỗi mở Selenium Tools")
    
    def run_selenium_examples(self):
        """Chạy ví dụ Selenium"""
        try:
            self.status_var.set("Đang chạy ví dụ Selenium...")
            result = subprocess.run([sys.executable, 'selenium_tools/example.py'], 
                                  capture_output=True, text=True)
            self.show_result("Selenium Examples", result.stdout, result.stderr)
            self.status_var.set("Ví dụ Selenium hoàn thành")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể chạy ví dụ: {str(e)}")
            self.status_var.set("Lỗi chạy ví dụ")
    
    def open_selenium_config(self):
        """Mở cấu hình Selenium"""
        try:
            config_file = 'selenium_tools/.env'
            if os.path.exists(config_file):
                os.startfile(config_file)
            else:
                messagebox.showinfo("Thông báo", "File cấu hình chưa tồn tại. Vui lòng tạo cấu hình trước.")
            self.status_var.set("Đã mở cấu hình Selenium")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở cấu hình: {str(e)}")
    
    def view_selenium_logs(self):
        """Xem logs Selenium"""
        try:
            log_file = 'selenium_tools/selenium_login.log'
            if os.path.exists(log_file):
                with open(log_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.show_result("Selenium Logs", content)
            else:
                messagebox.showinfo("Thông báo", "Không có file log nào.")
            self.status_var.set("Đã xem logs Selenium")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể đọc logs: {str(e)}")
    
    def open_selenium_docs(self):
        """Mở tài liệu Selenium"""
        try:
            doc_file = 'selenium_tools/README.md'
            if os.path.exists(doc_file):
                os.startfile(doc_file)
            else:
                messagebox.showinfo("Thông báo", "Tài liệu không tồn tại.")
            self.status_var.set("Đã mở tài liệu Selenium")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở tài liệu: {str(e)}")
    
    # Security Tools methods
    def open_security_form(self):
        """Mở form Security Tools"""
        try:
            self.status_var.set("Đang mở Security Tools...")
            subprocess.Popen([sys.executable, 'forms/security_form.py'])
            self.status_var.set("Security Tools đã mở")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở Security Tools: {str(e)}")
            self.status_var.set("Lỗi mở Security Tools")
    
    def run_penetration_tools(self):
        """Chạy Penetration Tools"""
        try:
            self.status_var.set("Đang chạy Penetration Tools...")
            subprocess.Popen([sys.executable, 'security_tools/penetration_tools.py'])
            self.status_var.set("Penetration Tools đã mở")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể chạy Penetration Tools: {str(e)}")
            self.status_var.set("Lỗi chạy Penetration Tools")
    
    def run_exploit_toolkit(self):
        """Chạy Exploit Toolkit"""
        try:
            self.status_var.set("Đang chạy Exploit Toolkit...")
            subprocess.Popen([sys.executable, 'security_tools/web_exploit_toolkit.py'])
            self.status_var.set("Exploit Toolkit đã mở")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể chạy Exploit Toolkit: {str(e)}")
            self.status_var.set("Lỗi chạy Exploit Toolkit")
    
    def view_security_results(self):
        """Xem kết quả Security"""
        try:
            import glob
            result_files = []
            result_files.extend(glob.glob("security_tools/scan_results_*.json"))
            result_files.extend(glob.glob("security_tools/penetration_test_*.json"))
            result_files.extend(glob.glob("security_tools/exploitation_results_*.json"))
            
            if result_files:
                latest_file = max(result_files, key=os.path.getctime)
                with open(latest_file, 'r', encoding='utf-8') as f:
                    import json
                    data = json.load(f)
                    self.show_result("Security Results", json.dumps(data, indent=2, ensure_ascii=False))
            else:
                messagebox.showinfo("Thông báo", "Không có file kết quả nào.")
            self.status_var.set("Đã xem kết quả Security")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể đọc kết quả: {str(e)}")
    
    def open_security_docs(self):
        """Mở tài liệu Security"""
        try:
            doc_file = 'security_tools/README_security.md'
            if os.path.exists(doc_file):
                os.startfile(doc_file)
            else:
                messagebox.showinfo("Thông báo", "Tài liệu không tồn tại.")
            self.status_var.set("Đã mở tài liệu Security")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở tài liệu: {str(e)}")
    
    # Domain Tools methods
    def open_domain_form(self):
        """Mở form Domain Tools"""
        try:
            self.status_var.set("Đang mở Domain Tools...")
            subprocess.Popen([sys.executable, 'forms/domain_form.py'])
            self.status_var.set("Domain Tools đã mở")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở Domain Tools: {str(e)}")
            self.status_var.set("Lỗi mở Domain Tools")
    
    def run_quick_domain_tools(self):
        """Chạy Quick Domain Tools"""
        try:
            self.status_var.set("Đang chạy Quick Domain Tools...")
            subprocess.Popen([sys.executable, 'domain_tools/quick_domain_ip.py'])
            self.status_var.set("Quick Domain Tools đã mở")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể chạy Quick Domain Tools: {str(e)}")
            self.status_var.set("Lỗi chạy Quick Domain Tools")
    
    def run_comprehensive_domain_scan(self):
        """Chạy Comprehensive Domain Scan"""
        try:
            self.status_var.set("Đang chạy Comprehensive Domain Scan...")
            subprocess.Popen([sys.executable, 'domain_tools/domain_ip_tool.py'])
            self.status_var.set("Comprehensive Domain Scan đã mở")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể chạy Comprehensive Domain Scan: {str(e)}")
            self.status_var.set("Lỗi chạy Comprehensive Domain Scan")
    
    def view_domain_results(self):
        """Xem kết quả Domain"""
        try:
            import glob
            result_files = glob.glob("domain_tools/domain_ip_scan_*.json")
            
            if result_files:
                latest_file = max(result_files, key=os.path.getctime)
                with open(latest_file, 'r', encoding='utf-8') as f:
                    import json
                    data = json.load(f)
                    self.show_result("Domain Results", json.dumps(data, indent=2, ensure_ascii=False))
            else:
                messagebox.showinfo("Thông báo", "Không có file kết quả nào.")
            self.status_var.set("Đã xem kết quả Domain")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể đọc kết quả: {str(e)}")
    
    def open_domain_docs(self):
        """Mở tài liệu Domain"""
        try:
            messagebox.showinfo("Thông báo", "Tài liệu Domain Tools sẽ được tạo trong phiên bản tiếp theo.")
            self.status_var.set("Tài liệu Domain chưa có")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Lỗi: {str(e)}")
    
    # Database Tools methods
    def run_database_ip_finder(self):
        """Chạy Database IP Finder"""
        try:
            self.status_var.set("Đang mở Database IP Finder...")
            subprocess.Popen([sys.executable, 'forms/database_form.py'])
            self.status_var.set("Database IP Finder đã mở")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở Database IP Finder: {str(e)}")
            self.status_var.set("Lỗi mở Database IP Finder")
    
    def run_single_website_scan(self):
        """Chạy scan 1 website"""
        try:
            website = tk.simpledialog.askstring("Single Website Scan", "Nhập URL website:")
            if website:
                self.status_var.set(f"Đang scan {website}...")
                result = subprocess.run([
                    sys.executable, 'database_ip_finder.py'
                ], input=f"1\n{website}\n3\n", capture_output=True, text=True)
                
                self.show_result("Database IP Scan Results", result.stdout, result.stderr)
                self.status_var.set("Scan hoàn thành")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể scan website: {str(e)}")
            self.status_var.set("Lỗi scan website")
    
    def run_batch_website_scan(self):
        """Chạy batch scan nhiều website"""
        try:
            websites = tk.simpledialog.askstring("Batch Website Scan", "Nhập danh sách URL (cách nhau bởi dấu phẩy):")
            if websites:
                self.status_var.set("Đang batch scan...")
                result = subprocess.run([
                    sys.executable, 'database_ip_finder.py'
                ], input=f"2\n{websites}\n3\n", capture_output=True, text=True)
                
                self.show_result("Batch Database IP Scan Results", result.stdout, result.stderr)
                self.status_var.set("Batch scan hoàn thành")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể batch scan: {str(e)}")
            self.status_var.set("Lỗi batch scan")
    
    def view_database_results(self):
        """Xem kết quả Database scan"""
        try:
            import glob
            result_files = glob.glob("database_scan_results_*.json")
            
            if result_files:
                latest_file = max(result_files, key=os.path.getctime)
                with open(latest_file, 'r', encoding='utf-8') as f:
                    import json
                    data = json.load(f)
                    self.show_result("Database Scan Results", json.dumps(data, indent=2, ensure_ascii=False))
            else:
                messagebox.showinfo("Thông báo", "Không có file kết quả nào.")
            self.status_var.set("Đã xem kết quả Database")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể đọc kết quả: {str(e)}")
    
    def open_database_docs(self):
        """Mở tài liệu Database Tools"""
        try:
            docs_text = """Database IP Finder - Documentation

Chức năng:
1. Tìm IP database từ website
2. Tìm IP database từ nhiều website

Phương pháp tìm kiếm:
- Subdomain database (db, database, mysql, postgres...)
- Source code analysis (connection strings, config)
- Error messages (500, 502, 503, 504)
- API endpoints (/api, /graphql...)
- Config files (.env, config.php...)

Cách sử dụng:
1. Chạy Database IP Finder
2. Chọn chức năng (1 hoặc 2)
3. Nhập URL website
4. Xem kết quả

Lưu ý: Chỉ sử dụng trên website của bạn hoặc có sự cho phép!
"""
            self.show_result("Database Tools Documentation", docs_text)
            self.status_var.set("Đã mở tài liệu Database")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở tài liệu: {str(e)}")
    
    # Utils methods
    def install_dependencies(self):
        """Cài đặt dependencies"""
        try:
            self.status_var.set("Đang cài đặt dependencies...")
            result = subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'selenium_tools/requirements.txt'], 
                                  capture_output=True, text=True)
            result2 = subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'security_tools/requirements_security.txt'], 
                                   capture_output=True, text=True)
            
            output = f"Selenium Dependencies:\n{result.stdout}\n\nSecurity Dependencies:\n{result2.stdout}"
            if result.stderr or result2.stderr:
                output += f"\n\nErrors:\n{result.stderr}\n{result2.stderr}"
            
            self.show_result("Install Dependencies", output)
            self.status_var.set("Dependencies đã cài đặt")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể cài đặt dependencies: {str(e)}")
            self.status_var.set("Lỗi cài đặt dependencies")
    
    def clean_logs(self):
        """Dọn dẹp logs"""
        try:
            import glob
            log_files = []
            log_files.extend(glob.glob("selenium_tools/*.log"))
            log_files.extend(glob.glob("security_tools/*.log"))
            log_files.extend(glob.glob("domain_tools/*.log"))
            
            cleaned = 0
            for log_file in log_files:
                try:
                    os.remove(log_file)
                    cleaned += 1
                except:
                    pass
            
            messagebox.showinfo("Thành công", f"Đã xóa {cleaned} file log.")
            self.status_var.set(f"Đã dọn dẹp {cleaned} file log")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể dọn dẹp logs: {str(e)}")
    
    def open_tool_folder(self):
        """Mở thư mục tool"""
        try:
            os.startfile(os.getcwd())
            self.status_var.set("Đã mở thư mục tool")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở thư mục: {str(e)}")
    
    def show_system_info(self):
        """Hiển thị thông tin hệ thống"""
        try:
            import platform
            import sys
            
            info = f"""System Information:
OS: {platform.system()} {platform.release()}
Python: {sys.version}
Architecture: {platform.architecture()[0]}
Processor: {platform.processor()}
Python Path: {sys.executable}
Current Directory: {os.getcwd()}
"""
            self.show_result("System Information", info)
            self.status_var.set("Đã hiển thị thông tin hệ thống")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lấy thông tin hệ thống: {str(e)}")
    
    def update_tools(self):
        """Cập nhật tools"""
        try:
            messagebox.showinfo("Thông báo", "Tính năng cập nhật sẽ được thêm trong phiên bản tiếp theo.")
            self.status_var.set("Tính năng cập nhật chưa có")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Lỗi: {str(e)}")
    
    # Utility methods
    def show_result(self, title, content, error=None):
        """Hiển thị kết quả trong cửa sổ mới"""
        result_window = tk.Toplevel(self.root)
        result_window.title(title)
        result_window.geometry("800x600")
        
        # Text widget
        text_widget = tk.Text(result_window, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(result_window, orient=tk.VERTICAL, command=text_widget.yview)
        text_widget.configure(yscrollcommand=scrollbar.set)
        
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Insert content
        text_widget.insert(1.0, content)
        if error:
            text_widget.insert(tk.END, f"\n\nErrors:\n{error}")
        
        text_widget.config(state=tk.DISABLED)
    
    def show_help(self):
        """Hiển thị help"""
        help_text = """Tool Management System - Help

🔐 Selenium Tools:
- Auto Login Tool: Tự động đăng nhập vào website
- Examples: Chạy các ví dụ sử dụng
- Config: Cấu hình thông tin đăng nhập
- Logs: Xem logs của các lần chạy

🔒 Security Tools:
- Security Scanner: Quét lỗ hổng bảo mật cơ bản
- Penetration Tools: Công cụ penetration testing nâng cao
- Exploit Toolkit: Khai thác lỗ hổng
- Results: Xem kết quả scan

🌐 Domain Tools:
- Domain Analysis: Phân tích domain và IP
- Quick Tools: Công cụ nhanh
- Comprehensive: Quét toàn diện
- Results: Xem kết quả phân tích

🗄️ Database Tools:
- Database IP Finder: Tìm IP database server
- Single Website: Scan 1 website
- Batch Scan: Scan nhiều website
- Results: Xem kết quả scan

🔧 Utilities:
- Install Dependencies: Cài đặt thư viện cần thiết
- Clean Logs: Dọn dẹp file log
- Open Folder: Mở thư mục tool
- System Info: Thông tin hệ thống

Lưu ý: Chỉ sử dụng các công cụ bảo mật trên website của bạn hoặc có sự cho phép!
"""
        self.show_result("Help", help_text)
    
    def show_settings(self):
        """Hiển thị settings"""
        settings_text = """Settings

Cấu hình mặc định:
- Selenium Tools: selenium_tools/
- Security Tools: security_tools/
- Domain Tools: domain_tools/
- Forms: forms/
- Utils: utils/

Để thay đổi cấu hình, chỉnh sửa các file .env trong từng thư mục tương ứng.
"""
        self.show_result("Settings", settings_text)

def main():
    """Hàm main để chạy ứng dụng"""
    root = tk.Tk()
    app = MainApplication(root)
    root.mainloop()

if __name__ == "__main__":
    main()
