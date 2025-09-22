"""
Domain IP Tool
Tool để lấy IP từ domain và ngược lại
"""

import socket
import requests
import dns.resolver
import whois
import json
import time
import sys
import os
from datetime import datetime
from urllib.parse import urlparse
import threading
from concurrent.futures import ThreadPoolExecutor

# Fix Unicode encoding for Windows console
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

class DomainIPTool:
    """Tool để lấy thông tin IP và domain"""
    
    def __init__(self):
        self.results = []
    
    def log_result(self, category, title, description, data=None, severity='Info'):
        """Ghi log kết quả"""
        result = {
            'category': category,
            'title': title,
            'description': description,
            'data': data,
            'severity': severity,
            'timestamp': datetime.now().isoformat()
        }
        self.results.append(result)
        
        severity_icons = {
            'Critical': '[CRITICAL]',
            'High': '[HIGH]',
            'Medium': '[MEDIUM]',
            'Low': '[LOW]',
            'Info': '[INFO]'
        }
        
        icon = severity_icons.get(severity, '[INFO]')
        print(f"{icon} {title}: {description}")
        if data:
            print(f"   Data: {data}")
        print()
    
    def domain_to_ip(self, domain):
        """Chuyển domain thành IP"""
        print(f"🔍 Resolving domain: {domain}")
        
        try:
            # Lấy IP chính
            ip = socket.gethostbyname(domain)
            self.log_result(
                'DNS Resolution',
                'Domain to IP',
                f'{domain} -> {ip}',
                {'domain': domain, 'ip': ip},
                'Info'
            )
            
            # Lấy tất cả IP (nếu có nhiều A records)
            try:
                answers = dns.resolver.resolve(domain, 'A')
                ips = [str(answer) for answer in answers]
                if len(ips) > 1:
                    self.log_result(
                        'DNS Resolution',
                        'Multiple A Records',
                        f'Found {len(ips)} IP addresses',
                        {'domain': domain, 'ips': ips},
                        'Info'
                    )
            except:
                pass
            
            return ip
            
        except socket.gaierror as e:
            self.log_result(
                'DNS Resolution',
                'Resolution Failed',
                f'Could not resolve {domain}: {str(e)}',
                {'domain': domain, 'error': str(e)},
                'High'
            )
            return None
        except Exception as e:
            self.log_result(
                'DNS Resolution',
                'Unexpected Error',
                f'Error resolving {domain}: {str(e)}',
                {'domain': domain, 'error': str(e)},
                'Medium'
            )
            return None
    
    def ip_to_domain(self, ip):
        """Chuyển IP thành domain (reverse DNS)"""
        print(f"🔍 Reverse DNS lookup: {ip}")
        
        try:
            domain = socket.gethostbyaddr(ip)[0]
            self.log_result(
                'Reverse DNS',
                'IP to Domain',
                f'{ip} -> {domain}',
                {'ip': ip, 'domain': domain},
                'Info'
            )
            return domain
            
        except socket.herror as e:
            self.log_result(
                'Reverse DNS',
                'Reverse Lookup Failed',
                f'Could not resolve {ip}: {str(e)}',
                {'ip': ip, 'error': str(e)},
                'Low'
            )
            return None
        except Exception as e:
            self.log_result(
                'Reverse DNS',
                'Unexpected Error',
                f'Error reverse resolving {ip}: {str(e)}',
                {'ip': ip, 'error': str(e)},
                'Medium'
            )
            return None
    
    def get_dns_records(self, domain):
        """Lấy tất cả DNS records"""
        print(f"🔍 Getting DNS records for: {domain}")
        
        record_types = ['A', 'AAAA', 'CNAME', 'MX', 'NS', 'TXT', 'SOA', 'PTR']
        
        for record_type in record_types:
            try:
                answers = dns.resolver.resolve(domain, record_type)
                records = [str(answer) for answer in answers]
                
                if records:
                    self.log_result(
                        'DNS Records',
                        f'{record_type} Records',
                        f'Found {len(records)} {record_type} records',
                        {'domain': domain, 'type': record_type, 'records': records},
                        'Info'
                    )
                    
            except dns.resolver.NXDOMAIN:
                self.log_result(
                    'DNS Records',
                    f'{record_type} Records',
                    f'No {record_type} records found (NXDOMAIN)',
                    {'domain': domain, 'type': record_type},
                    'Low'
                )
            except dns.resolver.NoAnswer:
                self.log_result(
                    'DNS Records',
                    f'{record_type} Records',
                    f'No {record_type} records found',
                    {'domain': domain, 'type': record_type},
                    'Low'
                )
            except Exception as e:
                self.log_result(
                    'DNS Records',
                    f'{record_type} Records Error',
                    f'Error getting {record_type} records: {str(e)}',
                    {'domain': domain, 'type': record_type, 'error': str(e)},
                    'Medium'
                )
    
    def get_whois_info(self, domain):
        """Lấy thông tin WHOIS"""
        print(f"🔍 Getting WHOIS info for: {domain}")
        
        try:
            whois_info = whois.whois(domain)
            
            # Lấy thông tin quan trọng
            important_info = {}
            
            if hasattr(whois_info, 'registrar'):
                important_info['registrar'] = whois_info.registrar
            
            if hasattr(whois_info, 'creation_date'):
                important_info['creation_date'] = str(whois_info.creation_date)
            
            if hasattr(whois_info, 'expiration_date'):
                important_info['expiration_date'] = str(whois_info.expiration_date)
            
            if hasattr(whois_info, 'name_servers'):
                important_info['name_servers'] = whois_info.name_servers
            
            if hasattr(whois_info, 'emails'):
                important_info['emails'] = whois_info.emails
            
            if hasattr(whois_info, 'org'):
                important_info['organization'] = whois_info.org
            
            if hasattr(whois_info, 'country'):
                important_info['country'] = whois_info.country
            
            self.log_result(
                'WHOIS',
                'Domain Information',
                f'WHOIS data retrieved for {domain}',
                important_info,
                'Info'
            )
            
            return whois_info
            
        except Exception as e:
            self.log_result(
                'WHOIS',
                'WHOIS Failed',
                f'Could not get WHOIS info for {domain}: {str(e)}',
                {'domain': domain, 'error': str(e)},
                'Medium'
            )
            return None
    
    def get_geolocation(self, ip):
        """Lấy thông tin địa lý từ IP"""
        print(f"🔍 Getting geolocation for: {ip}")
        
        try:
            # Sử dụng ipapi.co (free service)
            response = requests.get(f'http://ipapi.co/{ip}/json/', timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                geolocation_info = {
                    'ip': data.get('ip'),
                    'city': data.get('city'),
                    'region': data.get('region'),
                    'country': data.get('country_name'),
                    'country_code': data.get('country_code'),
                    'latitude': data.get('latitude'),
                    'longitude': data.get('longitude'),
                    'timezone': data.get('timezone'),
                    'isp': data.get('org'),
                    'asn': data.get('asn')
                }
                
                self.log_result(
                    'Geolocation',
                    'IP Geolocation',
                    f'Location info for {ip}',
                    geolocation_info,
                    'Info'
                )
                
                return geolocation_info
            else:
                self.log_result(
                    'Geolocation',
                    'Geolocation Failed',
                    f'Could not get geolocation for {ip}: HTTP {response.status_code}',
                    {'ip': ip, 'status_code': response.status_code},
                    'Low'
                )
                return None
                
        except Exception as e:
            self.log_result(
                'Geolocation',
                'Geolocation Error',
                f'Error getting geolocation for {ip}: {str(e)}',
                {'ip': ip, 'error': str(e)},
                'Medium'
            )
            return None
    
    def port_scan(self, ip, ports=None):
        """Quét port của IP"""
        if not ports:
            ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 993, 995, 1433, 3306, 3389, 5432, 5900, 6379, 8080, 8443, 9200, 27017]
        
        print(f"🔍 Port scanning: {ip}")
        
        open_ports = []
        
        def scan_port(port):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((ip, port))
                sock.close()
                
                if result == 0:
                    open_ports.append(port)
                    return port
            except:
                pass
            return None
        
        with ThreadPoolExecutor(max_workers=100) as executor:
            results = list(executor.map(scan_port, ports))
        
        open_ports = [port for port in results if port is not None]
        
        if open_ports:
            self.log_result(
                'Port Scan',
                'Open Ports Found',
                f'Found {len(open_ports)} open ports on {ip}',
                {'ip': ip, 'open_ports': open_ports},
                'Info'
            )
        else:
            self.log_result(
                'Port Scan',
                'No Open Ports',
                f'No open ports found on {ip}',
                {'ip': ip, 'scanned_ports': ports},
                'Info'
            )
        
        return open_ports
    
    def subdomain_enumeration(self, domain, wordlist=None):
        """Tìm subdomain"""
        if not wordlist:
            wordlist = [
                'www', 'mail', 'ftp', 'admin', 'test', 'dev', 'staging', 'api',
                'app', 'blog', 'shop', 'store', 'support', 'help', 'docs',
                'secure', 'ssl', 'vpn', 'remote', 'backup', 'db', 'database',
                'old', 'new', 'beta', 'alpha', 'demo', 'sandbox', 'lab',
                'cdn', 'static', 'assets', 'images', 'css', 'js', 'media',
                'files', 'uploads', 'downloads', 'public', 'private'
            ]
        
        print(f"🔍 Enumerating subdomains for: {domain}")
        
        found_subdomains = []
        
        def check_subdomain(subdomain):
            try:
                full_domain = f"{subdomain}.{domain}"
                ip = socket.gethostbyname(full_domain)
                found_subdomains.append({'subdomain': full_domain, 'ip': ip})
                return full_domain
            except:
                return None
        
        with ThreadPoolExecutor(max_workers=20) as executor:
            results = list(executor.map(check_subdomain, wordlist))
        
        found_subdomains = [result for result in results if result is not None]
        
        if found_subdomains:
            self.log_result(
                'Subdomain Enumeration',
                'Subdomains Found',
                f'Found {len(found_subdomains)} subdomains',
                {'domain': domain, 'subdomains': found_subdomains},
                'Info'
            )
        else:
            self.log_result(
                'Subdomain Enumeration',
                'No Subdomains',
                f'No subdomains found for {domain}',
                {'domain': domain, 'checked': len(wordlist)},
                'Info'
            )
        
        return found_subdomains
    
    def comprehensive_scan(self, target):
        """Quét toàn diện domain/IP"""
        print(f"🚀 Starting comprehensive scan for: {target}")
        print("=" * 60)
        
        start_time = time.time()
        
        # Xác định target là domain hay IP
        is_ip = self._is_ip_address(target)
        
        if is_ip:
            # Nếu là IP
            ip = target
            domain = self.ip_to_domain(ip)
            
            if domain:
                self.get_dns_records(domain)
                self.get_whois_info(domain)
            
            self.get_geolocation(ip)
            self.port_scan(ip)
            
        else:
            # Nếu là domain
            domain = target
            ip = self.domain_to_ip(domain)
            
            if ip:
                self.get_dns_records(domain)
                self.get_whois_info(domain)
                self.get_geolocation(ip)
                self.port_scan(ip)
                self.subdomain_enumeration(domain)
        
        end_time = time.time()
        scan_duration = end_time - start_time
        
        print("=" * 60)
        print(f"✅ Comprehensive scan completed in {scan_duration:.2f} seconds")
        print(f"📊 Found {len(self.results)} information items")
        
        # Lưu kết quả
        self.save_results()
        
        return self.results
    
    def _is_ip_address(self, target):
        """Kiểm tra target có phải IP không"""
        try:
            socket.inet_aton(target)
            return True
        except socket.error:
            return False
    
    def save_results(self):
        """Lưu kết quả scan"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"domain_ip_scan_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        
        print(f"💾 Results saved to: {filename}")

def main():
    """Hàm main để chạy tool"""
    print("🌐 Domain IP Tool")
    print("=" * 20)
    
    while True:
        print("\nChọn chức năng:")
        print("1. Domain -> IP")
        print("2. IP -> Domain")
        print("3. Quét toàn diện domain")
        print("4. Quét toàn diện IP")
        print("5. Thoát")
        
        choice = input("\nNhập lựa chọn (1-5): ").strip()
        
        if choice == '1':
            domain = input("Nhập domain: ").strip()
            if domain:
                tool = DomainIPTool()
                tool.domain_to_ip(domain)
                tool.get_dns_records(domain)
                tool.get_whois_info(domain)
        
        elif choice == '2':
            ip = input("Nhập IP: ").strip()
            if ip:
                tool = DomainIPTool()
                tool.ip_to_domain(ip)
                tool.get_geolocation(ip)
                tool.port_scan(ip)
        
        elif choice == '3':
            domain = input("Nhập domain: ").strip()
            if domain:
                tool = DomainIPTool()
                tool.comprehensive_scan(domain)
        
        elif choice == '4':
            ip = input("Nhập IP: ").strip()
            if ip:
                tool = DomainIPTool()
                tool.comprehensive_scan(ip)
        
        elif choice == '5':
            print("👋 Tạm biệt!")
            break
        
        else:
            print("❌ Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()
