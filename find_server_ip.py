"""
Find Server IP Tool
Tool tìm IP thực của máy chủ website, bypass CDN/proxy
"""

import socket
import requests
import sys
import os
from urllib.parse import urlparse
from datetime import datetime
import subprocess
import platform

# Fix Unicode encoding for Windows console
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

class ServerIPFinder:
    """Tool tìm IP thực của server"""
    
    def __init__(self):
        self.server_ips = []
    
    def find_server_ip(self, domain):
        """Tìm IP thực của server"""
        clean_domain = self.extract_domain_from_url(domain)
        if not clean_domain:
            print("[ERROR] Domain khong hop le")
            return []

        print(f"[INFO] Finding server IP for: {clean_domain}")
        print("=" * 60)
        
        # 1. DNS Resolution - Multiple methods
        dns_ips = self.get_all_dns_ips(clean_domain)
        
        # 2. HTTP Headers Analysis
        header_ips = self.analyze_http_headers(clean_domain)
        
        # 3. Error Page Analysis
        error_ips = self.analyze_error_pages(clean_domain)
        
        # 4. Subdomain Enumeration
        subdomain_ips = self.enumerate_subdomains(clean_domain)
        
        # 5. Port Scanning
        port_ips = self.scan_common_ports(clean_domain)
        
        # 6. Traceroute Analysis
        trace_ips = self.analyze_traceroute(clean_domain)
        
        # 7. WHOIS Analysis
        whois_ips = self.analyze_whois(clean_domain)
        
        # Combine all results
        all_ips = []
        all_ips.extend(dns_ips)
        all_ips.extend(header_ips)
        all_ips.extend(error_ips)
        all_ips.extend(subdomain_ips)
        all_ips.extend(port_ips)
        all_ips.extend(trace_ips)
        all_ips.extend(whois_ips)
        
        # Remove duplicates and filter
        unique_ips = list(set(all_ips))
        server_ips = self.filter_server_ips(unique_ips, clean_domain)
        
        print(f"\n[RESULT] Server IPs found:")
        for i, ip in enumerate(server_ips, 1):
            print(f"  {i}. {ip}")
        
        return server_ips
    
    def extract_domain_from_url(self, url_or_domain):
        """Trích xuất domain từ URL hoặc domain"""
        if not url_or_domain:
            return None
        text = url_or_domain.strip()
        if text.startswith(('http://', 'https://')):
            parsed = urlparse(text)
            host = parsed.netloc
        else:
            host = text
        if '/' in host:
            host = host.split('/')[0]
        if ':' in host:
            host = host.split(':')[0]
        host = host.strip().strip('.')
        return host or None
    
    def get_all_dns_ips(self, domain):
        """Lấy tất cả IP từ DNS"""
        print(f"[DNS] Resolving {domain}...")
        ips = []
        
        try:
            # Method 1: getaddrinfo
            addrinfos = socket.getaddrinfo(domain, None, family=socket.AF_INET)
            for ai in addrinfos:
                ip = ai[4][0]
                if ip not in ips:
                    ips.append(ip)
                    print(f"  A Record: {ip}")
        except Exception as e:
            print(f"  [ERROR] getaddrinfo failed: {e}")
        
        try:
            # Method 2: gethostbyname
            ip = socket.gethostbyname(domain)
            if ip not in ips:
                ips.append(ip)
                print(f"  gethostbyname: {ip}")
        except Exception as e:
            print(f"  [ERROR] gethostbyname failed: {e}")
        
        try:
            # Method 3: gethostbyname_ex
            hostname, aliases, addresses = socket.gethostbyname_ex(domain)
            for ip in addresses:
                if ip not in ips:
                    ips.append(ip)
                    print(f"  gethostbyname_ex: {ip}")
        except Exception as e:
            print(f"  [ERROR] gethostbyname_ex failed: {e}")
        
        return ips
    
    def analyze_http_headers(self, domain):
        """Phân tích HTTP headers để tìm IP"""
        print(f"[HEADERS] Analyzing HTTP headers...")
        ips = []
        
        urls = [
            f"https://{domain}",
            f"http://{domain}",
            f"https://www.{domain}",
            f"http://www.{domain}"
        ]
        
        for url in urls:
            try:
                response = requests.get(url, timeout=10, allow_redirects=True)
                
                # Check for IP in headers
                ip_headers = ['x-forwarded-for', 'x-real-ip', 'x-original-forwarded-for', 'x-client-ip']
                for header in ip_headers:
                    if header in response.headers:
                        ip = response.headers[header].split(',')[0].strip()
                        if self.is_valid_ip(ip) and ip not in ips:
                            ips.append(ip)
                            print(f"  {header}: {ip}")
                
                # Check for server info
                if 'server' in response.headers:
                    print(f"  Server: {response.headers['server']}")
                
                # Check for CDN info
                cdn_headers = ['cf-ray', 'x-cache', 'x-served-by', 'x-amz-cf-id']
                for header in cdn_headers:
                    if header in response.headers:
                        print(f"  CDN {header}: {response.headers[header]}")
                
            except Exception as e:
                print(f"  [ERROR] HTTP analysis failed for {url}: {e}")
        
        return ips
    
    def analyze_error_pages(self, domain):
        """Phân tích error pages để tìm IP"""
        print(f"[ERROR] Analyzing error pages...")
        ips = []
        
        error_paths = [
            '/nonexistent',
            '/404',
            '/500',
            '/admin',
            '/phpmyadmin',
            '/.env',
            '/config.php',
            '/wp-admin',
            '/administrator'
        ]
        
        for path in error_paths:
            try:
                url = f"https://{domain}{path}"
                response = requests.get(url, timeout=10)
                
                # Look for IP in response content
                content = response.text.lower()
                if 'server' in content or 'ip' in content:
                    print(f"  Error page {path}: {response.status_code}")
                    
                    # Try to extract IP from content
                    import re
                    ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
                    found_ips = re.findall(ip_pattern, response.text)
                    for ip in found_ips:
                        if self.is_valid_ip(ip) and ip not in ips:
                            ips.append(ip)
                            print(f"    Found IP in content: {ip}")
                
            except Exception as e:
                pass
        
        return ips
    
    def enumerate_subdomains(self, domain):
        """Enum subdomains để tìm IP"""
        print(f"[SUBDOMAIN] Enumerating subdomains...")
        ips = []
        
        subdomains = [
            'www', 'api', 'admin', 'mail', 'ftp', 'blog', 'shop', 'store',
            'app', 'mobile', 'dev', 'test', 'staging', 'beta', 'alpha',
            'origin', 'direct', 'backend', 'db', 'mysql', 'postgres',
            'redis', 'cache', 'cdn', 'static', 'assets', 'files'
        ]
        
        for subdomain in subdomains:
            try:
                subdomain_url = f"{subdomain}.{domain}"
                ip = socket.gethostbyname(subdomain_url)
                if ip not in ips:
                    ips.append(ip)
                    print(f"  {subdomain_url}: {ip}")
            except:
                pass
        
        return ips
    
    def scan_common_ports(self, domain):
        """Scan common ports để tìm IP"""
        print(f"[PORT] Scanning common ports...")
        ips = []
        
        # Get IP first
        try:
            domain_ip = socket.gethostbyname(domain)
            ips.append(domain_ip)
            print(f"  Domain IP: {domain_ip}")
        except:
            return ips
        
        # Common ports
        ports = [80, 443, 8080, 8443, 3000, 8000, 9000, 22, 21, 25, 53, 3306, 5432, 6379]
        
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((domain_ip, port))
                if result == 0:
                    print(f"  Port {port}: OPEN")
                sock.close()
            except:
                pass
        
        return ips
    
    def analyze_traceroute(self, domain):
        """Phân tích traceroute để tìm IP"""
        print(f"[TRACE] Analyzing traceroute...")
        ips = []
        
        try:
            if platform.system().lower() == "windows":
                result = subprocess.run(['tracert', '-h', '10', domain], 
                                      capture_output=True, text=True, timeout=30)
            else:
                result = subprocess.run(['traceroute', '-m', '10', domain], 
                                      capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                lines = result.stdout.split('\n')
                for line in lines:
                    # Extract IPs from traceroute output
                    import re
                    ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
                    found_ips = re.findall(ip_pattern, line)
                    for ip in found_ips:
                        if self.is_valid_ip(ip) and ip not in ips:
                            ips.append(ip)
                            print(f"  Trace IP: {ip}")
            
        except Exception as e:
            print(f"  [ERROR] Traceroute failed: {e}")
        
        return ips
    
    def analyze_whois(self, domain):
        """Phân tích WHOIS để tìm IP"""
        print(f"[WHOIS] Analyzing WHOIS...")
        ips = []
        
        try:
            if platform.system().lower() == "windows":
                result = subprocess.run(['whois', domain], 
                                      capture_output=True, text=True, timeout=30)
            else:
                result = subprocess.run(['whois', domain], 
                                      capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                content = result.stdout.lower()
                if 'nameserver' in content or 'nserver' in content:
                    print(f"  WHOIS data found")
                    # Extract IPs from WHOIS
                    import re
                    ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
                    found_ips = re.findall(ip_pattern, result.stdout)
                    for ip in found_ips:
                        if self.is_valid_ip(ip) and ip not in ips:
                            ips.append(ip)
                            print(f"  WHOIS IP: {ip}")
            
        except Exception as e:
            print(f"  [ERROR] WHOIS failed: {e}")
        
        return ips
    
    def filter_server_ips(self, ips, domain):
        """Lọc IP để tìm server IP thực"""
        print(f"[FILTER] Filtering server IPs...")
        
        server_ips = []
        
        for ip in ips:
            # Skip private IPs
            if self.is_private_ip(ip):
                continue
            
            # Skip localhost
            if ip in ['127.0.0.1', '::1']:
                continue
            
            # Check if IP responds to HTTP
            if self.check_ip_responds(ip, domain):
                server_ips.append(ip)
                print(f"  Server IP: {ip}")
        
        return server_ips
    
    def is_valid_ip(self, ip):
        """Kiểm tra IP hợp lệ"""
        try:
            parts = ip.split('.')
            if len(parts) != 4:
                return False
            for part in parts:
                if not 0 <= int(part) <= 255:
                    return False
            return True
        except:
            return False
    
    def is_private_ip(self, ip):
        """Kiểm tra IP private"""
        try:
            parts = ip.split('.')
            if len(parts) != 4:
                return False
            
            first = int(parts[0])
            second = int(parts[1])
            
            # Private IP ranges
            if first == 10:
                return True
            if first == 172 and 16 <= second <= 31:
                return True
            if first == 192 and second == 168:
                return True
            if first == 127:
                return True
            
            return False
        except:
            return False
    
    def check_ip_responds(self, ip, domain):
        """Kiểm tra IP có respond không"""
        try:
            # Try HTTP
            response = requests.get(f"http://{ip}", 
                                  headers={'Host': domain}, 
                                  timeout=5)
            if response.status_code in [200, 301, 302, 403, 404]:
                return True
        except:
            pass
        
        try:
            # Try HTTPS
            response = requests.get(f"https://{ip}", 
                                  headers={'Host': domain}, 
                                  timeout=5, verify=False)
            if response.status_code in [200, 301, 302, 403, 404]:
                return True
        except:
            pass
        
        return False
    
    def save_results(self, domain, ips):
        """Lưu kết quả"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"server_ips_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Domain: {domain}\n")
            f.write(f"Timestamp: {datetime.now().isoformat()}\n")
            f.write(f"Server IPs:\n")
            for i, ip in enumerate(ips, 1):
                f.write(f"  {i}. {ip}\n")
        
        print(f"\n[SAVE] Results saved to: {filename}")

def main():
    """Hàm main"""
    print("Find Server IP Tool")
    print("=" * 30)
    
    tool = ServerIPFinder()
    
    while True:
        print("\nChon chuc nang:")
        print("1. Tim IP may chu website")
        print("2. Thoat")
        
        choice = input("\nNhap lua chon (1-2): ").strip()
        
        if choice == '1':
            domain = input("Nhap domain hoac URL: ").strip()
            if domain:
                ips = tool.find_server_ip(domain)
                tool.save_results(domain, ips)
        
        elif choice == '2':
            print("Tam biet!")
            break
        
        else:
            print("[ERROR] Lua chon khong hop le!")

if __name__ == "__main__":
    main()
