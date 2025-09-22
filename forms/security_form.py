"""
Security Tools Form
Form giao diện cho các công cụ bảo mật
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import sys
import subprocess
import threading

# Thêm đường dẫn để import từ thư mục security_tools
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'security_tools'))

class SecurityForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Security Tools - Penetration Testing")
        self.root.geometry("800x700")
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
        title_label = ttk.Label(main_frame, text="🔒 Security & Penetration Testing Tools", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Notebook để tạo tabs
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Tab 1: Security Scanner
        self.create_scanner_tab(notebook)
        
        # Tab 2: Penetration Tools
        self.create_penetration_tab(notebook)
        
        # Tab 3: Exploit Toolkit
        self.create_exploit_tab(notebook)
        
        # Tab 4: Kết quả
        self.create_results_tab(notebook)
        
        # Cấu hình grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
    
    def create_scanner_tab(self, parent):
        """Tạo tab Security Scanner"""
        scanner_frame = ttk.Frame(parent, padding="10")
        parent.add(scanner_frame, text="🔍 Security Scanner")
        
        # Target URL
        ttk.Label(scanner_frame, text="Target URL:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.scanner_url_var = tk.StringVar(value="http://localhost:8000")
        scanner_url_entry = ttk.Entry(scanner_frame, textvariable=self.scanner_url_var, width=60)
        scanner_url_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Delay
        ttk.Label(scanner_frame, text="Delay (giây):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.scanner_delay_var = tk.StringVar(value="1")
        scanner_delay_entry = ttk.Entry(scanner_frame, textvariable=self.scanner_delay_var, width=10)
        scanner_delay_entry.grid(row=1, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Threads
        ttk.Label(scanner_frame, text="Threads:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.scanner_threads_var = tk.StringVar(value="5")
        scanner_threads_entry = ttk.Entry(scanner_frame, textvariable=self.scanner_threads_var, width=10)
        scanner_threads_entry.grid(row=2, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Checkboxes cho các loại scan
        scan_frame = ttk.LabelFrame(scanner_frame, text="Loại scan", padding="10")
        scan_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.scan_sql_var = tk.BooleanVar(value=True)
        self.scan_xss_var = tk.BooleanVar(value=True)
        self.scan_dirs_var = tk.BooleanVar(value=True)
        self.scan_headers_var = tk.BooleanVar(value=True)
        self.scan_ssl_var = tk.BooleanVar(value=True)
        self.scan_brute_var = tk.BooleanVar(value=False)
        
        ttk.Checkbutton(scan_frame, text="SQL Injection", variable=self.scan_sql_var).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="XSS", variable=self.scan_xss_var).grid(row=0, column=1, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="Directory Enumeration", variable=self.scan_dirs_var).grid(row=1, column=0, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="Security Headers", variable=self.scan_headers_var).grid(row=1, column=1, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="SSL/TLS", variable=self.scan_ssl_var).grid(row=2, column=0, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="Brute Force", variable=self.scan_brute_var).grid(row=2, column=1, sticky=tk.W)
        
        # Nút chạy scanner
        run_scanner_btn = ttk.Button(scanner_frame, text="🚀 Chạy Security Scanner", 
                                    command=self.run_scanner, style="Accent.TButton")
        run_scanner_btn.grid(row=4, column=0, columnspan=2, pady=10)
        
        scanner_frame.columnconfigure(1, weight=1)
    
    def create_penetration_tab(self, parent):
        """Tạo tab Penetration Tools"""
        penetration_frame = ttk.Frame(parent, padding="10")
        parent.add(penetration_frame, text="💀 Penetration Tools")
        
        # Target URL
        ttk.Label(penetration_frame, text="Target URL:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.pen_url_var = tk.StringVar(value="http://localhost:8000")
        pen_url_entry = ttk.Entry(penetration_frame, textvariable=self.pen_url_var, width=60)
        pen_url_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Delay
        ttk.Label(penetration_frame, text="Delay (giây):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.pen_delay_var = tk.StringVar(value="0.5")
        pen_delay_entry = ttk.Entry(penetration_frame, textvariable=self.pen_delay_var, width=10)
        pen_delay_entry.grid(row=1, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Checkboxes cho các loại test
        test_frame = ttk.LabelFrame(penetration_frame, text="Loại test", padding="10")
        test_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.test_port_var = tk.BooleanVar(value=True)
        self.test_subdomain_var = tk.BooleanVar(value=True)
        self.test_sql_adv_var = tk.BooleanVar(value=True)
        self.test_cmd_var = tk.BooleanVar(value=True)
        self.test_lfi_var = tk.BooleanVar(value=True)
        self.test_xss_adv_var = tk.BooleanVar(value=True)
        self.test_csrf_var = tk.BooleanVar(value=True)
        self.test_session_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(test_frame, text="Port Scan", variable=self.test_port_var).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(test_frame, text="Subdomain Enum", variable=self.test_subdomain_var).grid(row=0, column=1, sticky=tk.W)
        ttk.Checkbutton(test_frame, text="Advanced SQLi", variable=self.test_sql_adv_var).grid(row=1, column=0, sticky=tk.W)
        ttk.Checkbutton(test_frame, text="Command Injection", variable=self.test_cmd_var).grid(row=1, column=1, sticky=tk.W)
        ttk.Checkbutton(test_frame, text="File Inclusion", variable=self.test_lfi_var).grid(row=2, column=0, sticky=tk.W)
        ttk.Checkbutton(test_frame, text="Advanced XSS", variable=self.test_xss_adv_var).grid(row=2, column=1, sticky=tk.W)
        ttk.Checkbutton(test_frame, text="CSRF Test", variable=self.test_csrf_var).grid(row=3, column=0, sticky=tk.W)
        ttk.Checkbutton(test_frame, text="Session Test", variable=self.test_session_var).grid(row=3, column=1, sticky=tk.W)
        
        # Nút chạy penetration test
        run_pen_btn = ttk.Button(penetration_frame, text="💀 Chạy Penetration Test", 
                                command=self.run_penetration, style="Accent.TButton")
        run_pen_btn.grid(row=3, column=0, columnspan=2, pady=10)
        
        penetration_frame.columnconfigure(1, weight=1)
    
    def create_exploit_tab(self, parent):
        """Tạo tab Exploit Toolkit"""
        exploit_frame = ttk.Frame(parent, padding="10")
        parent.add(exploit_frame, text="⚡ Exploit Toolkit")
        
        # Target URL
        ttk.Label(exploit_frame, text="Target URL:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.exploit_url_var = tk.StringVar(value="http://localhost:8000")
        exploit_url_entry = ttk.Entry(exploit_frame, textvariable=self.exploit_url_var, width=60)
        exploit_url_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Delay
        ttk.Label(exploit_frame, text="Delay (giây):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.exploit_delay_var = tk.StringVar(value="1")
        exploit_delay_entry = ttk.Entry(exploit_frame, textvariable=self.exploit_delay_var, width=10)
        exploit_delay_entry.grid(row=1, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Threads
        ttk.Label(exploit_frame, text="Threads:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.exploit_threads_var = tk.StringVar(value="10")
        exploit_threads_entry = ttk.Entry(exploit_frame, textvariable=self.exploit_threads_var, width=10)
        exploit_threads_entry.grid(row=2, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Checkboxes cho các loại exploit
        exploit_check_frame = ttk.LabelFrame(exploit_frame, text="Loại exploit", padding="10")
        exploit_check_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.exploit_sql_var = tk.BooleanVar(value=True)
        self.exploit_xss_var = tk.BooleanVar(value=True)
        self.exploit_upload_var = tk.BooleanVar(value=True)
        self.exploit_traversal_var = tk.BooleanVar(value=True)
        self.exploit_brute_var = tk.BooleanVar(value=False)
        
        ttk.Checkbutton(exploit_check_frame, text="SQL Injection Exploit", variable=self.exploit_sql_var).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(exploit_check_frame, text="XSS Exploit", variable=self.exploit_xss_var).grid(row=0, column=1, sticky=tk.W)
        ttk.Checkbutton(exploit_check_frame, text="File Upload", variable=self.exploit_upload_var).grid(row=1, column=0, sticky=tk.W)
        ttk.Checkbutton(exploit_check_frame, text="Directory Traversal", variable=self.exploit_traversal_var).grid(row=1, column=1, sticky=tk.W)
        ttk.Checkbutton(exploit_check_frame, text="Brute Force", variable=self.exploit_brute_var).grid(row=2, column=0, sticky=tk.W)
        
        # Nút chạy exploit
        run_exploit_btn = ttk.Button(exploit_frame, text="⚡ Chạy Exploit Toolkit", 
                                    command=self.run_exploit, style="Accent.TButton")
        run_exploit_btn.grid(row=4, column=0, columnspan=2, pady=10)
        
        exploit_frame.columnconfigure(1, weight=1)
    
    def create_results_tab(self, parent):
        """Tạo tab kết quả"""
        results_frame = ttk.Frame(parent, padding="10")
        parent.add(results_frame, text="📊 Kết quả")
        
        # Text widget để hiển thị kết quả
        self.results_text = tk.Text(results_frame, height=25, width=80, wrap=tk.WORD)
        results_scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_text.yview)
        self.results_text.configure(yscrollcommand=results_scrollbar.set)
        
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        results_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Frame cho các nút
        button_frame = ttk.Frame(results_frame)
        button_frame.grid(row=1, column=0, columnspan=2, pady=10)
        
        # Các nút
        clear_btn = ttk.Button(button_frame, text="🗑️ Clear", command=self.clear_results)
        clear_btn.grid(row=0, column=0, padx=5)
        
        save_btn = ttk.Button(button_frame, text="💾 Save Results", command=self.save_results)
        save_btn.grid(row=0, column=1, padx=5)
        
        load_btn = ttk.Button(button_frame, text="📂 Load Results", command=self.load_results)
        load_btn.grid(row=0, column=2, padx=5)
        
        refresh_btn = ttk.Button(button_frame, text="🔄 Refresh", command=self.refresh_results)
        refresh_btn.grid(row=0, column=3, padx=5)
        
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
    
    def run_scanner(self):
        """Chạy Security Scanner"""
        def run_in_thread():
            try:
                self.results_text.insert(tk.END, f"🔍 Starting Security Scanner for: {self.scanner_url_var.get()}\n")
                self.results_text.see(tk.END)
                
                result = subprocess.run([
                    'python', 'security_tools/security_scanner.py'
                ], input=f"{self.scanner_url_var.get()}\n{self.scanner_delay_var.get()}\n{self.scanner_threads_var.get()}\n", 
                capture_output=True, text=True, cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.results_text.insert(tk.END, f"\n📊 Scanner Results:\n{result.stdout}\n")
                if result.stderr:
                    self.results_text.insert(tk.END, f"\n❌ Errors:\n{result.stderr}\n")
                self.results_text.see(tk.END)
                
            except Exception as e:
                self.results_text.insert(tk.END, f"\n❌ Error running scanner: {str(e)}\n")
                self.results_text.see(tk.END)
        
        threading.Thread(target=run_in_thread, daemon=True).start()
    
    def run_penetration(self):
        """Chạy Penetration Tools"""
        def run_in_thread():
            try:
                self.results_text.insert(tk.END, f"💀 Starting Penetration Test for: {self.pen_url_var.get()}\n")
                self.results_text.see(tk.END)
                
                result = subprocess.run([
                    'python', 'security_tools/penetration_tools.py'
                ], input=f"{self.pen_url_var.get()}\n{self.pen_delay_var.get()}\n", 
                capture_output=True, text=True, cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.results_text.insert(tk.END, f"\n📊 Penetration Test Results:\n{result.stdout}\n")
                if result.stderr:
                    self.results_text.insert(tk.END, f"\n❌ Errors:\n{result.stderr}\n")
                self.results_text.see(tk.END)
                
            except Exception as e:
                self.results_text.insert(tk.END, f"\n❌ Error running penetration test: {str(e)}\n")
                self.results_text.see(tk.END)
        
        threading.Thread(target=run_in_thread, daemon=True).start()
    
    def run_exploit(self):
        """Chạy Exploit Toolkit"""
        def run_in_thread():
            try:
                self.results_text.insert(tk.END, f"⚡ Starting Exploit Toolkit for: {self.exploit_url_var.get()}\n")
                self.results_text.see(tk.END)
                
                result = subprocess.run([
                    'python', 'security_tools/web_exploit_toolkit.py',
                    self.exploit_url_var.get(),
                    '-d', self.exploit_delay_var.get(),
                    '--threads', self.exploit_threads_var.get()
                ], capture_output=True, text=True, cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.results_text.insert(tk.END, f"\n📊 Exploit Results:\n{result.stdout}\n")
                if result.stderr:
                    self.results_text.insert(tk.END, f"\n❌ Errors:\n{result.stderr}\n")
                self.results_text.see(tk.END)
                
            except Exception as e:
                self.results_text.insert(tk.END, f"\n❌ Error running exploit toolkit: {str(e)}\n")
                self.results_text.see(tk.END)
        
        threading.Thread(target=run_in_thread, daemon=True).start()
    
    def clear_results(self):
        """Clear kết quả"""
        self.results_text.delete(1.0, tk.END)
    
    def save_results(self):
        """Lưu kết quả"""
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(self.results_text.get(1.0, tk.END))
                messagebox.showinfo("Thành công", f"Đã lưu kết quả vào {filename}")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu file: {str(e)}")
    
    def load_results(self):
        """Load kết quả"""
        try:
            filename = filedialog.askopenfilename(
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            if filename:
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.results_text.delete(1.0, tk.END)
                self.results_text.insert(1.0, content)
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể load file: {str(e)}")
    
    def refresh_results(self):
        """Refresh kết quả"""
        # Tìm các file kết quả mới nhất
        import glob
        result_files = []
        result_files.extend(glob.glob("security_tools/scan_results_*.json"))
        result_files.extend(glob.glob("security_tools/penetration_test_*.json"))
        result_files.extend(glob.glob("security_tools/exploitation_results_*.json"))
        
        if result_files:
            latest_file = max(result_files, key=os.path.getctime)
            try:
                with open(latest_file, 'r', encoding='utf-8') as f:
                    import json
                    data = json.load(f)
                    self.results_text.delete(1.0, tk.END)
                    self.results_text.insert(1.0, json.dumps(data, indent=2, ensure_ascii=False))
            except Exception as e:
                self.results_text.insert(tk.END, f"Error loading {latest_file}: {str(e)}\n")
        else:
            self.results_text.insert(tk.END, "No result files found.\n")

def main():
    """Hàm main để chạy form"""
    root = tk.Tk()
    app = SecurityForm(root)
    root.mainloop()

if __name__ == "__main__":
    main()
