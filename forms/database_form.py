"""
Database Tools Form
Form giao diện cho các công cụ Database IP Finder
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import sys
import subprocess
import threading
import json
from datetime import datetime

# Thêm đường dẫn để import từ thư mục gốc
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

class DatabaseForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Database Tools - IP Finder")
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
        title_label = ttk.Label(main_frame, text="🗄️ Database IP Finder Tools", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Notebook để tạo tabs
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Tab 1: Single Website Scan
        self.create_single_scan_tab(notebook)
        
        # Tab 2: Batch Website Scan
        self.create_batch_scan_tab(notebook)
        
        # Tab 3: Advanced Options
        self.create_advanced_tab(notebook)
        
        # Tab 4: Results
        self.create_results_tab(notebook)
        
        # Cấu hình grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
    
    def create_single_scan_tab(self, parent):
        """Tạo tab Single Website Scan"""
        single_frame = ttk.Frame(parent, padding="10")
        parent.add(single_frame, text="🔍 Single Website")
        
        # URL input
        ttk.Label(single_frame, text="Website URL:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.single_url_var = tk.StringVar(value="https://example.com")
        single_url_entry = ttk.Entry(single_frame, textvariable=self.single_url_var, width=60)
        single_url_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Checkboxes cho các loại scan
        scan_frame = ttk.LabelFrame(single_frame, text="Loại scan", padding="10")
        scan_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.scan_subdomains_var = tk.BooleanVar(value=True)
        self.scan_source_var = tk.BooleanVar(value=True)
        self.scan_errors_var = tk.BooleanVar(value=True)
        self.scan_apis_var = tk.BooleanVar(value=True)
        self.scan_configs_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(scan_frame, text="Database Subdomains", variable=self.scan_subdomains_var).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="Source Code Analysis", variable=self.scan_source_var).grid(row=0, column=1, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="Error Messages", variable=self.scan_errors_var).grid(row=1, column=0, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="API Endpoints", variable=self.scan_apis_var).grid(row=1, column=1, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="Config Files", variable=self.scan_configs_var).grid(row=2, column=0, sticky=tk.W)
        
        # Nút scan
        scan_btn = ttk.Button(single_frame, text="🔍 Start Single Scan", 
                             command=self.run_single_scan, style="Accent.TButton")
        scan_btn.grid(row=2, column=0, columnspan=2, pady=10)
        
        # Progress bar
        self.single_progress_var = tk.StringVar(value="Sẵn sàng")
        single_progress_label = ttk.Label(single_frame, textvariable=self.single_progress_var)
        single_progress_label.grid(row=3, column=0, columnspan=2, pady=5)
        
        self.single_progress_bar = ttk.Progressbar(single_frame, mode='indeterminate')
        self.single_progress_bar.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        single_frame.columnconfigure(1, weight=1)
    
    def create_batch_scan_tab(self, parent):
        """Tạo tab Batch Website Scan"""
        batch_frame = ttk.Frame(parent, padding="10")
        parent.add(batch_frame, text="📋 Batch Scan")
        
        # URLs input
        ttk.Label(batch_frame, text="Website URLs (mỗi dòng một URL):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.batch_urls_text = tk.Text(batch_frame, height=8, width=70)
        self.batch_urls_text.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        self.batch_urls_text.insert(1.0, "https://example1.com\nhttps://example2.com\nhttps://example3.com")
        
        # Checkboxes cho batch scan
        batch_scan_frame = ttk.LabelFrame(batch_frame, text="Loại scan", padding="10")
        batch_scan_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.batch_scan_subdomains_var = tk.BooleanVar(value=True)
        self.batch_scan_source_var = tk.BooleanVar(value=True)
        self.batch_scan_errors_var = tk.BooleanVar(value=False)
        self.batch_scan_apis_var = tk.BooleanVar(value=False)
        self.batch_scan_configs_var = tk.BooleanVar(value=False)
        
        ttk.Checkbutton(batch_scan_frame, text="Database Subdomains", variable=self.batch_scan_subdomains_var).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(batch_scan_frame, text="Source Code Analysis", variable=self.batch_scan_source_var).grid(row=0, column=1, sticky=tk.W)
        ttk.Checkbutton(batch_scan_frame, text="Error Messages", variable=self.batch_scan_errors_var).grid(row=1, column=0, sticky=tk.W)
        ttk.Checkbutton(batch_scan_frame, text="API Endpoints", variable=self.batch_scan_apis_var).grid(row=1, column=1, sticky=tk.W)
        ttk.Checkbutton(batch_scan_frame, text="Config Files", variable=self.batch_scan_configs_var).grid(row=2, column=0, sticky=tk.W)
        
        # Nút batch scan
        batch_scan_btn = ttk.Button(batch_frame, text="📋 Start Batch Scan", 
                                   command=self.run_batch_scan, style="Accent.TButton")
        batch_scan_btn.grid(row=3, column=0, columnspan=2, pady=10)
        
        # Progress bar
        self.batch_progress_var = tk.StringVar(value="Sẵn sàng")
        batch_progress_label = ttk.Label(batch_frame, textvariable=self.batch_progress_var)
        batch_progress_label.grid(row=4, column=0, columnspan=2, pady=5)
        
        self.batch_progress_bar = ttk.Progressbar(batch_frame, mode='indeterminate')
        self.batch_progress_bar.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        batch_frame.columnconfigure(1, weight=1)
        batch_frame.rowconfigure(1, weight=1)
    
    def create_advanced_tab(self, parent):
        """Tạo tab Advanced Options"""
        advanced_frame = ttk.Frame(parent, padding="10")
        parent.add(advanced_frame, text="⚙️ Advanced")
        
        # Timeout settings
        timeout_frame = ttk.LabelFrame(advanced_frame, text="Timeout Settings", padding="10")
        timeout_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(timeout_frame, text="Request Timeout (seconds):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.timeout_var = tk.StringVar(value="10")
        timeout_entry = ttk.Entry(timeout_frame, textvariable=self.timeout_var, width=10)
        timeout_entry.grid(row=0, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Thread settings
        thread_frame = ttk.LabelFrame(advanced_frame, text="Thread Settings", padding="10")
        thread_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(thread_frame, text="Number of Threads:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.threads_var = tk.StringVar(value="5")
        threads_entry = ttk.Entry(thread_frame, textvariable=self.threads_var, width=10)
        threads_entry.grid(row=0, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Custom subdomains
        subdomain_frame = ttk.LabelFrame(advanced_frame, text="Custom Database Subdomains", padding="10")
        subdomain_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        ttk.Label(subdomain_frame, text="Additional subdomains to check:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.custom_subdomains_text = tk.Text(subdomain_frame, height=4, width=50)
        self.custom_subdomains_text.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        self.custom_subdomains_text.insert(1.0, "custom-db\ninternal-db\nprod-db")
        
        # Save settings
        save_settings_btn = ttk.Button(advanced_frame, text="💾 Save Settings", 
                                      command=self.save_settings)
        save_settings_btn.grid(row=3, column=0, columnspan=2, pady=10)
        
        advanced_frame.columnconfigure(1, weight=1)
        advanced_frame.rowconfigure(2, weight=1)
        subdomain_frame.columnconfigure(1, weight=1)
    
    def create_results_tab(self, parent):
        """Tạo tab Results"""
        results_frame = ttk.Frame(parent, padding="10")
        parent.add(results_frame, text="📊 Results")
        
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
        
        export_btn = ttk.Button(button_frame, text="📤 Export JSON", command=self.export_results)
        export_btn.grid(row=0, column=3, padx=5)
        
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
    
    def run_single_scan(self):
        """Chạy single website scan"""
        def run_in_thread():
            try:
                url = self.single_url_var.get().strip()
                if not url:
                    messagebox.showerror("Lỗi", "Vui lòng nhập URL website!")
                    return
                
                self.single_progress_var.set("Đang scan...")
                self.single_progress_bar.start()
                
                # Tạo command để chạy database_ip_finder
                cmd = [sys.executable, 'database_ip_finder.py']
                
                # Tạo input cho subprocess
                input_data = f"1\n{url}\n3\n"
                
                result = subprocess.run(cmd, input=input_data, capture_output=True, text=True, 
                                      cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.single_progress_bar.stop()
                
                if result.returncode == 0:
                    self.single_progress_var.set("Hoàn thành!")
                    self.results_text.insert(tk.END, f"=== SINGLE SCAN RESULTS ===\n")
                    self.results_text.insert(tk.END, f"URL: {url}\n")
                    self.results_text.insert(tk.END, f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    self.results_text.insert(tk.END, f"\n{result.stdout}\n")
                    if result.stderr:
                        self.results_text.insert(tk.END, f"\nErrors:\n{result.stderr}\n")
                    self.results_text.insert(tk.END, "=" * 50 + "\n\n")
                    self.results_text.see(tk.END)
                else:
                    self.single_progress_var.set("Có lỗi xảy ra!")
                    self.results_text.insert(tk.END, f"Error running scan: {result.stderr}\n")
                    self.results_text.see(tk.END)
                
            except Exception as e:
                self.single_progress_bar.stop()
                self.single_progress_var.set("Lỗi!")
                messagebox.showerror("Lỗi", f"Không thể chạy scan: {str(e)}")
        
        threading.Thread(target=run_in_thread, daemon=True).start()
    
    def run_batch_scan(self):
        """Chạy batch website scan"""
        def run_in_thread():
            try:
                urls_text = self.batch_urls_text.get(1.0, tk.END).strip()
                if not urls_text:
                    messagebox.showerror("Lỗi", "Vui lòng nhập danh sách URL!")
                    return
                
                urls = [url.strip() for url in urls_text.split('\n') if url.strip()]
                if not urls:
                    messagebox.showerror("Lỗi", "Không có URL hợp lệ nào!")
                    return
                
                self.batch_progress_var.set(f"Đang scan {len(urls)} websites...")
                self.batch_progress_bar.start()
                
                # Tạo command để chạy database_ip_finder
                cmd = [sys.executable, 'database_ip_finder.py']
                
                # Tạo input cho subprocess
                urls_str = ','.join(urls)
                input_data = f"2\n{urls_str}\n3\n"
                
                result = subprocess.run(cmd, input=input_data, capture_output=True, text=True, 
                                      cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.batch_progress_bar.stop()
                
                if result.returncode == 0:
                    self.batch_progress_var.set("Hoàn thành!")
                    self.results_text.insert(tk.END, f"=== BATCH SCAN RESULTS ===\n")
                    self.results_text.insert(tk.END, f"URLs: {len(urls)} websites\n")
                    self.results_text.insert(tk.END, f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    self.results_text.insert(tk.END, f"\n{result.stdout}\n")
                    if result.stderr:
                        self.results_text.insert(tk.END, f"\nErrors:\n{result.stderr}\n")
                    self.results_text.insert(tk.END, "=" * 50 + "\n\n")
                    self.results_text.see(tk.END)
                else:
                    self.batch_progress_var.set("Có lỗi xảy ra!")
                    self.results_text.insert(tk.END, f"Error running batch scan: {result.stderr}\n")
                    self.results_text.see(tk.END)
                
            except Exception as e:
                self.batch_progress_bar.stop()
                self.batch_progress_var.set("Lỗi!")
                messagebox.showerror("Lỗi", f"Không thể chạy batch scan: {str(e)}")
        
        threading.Thread(target=run_in_thread, daemon=True).start()
    
    def save_settings(self):
        """Lưu cài đặt"""
        try:
            settings = {
                'timeout': self.timeout_var.get(),
                'threads': self.threads_var.get(),
                'custom_subdomains': self.custom_subdomains_text.get(1.0, tk.END).strip(),
                'scan_options': {
                    'subdomains': self.scan_subdomains_var.get(),
                    'source': self.scan_source_var.get(),
                    'errors': self.scan_errors_var.get(),
                    'apis': self.scan_apis_var.get(),
                    'configs': self.scan_configs_var.get()
                }
            }
            
            with open('database_settings.json', 'w', encoding='utf-8') as f:
                json.dump(settings, f, indent=2, ensure_ascii=False)
            
            messagebox.showinfo("Thành công", "Đã lưu cài đặt!")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu cài đặt: {str(e)}")
    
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
    
    def export_results(self):
        """Export kết quả ra JSON"""
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
            )
            if filename:
                # Tạo JSON từ kết quả text
                results_data = {
                    'timestamp': datetime.now().isoformat(),
                    'results': self.results_text.get(1.0, tk.END)
                }
                
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(results_data, f, indent=2, ensure_ascii=False)
                messagebox.showinfo("Thành công", f"Đã export kết quả ra {filename}")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể export file: {str(e)}")

def main():
    """Hàm main để chạy form"""
    root = tk.Tk()
    app = DatabaseForm(root)
    root.mainloop()

if __name__ == "__main__":
    main()
