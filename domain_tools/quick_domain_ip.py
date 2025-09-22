"""
Quick Domain IP Tool
Tool nhanh để lấy IP từ domain và ngược lại
"""

import socket
import requests
import json
import sys
import os
from datetime import datetime

# Fix Unicode encoding for Windows console
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

def extract_domain_from_url(url_or_domain):
    """Trích xuất domain từ URL hoặc domain"""
    if not url_or_domain:
        return None
    
    # Loại bỏ protocol nếu có
    if url_or_domain.startswith(('http://', 'https://')):
        from urllib.parse import urlparse
        parsed = urlparse(url_or_domain)
        domain = parsed.netloc
    else:
        domain = url_or_domain
    
    # Loại bỏ port nếu có
    if ':' in domain:
        domain = domain.split(':')[0]
    
    # Loại bỏ trailing slash và path
    domain = domain.split('/')[0]
    
    return domain

def domain_to_ip(domain):
    """Chuyển domain thành IP"""
    try:
        # Trích xuất domain từ URL nếu cần
        clean_domain = extract_domain_from_url(domain)
        if not clean_domain:
            print(f"[ERROR] Domain khong hop le: {domain}")
            return None
        
        ip = socket.gethostbyname(clean_domain)
        print(f"[OK] {clean_domain} -> {ip}")
        return ip
    except socket.gaierror as e:
        print(f"[ERROR] Khong the resolve {clean_domain}: {e}")
        return None

def ip_to_domain(ip):
    """Chuyển IP thành domain (reverse DNS)"""
    try:
        domain = socket.gethostbyaddr(ip)[0]
        print(f"[OK] {ip} -> {domain}")
        return domain
    except socket.herror as e:
        print(f"[ERROR] Khong the reverse resolve {ip}: {e}")
        return None

def get_ip_info(ip):
    """Lấy thông tin chi tiết về IP"""
    try:
        response = requests.get(f'http://ipapi.co/{ip}/json/', timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"\n[INFO] Thong tin IP {ip}:")
            print(f"   Quoc gia: {data.get('country_name', 'N/A')}")
            print(f"   Thanh pho: {data.get('city', 'N/A')}")
            print(f"   Vung: {data.get('region', 'N/A')}")
            print(f"   ISP: {data.get('org', 'N/A')}")
            print(f"   Timezone: {data.get('timezone', 'N/A')}")
            return data
        else:
            print(f"[ERROR] Khong the lay thong tin IP {ip}")
            return None
    except Exception as e:
        print(f"[ERROR] Loi khi lay thong tin IP: {e}")
        return None

def batch_domain_to_ip(domains):
    """Chuyển nhiều domain thành IP"""
    results = {}
    for domain in domains:
        clean_domain = extract_domain_from_url(domain)
        ip = domain_to_ip(domain)
        if ip:
            results[clean_domain] = ip
    return results

def batch_ip_to_domain(ips):
    """Chuyển nhiều IP thành domain"""
    results = {}
    for ip in ips:
        domain = ip_to_domain(ip)
        if domain:
            results[ip] = domain
    return results

def main():
    """Hàm main"""
    print("Quick Domain IP Tool")
    print("=" * 30)
    
    while True:
        print("\nChon chuc nang:")
        print("1. Domain -> IP")
        print("2. IP -> Domain")
        print("3. Thong tin IP")
        print("4. Batch Domain -> IP")
        print("5. Batch IP -> Domain")
        print("6. Thoat")
        
        choice = input("\nNhap lua chon (1-6): ").strip()
        
        if choice == '1':
            domain = input("Nhap domain hoac URL (vi du: google.com hoac https://google.com): ").strip()
            if domain:
                domain_to_ip(domain)
        
        elif choice == '2':
            ip = input("Nhap IP: ").strip()
            if ip:
                ip_to_domain(ip)
        
        elif choice == '3':
            ip = input("Nhap IP: ").strip()
            if ip:
                get_ip_info(ip)
        
        elif choice == '4':
            domains_input = input("Nhap danh sach domain/URL (cach nhau boi dau phay): ").strip()
            if domains_input:
                domains = [d.strip() for d in domains_input.split(',')]
                results = batch_domain_to_ip(domains)
                print(f"\n[RESULT] {len(results)} domain duoc resolve")
                for domain, ip in results.items():
                    print(f"   {domain} -> {ip}")
        
        elif choice == '5':
            ips_input = input("Nhap danh sach IP (cach nhau boi dau phay): ").strip()
            if ips_input:
                ips = [ip.strip() for ip in ips_input.split(',')]
                results = batch_ip_to_domain(ips)
                print(f"\n[RESULT] {len(results)} IP duoc reverse resolve")
                for ip, domain in results.items():
                    print(f"   {ip} -> {domain}")
        
        elif choice == '6':
            print("Tam biet!")
            break
        
        else:
            print("[ERROR] Lua chon khong hop le!")

if __name__ == "__main__":
    main()
