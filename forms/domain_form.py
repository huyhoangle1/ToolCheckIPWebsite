"""
Domain Tools Form
Form giao diện cho các công cụ domain và IP
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import sys
import subprocess
import threading

# Thêm đường dẫn để import từ thư mục domain_tools
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'domain_tools'))

class DomainForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Domain Tools - IP & Domain Analysis")
        self.root.geometry("700x600")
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
        title_label = ttk.Label(main_frame, text="🌐 Domain & IP Analysis Tools", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Notebook để tạo tabs
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Tab 1: Domain to IP
        self.create_domain_to_ip_tab(notebook)
        
        # Tab 2: IP to Domain
        self.create_ip_to_domain_tab(notebook)
        
        # Tab 3: Comprehensive Scan
        self.create_comprehensive_tab(notebook)
        
        # Tab 4: Batch Processing
        self.create_batch_tab(notebook)
        
        # Tab 5: Results
        self.create_results_tab(notebook)
        
        # Cấu hình grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
    
    def create_domain_to_ip_tab(self, parent):
        """Tạo tab Domain to IP"""
        domain_frame = ttk.Frame(parent, padding="10")
        parent.add(domain_frame, text="🔍 Domain → IP")
        
        # Domain input
        ttk.Label(domain_frame, text="Domain:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.domain_var = tk.StringVar(value="google.com")
        domain_entry = ttk.Entry(domain_frame, textvariable=self.domain_var, width=50)
        domain_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Nút resolve
        resolve_btn = ttk.Button(domain_frame, text="🔍 Resolve Domain", 
                                command=self.resolve_domain, style="Accent.TButton")
        resolve_btn.grid(row=1, column=0, columnspan=2, pady=10)
        
        # Kết quả
        ttk.Label(domain_frame, text="Kết quả:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.domain_result_text = tk.Text(domain_frame, height=8, width=60, wrap=tk.WORD)
        domain_scrollbar = ttk.Scrollbar(domain_frame, orient=tk.VERTICAL, command=self.domain_result_text.yview)
        self.domain_result_text.configure(yscrollcommand=domain_scrollbar.set)
        
        self.domain_result_text.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        domain_scrollbar.grid(row=3, column=2, sticky=(tk.N, tk.S))
        
        domain_frame.columnconfigure(1, weight=1)
        domain_frame.rowconfigure(3, weight=1)
    
    def create_ip_to_domain_tab(self, parent):
        """Tạo tab IP to Domain"""
        ip_frame = ttk.Frame(parent, padding="10")
        parent.add(ip_frame, text="🔄 IP → Domain")
        
        # IP input
        ttk.Label(ip_frame, text="IP Address:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.ip_var = tk.StringVar(value="8.8.8.8")
        ip_entry = ttk.Entry(ip_frame, textvariable=self.ip_var, width=50)
        ip_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Nút reverse resolve
        reverse_btn = ttk.Button(ip_frame, text="🔄 Reverse Resolve", 
                                command=self.reverse_resolve, style="Accent.TButton")
        reverse_btn.grid(row=1, column=0, columnspan=2, pady=10)
        
        # Nút lấy thông tin IP
        info_btn = ttk.Button(ip_frame, text="📍 Get IP Info", 
                             command=self.get_ip_info)
        info_btn.grid(row=2, column=0, columnspan=2, pady=5)
        
        # Kết quả
        ttk.Label(ip_frame, text="Kết quả:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.ip_result_text = tk.Text(ip_frame, height=8, width=60, wrap=tk.WORD)
        ip_scrollbar = ttk.Scrollbar(ip_frame, orient=tk.VERTICAL, command=self.ip_result_text.yview)
        self.ip_result_text.configure(yscrollcommand=ip_scrollbar.set)
        
        self.ip_result_text.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        ip_scrollbar.grid(row=4, column=2, sticky=(tk.N, tk.S))
        
        ip_frame.columnconfigure(1, weight=1)
        ip_frame.rowconfigure(4, weight=1)
    
    def create_comprehensive_tab(self, parent):
        """Tạo tab Comprehensive Scan"""
        comp_frame = ttk.Frame(parent, padding="10")
        parent.add(comp_frame, text="🔬 Comprehensive Scan")
        
        # Target input
        ttk.Label(comp_frame, text="Target (Domain/IP):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.comp_target_var = tk.StringVar(value="google.com")
        comp_target_entry = ttk.Entry(comp_frame, textvariable=self.comp_target_var, width=50)
        comp_target_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Checkboxes cho các loại scan
        scan_frame = ttk.LabelFrame(comp_frame, text="Loại scan", padding="10")
        scan_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.scan_dns_var = tk.BooleanVar(value=True)
        self.scan_whois_var = tk.BooleanVar(value=True)
        self.scan_geo_var = tk.BooleanVar(value=True)
        self.scan_ports_var = tk.BooleanVar(value=True)
        self.scan_subdomains_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(scan_frame, text="DNS Records", variable=self.scan_dns_var).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="WHOIS Info", variable=self.scan_whois_var).grid(row=0, column=1, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="Geolocation", variable=self.scan_geo_var).grid(row=1, column=0, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="Port Scan", variable=self.scan_ports_var).grid(row=1, column=1, sticky=tk.W)
        ttk.Checkbutton(scan_frame, text="Subdomain Enum", variable=self.scan_subdomains_var).grid(row=2, column=0, sticky=tk.W)
        
        # Nút chạy comprehensive scan
        comp_scan_btn = ttk.Button(comp_frame, text="🔬 Run Comprehensive Scan", 
                                  command=self.run_comprehensive_scan, style="Accent.TButton")
        comp_scan_btn.grid(row=2, column=0, columnspan=2, pady=10)
        
        # Kết quả
        ttk.Label(comp_frame, text="Kết quả:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.comp_result_text = tk.Text(comp_frame, height=10, width=60, wrap=tk.WORD)
        comp_scrollbar = ttk.Scrollbar(comp_frame, orient=tk.VERTICAL, command=self.comp_result_text.yview)
        self.comp_result_text.configure(yscrollcommand=comp_scrollbar.set)
        
        self.comp_result_text.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        comp_scrollbar.grid(row=4, column=2, sticky=(tk.N, tk.S))
        
        comp_frame.columnconfigure(1, weight=1)
        comp_frame.rowconfigure(4, weight=1)
    
    def create_batch_tab(self, parent):
        """Tạo tab Batch Processing"""
        batch_frame = ttk.Frame(parent, padding="10")
        parent.add(batch_frame, text="📦 Batch Processing")
        
        # Batch domains
        ttk.Label(batch_frame, text="Domains (mỗi dòng một domain):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.batch_domains_text = tk.Text(batch_frame, height=6, width=50)
        self.batch_domains_text.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        self.batch_domains_text.insert(1.0, "google.com\nfacebook.com\ngithub.com\nstackoverflow.com")
        
        # Nút batch domain to IP
        batch_domain_btn = ttk.Button(batch_frame, text="🔍 Batch Domain → IP", 
                                     command=self.batch_domain_to_ip, style="Accent.TButton")
        batch_domain_btn.grid(row=2, column=0, pady=10)
        
        # Batch IPs
        ttk.Label(batch_frame, text="IPs (mỗi dòng một IP):").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.batch_ips_text = tk.Text(batch_frame, height=6, width=50)
        self.batch_ips_text.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        self.batch_ips_text.insert(1.0, "8.8.8.8\n1.1.1.1\n208.67.222.222\n9.9.9.9")
        
        # Nút batch IP to domain
        batch_ip_btn = ttk.Button(batch_frame, text="🔄 Batch IP → Domain", 
                                 command=self.batch_ip_to_domain)
        batch_ip_btn.grid(row=5, column=0, pady=10)
        
        # Kết quả batch
        ttk.Label(batch_frame, text="Kết quả:").grid(row=6, column=0, sticky=tk.W, pady=5)
        self.batch_result_text = tk.Text(batch_frame, height=8, width=60, wrap=tk.WORD)
        batch_scrollbar = ttk.Scrollbar(batch_frame, orient=tk.VERTICAL, command=self.batch_result_text.yview)
        self.batch_result_text.configure(yscrollcommand=batch_scrollbar.set)
        
        self.batch_result_text.grid(row=7, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        batch_scrollbar.grid(row=7, column=2, sticky=(tk.N, tk.S))
        
        batch_frame.columnconfigure(1, weight=1)
        batch_frame.rowconfigure(7, weight=1)
    
    def create_results_tab(self, parent):
        """Tạo tab Results"""
        results_frame = ttk.Frame(parent, padding="10")
        parent.add(results_frame, text="📊 Results")
        
        # Text widget để hiển thị kết quả
        self.results_text = tk.Text(results_frame, height=20, width=70, wrap=tk.WORD)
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
        
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
    
    def resolve_domain(self):
        """Resolve domain to IP"""
        def run_in_thread():
            try:
                domain = self.domain_var.get().strip()
                if not domain:
                    self.domain_result_text.insert(tk.END, "❌ Vui lòng nhập domain!\n")
                    return
                
                self.domain_result_text.insert(tk.END, f"🔍 Resolving {domain}...\n")
                self.domain_result_text.see(tk.END)
                
                result = subprocess.run([
                    'python', 'domain_tools/quick_domain_ip.py'
                ], input=f"1\n{domain}\n6\n", capture_output=True, text=True, 
                cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.domain_result_text.insert(tk.END, f"\n📊 Results:\n{result.stdout}\n")
                if result.stderr:
                    self.domain_result_text.insert(tk.END, f"\n❌ Errors:\n{result.stderr}\n")
                self.domain_result_text.see(tk.END)
                
            except Exception as e:
                self.domain_result_text.insert(tk.END, f"\n❌ Error: {str(e)}\n")
                self.domain_result_text.see(tk.END)
        
        threading.Thread(target=run_in_thread, daemon=True).start()
    
    def reverse_resolve(self):
        """Reverse resolve IP to domain"""
        def run_in_thread():
            try:
                ip = self.ip_var.get().strip()
                if not ip:
                    self.ip_result_text.insert(tk.END, "❌ Vui lòng nhập IP!\n")
                    return
                
                self.ip_result_text.insert(tk.END, f"🔄 Reverse resolving {ip}...\n")
                self.ip_result_text.see(tk.END)
                
                result = subprocess.run([
                    'python', 'domain_tools/quick_domain_ip.py'
                ], input=f"2\n{ip}\n6\n", capture_output=True, text=True, 
                cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.ip_result_text.insert(tk.END, f"\n📊 Results:\n{result.stdout}\n")
                if result.stderr:
                    self.ip_result_text.insert(tk.END, f"\n❌ Errors:\n{result.stderr}\n")
                self.ip_result_text.see(tk.END)
                
            except Exception as e:
                self.ip_result_text.insert(tk.END, f"\n❌ Error: {str(e)}\n")
                self.ip_result_text.see(tk.END)
        
        threading.Thread(target=run_in_thread, daemon=True).start()
    
    def get_ip_info(self):
        """Get IP information"""
        def run_in_thread():
            try:
                ip = self.ip_var.get().strip()
                if not ip:
                    self.ip_result_text.insert(tk.END, "❌ Vui lòng nhập IP!\n")
                    return
                
                self.ip_result_text.insert(tk.END, f"📍 Getting info for {ip}...\n")
                self.ip_result_text.see(tk.END)
                
                result = subprocess.run([
                    'python', 'domain_tools/quick_domain_ip.py'
                ], input=f"3\n{ip}\n6\n", capture_output=True, text=True, 
                cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.ip_result_text.insert(tk.END, f"\n📊 Results:\n{result.stdout}\n")
                if result.stderr:
                    self.ip_result_text.insert(tk.END, f"\n❌ Errors:\n{result.stderr}\n")
                self.ip_result_text.see(tk.END)
                
            except Exception as e:
                self.ip_result_text.insert(tk.END, f"\n❌ Error: {str(e)}\n")
                self.ip_result_text.see(tk.END)
        
        threading.Thread(target=run_in_thread, daemon=True).start()
    
    def run_comprehensive_scan(self):
        """Run comprehensive scan"""
        def run_in_thread():
            try:
                target = self.comp_target_var.get().strip()
                if not target:
                    self.comp_result_text.insert(tk.END, "❌ Vui lòng nhập target!\n")
                    return
                
                self.comp_result_text.insert(tk.END, f"🔬 Starting comprehensive scan for {target}...\n")
                self.comp_result_text.see(tk.END)
                
                result = subprocess.run([
                    'python', 'domain_tools/domain_ip_tool.py'
                ], input=f"3\n{target}\n5\n", capture_output=True, text=True, 
                cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.comp_result_text.insert(tk.END, f"\n📊 Results:\n{result.stdout}\n")
                if result.stderr:
                    self.comp_result_text.insert(tk.END, f"\n❌ Errors:\n{result.stderr}\n")
                self.comp_result_text.see(tk.END)
                
            except Exception as e:
                self.comp_result_text.insert(tk.END, f"\n❌ Error: {str(e)}\n")
                self.comp_result_text.see(tk.END)
        
        threading.Thread(target=run_in_thread, daemon=True).start()
    
    def batch_domain_to_ip(self):
        """Batch domain to IP"""
        def run_in_thread():
            try:
                domains_text = self.batch_domains_text.get(1.0, tk.END).strip()
                if not domains_text:
                    self.batch_result_text.insert(tk.END, "❌ Vui lòng nhập danh sách domain!\n")
                    return
                
                domains = [d.strip() for d in domains_text.split('\n') if d.strip()]
                domains_str = ','.join(domains)
                
                self.batch_result_text.insert(tk.END, f"🔍 Batch resolving {len(domains)} domains...\n")
                self.batch_result_text.see(tk.END)
                
                result = subprocess.run([
                    'python', 'domain_tools/quick_domain_ip.py'
                ], input=f"4\n{domains_str}\n6\n", capture_output=True, text=True, 
                cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.batch_result_text.insert(tk.END, f"\n📊 Results:\n{result.stdout}\n")
                if result.stderr:
                    self.batch_result_text.insert(tk.END, f"\n❌ Errors:\n{result.stderr}\n")
                self.batch_result_text.see(tk.END)
                
            except Exception as e:
                self.batch_result_text.insert(tk.END, f"\n❌ Error: {str(e)}\n")
                self.batch_result_text.see(tk.END)
        
        threading.Thread(target=run_in_thread, daemon=True).start()
    
    def batch_ip_to_domain(self):
        """Batch IP to domain"""
        def run_in_thread():
            try:
                ips_text = self.batch_ips_text.get(1.0, tk.END).strip()
                if not ips_text:
                    self.batch_result_text.insert(tk.END, "❌ Vui lòng nhập danh sách IP!\n")
                    return
                
                ips = [ip.strip() for ip in ips_text.split('\n') if ip.strip()]
                ips_str = ','.join(ips)
                
                self.batch_result_text.insert(tk.END, f"🔄 Batch reverse resolving {len(ips)} IPs...\n")
                self.batch_result_text.see(tk.END)
                
                result = subprocess.run([
                    'python', 'domain_tools/quick_domain_ip.py'
                ], input=f"5\n{ips_str}\n6\n", capture_output=True, text=True, 
                cwd=os.path.dirname(os.path.dirname(__file__)))
                
                self.batch_result_text.insert(tk.END, f"\n📊 Results:\n{result.stdout}\n")
                if result.stderr:
                    self.batch_result_text.insert(tk.END, f"\n❌ Errors:\n{result.stderr}\n")
                self.batch_result_text.see(tk.END)
                
            except Exception as e:
                self.batch_result_text.insert(tk.END, f"\n❌ Error: {str(e)}\n")
                self.batch_result_text.see(tk.END)
        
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

def main():
    """Hàm main để chạy form"""
    root = tk.Tk()
    app = DomainForm(root)
    root.mainloop()

if __name__ == "__main__":
    main()
