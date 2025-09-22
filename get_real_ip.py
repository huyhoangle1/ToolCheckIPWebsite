"""
Get Real IP Tool
Tool lấy IP thực của server, bypass CDN/proxy
"""

import socket
import requests
import sys
import os
from urllib.parse import urlparse
from datetime import datetime

# Fix Unicode encoding for Windows console
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

class RealIPGetter:
    """Tool lấy IP thực của server"""
    
    def __init__(self):
        self.real_ips = []
    
    def get_real_ip(self, domain):
        """Lấy IP thực của server"""
        clean_domain = self.extract_domain_from_url(domain)
        if not clean_domain:
            print("[ERROR] Domain khong hop le")
            return []

        print(f"[INFO] Getting real IP for: {clean_domain}")
        print("=" * 50)
        
        # 1. DNS Resolution
        dns_ip = self.get_dns_ip(clean_domain)
        
        # 2. HTTP Request IPs
        http_ips = self.get_http_ips(clean_domain)
        
        # 3. Try to bypass CDN
        bypass_ips = self.bypass_cdn(clean_domain)
        
        # 4. Get all unique IPs
        all_ips = []
        if dns_ip:
            all_ips.append(dns_ip)
        all_ips.extend(http_ips)
        all_ips.extend(bypass_ips)
        
        unique_ips = list(set(all_ips))
        
        print(f"\n[RESULT] Real IPs found:")
        for i, ip in enumerate(unique_ips, 1):
            print(f"  {i}. {ip}")
        
        return unique_ips
    
    def get_dns_ip(self, domain):
        """Lấy IP từ DNS"""
        try:
            # Thu thập nhiều IP qua getaddrinfo
            addrinfos = socket.getaddrinfo(domain, None, family=socket.AF_INET)
            ips = list({ai[4][0] for ai in addrinfos})
            if ips:
                print(f"[DNS] {domain} -> {ips}")
                return ips[0]
            # fallback
            ip = socket.gethostbyname(domain)
            print(f"[DNS] {domain} -> {ip}")
            return ip
        except Exception as e:
            print(f"[DNS] Error: {e}")
            return None
    
    def get_http_ips(self, domain):
        """Lấy IP từ HTTP requests"""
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
                final_url = response.url
                final_domain = urlparse(final_url).netloc
                if not final_domain:
                    continue
                # Loại bỏ port nếu có
                if ':' in final_domain:
                    final_domain = final_domain.split(':')[0]
                
                # Resolve final domain
                final_ip = socket.gethostbyname(final_domain)
                ips.append(final_ip)
                print(f"[HTTP] {url} -> {final_url} -> {final_ip}")
                
            except Exception as e:
                print(f"[HTTP] Error for {url}: {e}")
        
        return ips
    
    def bypass_cdn(self, domain):
        """Cố gắng bypass CDN để lấy IP thực"""
        print(f"[BYPASS] Trying to bypass CDN...")
        
        ips = []
        
        # 1. Try direct IP access
        try:
            # Get IP from DNS first
            dns_ip = socket.gethostbyname(domain)
            
            # Try to access via IP directly
            response = requests.get(f"http://{dns_ip}", 
                                  headers={'Host': domain}, 
                                  timeout=10)
            if response.status_code in [200, 301, 302]:
                ips.append(dns_ip)
                print(f"[BYPASS] Direct IP access: {dns_ip}")
        except Exception as e:
            print(f"[BYPASS] Direct IP access failed: {e}")
        
        # 2. Try subdomain bypass
        subdomains = ['origin', 'www', 'api', 'admin', 'direct']
        for subdomain in subdomains:
            try:
                subdomain_url = f"{subdomain}.{domain}"
                ip = socket.gethostbyname(subdomain_url)
                if ip not in ips:
                    ips.append(ip)
                    print(f"[BYPASS] Subdomain {subdomain_url}: {ip}")
            except:
                pass
        
        # 3. Try to get IP from error pages
        try:
            response = requests.get(f"https://{domain}/nonexistent", timeout=10)
            # Sometimes error pages reveal real server info
            if 'server' in response.headers:
                print(f"[BYPASS] Server header: {response.headers['server']}")
        except:
            pass
        
        return ips

    def extract_domain_from_url(self, url_or_domain):
        """Trích xuất domain từ URL hoặc domain"""
        if not url_or_domain:
            return None
        text = url_or_domain.strip()
        # Loại bỏ scheme
        if text.startswith(('http://', 'https://')):
            parsed = urlparse(text)
            host = parsed.netloc
        else:
            host = text
        # Loại bỏ path
        if '/' in host:
            host = host.split('/')[0]
        # Loại bỏ port
        if ':' in host:
            host = host.split(':')[0]
        # Cleanup
        host = host.strip().strip('.')
        return host or None
    
    def get_my_ip(self):
        """Lấy IP của máy hiện tại"""
        try:
            response = requests.get('https://api.ipify.org', timeout=10)
            my_ip = response.text.strip()
            print(f"[MY IP] Your current IP: {my_ip}")
            return my_ip
        except Exception as e:
            print(f"[MY IP] Error: {e}")
            return None
    
    def compare_ips(self, domain_ips, my_ip):
        """So sánh IPs"""
        print(f"\n[COMPARE] IP Comparison:")
        print(f"  Your IP: {my_ip}")
        print(f"  Domain IPs: {domain_ips}")
        
        if my_ip in domain_ips:
            print(f"  [MATCH] Your IP matches domain IP!")
        else:
            print(f"  [DIFFERENT] Your IP is different from domain IPs")
    
    def save_results(self, domain, ips):
        """Lưu kết quả"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"real_ips_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Domain: {domain}\n")
            f.write(f"Timestamp: {datetime.now().isoformat()}\n")
            f.write(f"Real IPs:\n")
            for i, ip in enumerate(ips, 1):
                f.write(f"  {i}. {ip}\n")
        
        print(f"\n[SAVE] Results saved to: {filename}")

def main():
    """Hàm main"""
    print("Get Real IP Tool")
    print("=" * 30)
    
    tool = RealIPGetter()
    
    while True:
        print("\nChon chuc nang:")
        print("1. Lay IP thuc cua domain")
        print("2. Lay IP cua may hien tai")
        print("3. So sanh IPs")
        print("4. Thoat")
        
        choice = input("\nNhap lua chon (1-4): ").strip()
        
        if choice == '1':
            domain = input("Nhap domain hoac URL: ").strip()
            if domain:
                ips = tool.get_real_ip(domain)
                tool.save_results(domain, ips)
        
        elif choice == '2':
            my_ip = tool.get_my_ip()
        
        elif choice == '3':
            domain = input("Nhap domain hoac URL: ").strip()
            if domain:
                domain_ips = tool.get_real_ip(domain)
                my_ip = tool.get_my_ip()
                if my_ip:
                    tool.compare_ips(domain_ips, my_ip)
        
        elif choice == '4':
            print("Tam biet!")
            break
        
        else:
            print("[ERROR] Lua chon khong hop le!")

if __name__ == "__main__":
    main()
