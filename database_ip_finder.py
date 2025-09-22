"""
Database IP Finder
Tool để tìm IP của database server từ website
"""

import socket
import requests
import re
import json
import sys
import os
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup

# Fix Unicode encoding for Windows console
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

class DatabaseIPFinder:
    """Tool tìm IP database server"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def find_database_ips_from_website(self, url):
        """Tìm IP database từ website"""
        print(f"[INFO] Analyzing website: {url}")
        
        try:
            # Lấy domain từ URL
            domain = urlparse(url).netloc
            if not domain:
                domain = url
            
            # 1. Tìm subdomain database
            db_subdomains = self.find_database_subdomains(domain)
            
            # 2. Tìm trong source code
            db_ips_from_source = self.find_database_ips_in_source(url)
            
            # 3. Tìm trong error messages
            db_ips_from_errors = self.find_database_ips_from_errors(url)
            
            # 4. Tìm trong API endpoints
            db_ips_from_apis = self.find_database_ips_from_apis(url)
            
            # 5. Tìm trong config files
            db_ips_from_configs = self.find_database_ips_from_configs(url)
            
            # Tổng hợp kết quả
            all_db_ips = set()
            all_db_ips.update(db_subdomains)
            all_db_ips.update(db_ips_from_source)
            all_db_ips.update(db_ips_from_errors)
            all_db_ips.update(db_ips_from_apis)
            all_db_ips.update(db_ips_from_configs)
            
            return list(all_db_ips)
            
        except Exception as e:
            print(f"[ERROR] Error analyzing website: {e}")
            return []
    
    def find_database_subdomains(self, domain):
        """Tìm subdomain database"""
        print(f"[INFO] Searching database subdomains for {domain}")
        
        db_subdomains = [
            'db', 'database', 'mysql', 'postgres', 'mongo', 'redis',
            'db1', 'db2', 'db3', 'database1', 'database2',
            'mysql1', 'mysql2', 'postgres1', 'postgres2',
            'mongo1', 'mongo2', 'redis1', 'redis2',
            'sql', 'sql1', 'sql2', 'data', 'data1', 'data2'
        ]
        
        found_ips = []
        
        for subdomain in db_subdomains:
            try:
                full_domain = f"{subdomain}.{domain}"
                ip = socket.gethostbyname(full_domain)
                print(f"[FOUND] {full_domain} -> {ip}")
                found_ips.append(ip)
            except:
                pass
        
        return found_ips
    
    def find_database_ips_in_source(self, url):
        """Tìm IP database trong source code"""
        print(f"[INFO] Searching database IPs in source code")
        
        try:
            response = self.session.get(url, timeout=10)
            if response.status_code == 200:
                content = response.text
                
                # Regex patterns để tìm IP database
                patterns = [
                    r'mysql://[^:]+:([0-9.]+):',
                    r'postgres://[^:]+:([0-9.]+):',
                    r'mongodb://[^:]+:([0-9.]+):',
                    r'redis://[^:]+:([0-9.]+):',
                    r'host["\']?\s*[:=]\s*["\']?([0-9.]+)["\']?',
                    r'database["\']?\s*[:=]\s*["\']?([0-9.]+)["\']?',
                    r'db_host["\']?\s*[:=]\s*["\']?([0-9.]+)["\']?',
                    r'server["\']?\s*[:=]\s*["\']?([0-9.]+)["\']?',
                ]
                
                found_ips = []
                for pattern in patterns:
                    matches = re.findall(pattern, content, re.IGNORECASE)
                    for match in matches:
                        if self.is_valid_ip(match):
                            print(f"[FOUND] Database IP in source: {match}")
                            found_ips.append(match)
                
                return found_ips
                
        except Exception as e:
            print(f"[ERROR] Error searching source code: {e}")
        
        return []
    
    def find_database_ips_from_errors(self, url):
        """Tìm IP database từ error messages"""
        print(f"[INFO] Searching database IPs from error messages")
        
        # URLs thường gây lỗi database
        error_urls = [
            f"{url}/admin",
            f"{url}/phpmyadmin",
            f"{url}/adminer",
            f"{url}/pma",
            f"{url}/mysql",
            f"{url}/database",
            f"{url}/db",
            f"{url}/wp-admin",
            f"{url}/administrator",
            f"{url}/login",
            f"{url}/api",
            f"{url}/api/v1",
            f"{url}/api/v2",
        ]
        
        found_ips = []
        
        for error_url in error_urls:
            try:
                response = self.session.get(error_url, timeout=5)
                if response.status_code in [500, 502, 503, 504]:
                    content = response.text
                    
                    # Tìm IP trong error messages
                    ip_pattern = r'([0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3})'
                    matches = re.findall(ip_pattern, content)
                    
                    for match in matches:
                        if self.is_valid_ip(match) and not self.is_private_ip(match):
                            print(f"[FOUND] Database IP from error: {match}")
                            found_ips.append(match)
                            
            except:
                pass
        
        return found_ips
    
    def find_database_ips_from_apis(self, url):
        """Tìm IP database từ API endpoints"""
        print(f"[INFO] Searching database IPs from API endpoints")
        
        api_endpoints = [
            f"{url}/api",
            f"{url}/api/v1",
            f"{url}/api/v2",
            f"{url}/graphql",
            f"{url}/rest",
            f"{url}/json",
            f"{url}/data",
        ]
        
        found_ips = []
        
        for endpoint in api_endpoints:
            try:
                response = self.session.get(endpoint, timeout=5)
                if response.status_code == 200:
                    try:
                        data = response.json()
                        # Tìm IP trong JSON response
                        json_str = json.dumps(data)
                        ip_pattern = r'([0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3})'
                        matches = re.findall(ip_pattern, json_str)
                        
                        for match in matches:
                            if self.is_valid_ip(match) and not self.is_private_ip(match):
                                print(f"[FOUND] Database IP from API: {match}")
                                found_ips.append(match)
                    except:
                        pass
                        
            except:
                pass
        
        return found_ips
    
    def find_database_ips_from_configs(self, url):
        """Tìm IP database từ config files"""
        print(f"[INFO] Searching database IPs from config files")
        
        config_files = [
            f"{url}/.env",
            f"{url}/config.php",
            f"{url}/database.php",
            f"{url}/db.php",
            f"{url}/settings.php",
            f"{url}/wp-config.php",
            f"{url}/config.ini",
            f"{url}/config.json",
            f"{url}/app.config",
            f"{url}/web.config",
        ]
        
        found_ips = []
        
        for config_file in config_files:
            try:
                response = self.session.get(config_file, timeout=5)
                if response.status_code == 200:
                    content = response.text
                    
                    # Tìm IP trong config files
                    patterns = [
                        r'DB_HOST["\']?\s*[:=]\s*["\']?([0-9.]+)["\']?',
                        r'DATABASE_HOST["\']?\s*[:=]\s*["\']?([0-9.]+)["\']?',
                        r'HOST["\']?\s*[:=]\s*["\']?([0-9.]+)["\']?',
                        r'SERVER["\']?\s*[:=]\s*["\']?([0-9.]+)["\']?',
                    ]
                    
                    for pattern in patterns:
                        matches = re.findall(pattern, content, re.IGNORECASE)
                        for match in matches:
                            if self.is_valid_ip(match) and not self.is_private_ip(match):
                                print(f"[FOUND] Database IP from config: {match}")
                                found_ips.append(match)
                                
            except:
                pass
        
        return found_ips
    
    def is_valid_ip(self, ip):
        """Kiểm tra IP có hợp lệ không"""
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
        """Kiểm tra IP có phải private không"""
        try:
            parts = ip.split('.')
            first = int(parts[0])
            second = int(parts[1])
            
            # Private IP ranges
            if first == 10:
                return True
            if first == 172 and 16 <= second <= 31:
                return True
            if first == 192 and second == 168:
                return True
            if first == 127:  # localhost
                return True
            
            return False
        except:
            return False
    
    def get_ip_info(self, ip):
        """Lấy thông tin chi tiết về IP"""
        try:
            response = requests.get(f'http://ipapi.co/{ip}/json/', timeout=10)
            if response.status_code == 200:
                data = response.json()
                print(f"\n[INFO] Thong tin IP {ip}:")
                print(f"   Quoc gia: {data.get('country_name', 'N/A')}")
                print(f"   Thanh pho: {data.get('city', 'N/A')}")
                print(f"   ISP: {data.get('org', 'N/A')}")
                print(f"   ASN: {data.get('asn', 'N/A')}")
                return data
        except:
            print(f"[ERROR] Khong the lay thong tin IP {ip}")
        return None

def main():
    """Hàm main"""
    print("Database IP Finder Tool")
    print("=" * 40)
    
    finder = DatabaseIPFinder()
    
    while True:
        print("\nChon chuc nang:")
        print("1. Tim IP database tu website")
        print("2. Tim IP database tu nhieu website")
        print("3. Thoat")
        
        choice = input("\nNhap lua chon (1-3): ").strip()
        
        if choice == '1':
            url = input("Nhap URL website: ").strip()
            if url:
                if not url.startswith(('http://', 'https://')):
                    url = 'https://' + url
                
                print(f"\n[START] Tim IP database cho {url}")
                print("=" * 50)
                
                db_ips = finder.find_database_ips_from_website(url)
                
                if db_ips:
                    print(f"\n[RESULT] Tim thay {len(db_ips)} IP database:")
                    for ip in db_ips:
                        print(f"   {ip}")
                        finder.get_ip_info(ip)
                else:
                    print("\n[RESULT] Khong tim thay IP database nao")
        
        elif choice == '2':
            urls_input = input("Nhap danh sach URL (cach nhau boi dau phay): ").strip()
            if urls_input:
                urls = [url.strip() for url in urls_input.split(',')]
                
                all_db_ips = set()
                for url in urls:
                    if not url.startswith(('http://', 'https://')):
                        url = 'https://' + url
                    
                    print(f"\n[START] Tim IP database cho {url}")
                    db_ips = finder.find_database_ips_from_website(url)
                    all_db_ips.update(db_ips)
                
                if all_db_ips:
                    print(f"\n[RESULT] Tim thay {len(all_db_ips)} IP database unique:")
                    for ip in all_db_ips:
                        print(f"   {ip}")
                        finder.get_ip_info(ip)
                else:
                    print("\n[RESULT] Khong tim thay IP database nao")
        
        elif choice == '3':
            print("Tam biet!")
            break
        
        else:
            print("[ERROR] Lua chon khong hop le!")

if __name__ == "__main__":
    main()
