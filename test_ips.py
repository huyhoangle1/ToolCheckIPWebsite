#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'domain_tools'))

from quick_domain_ip import domain_to_ip, get_ip_info

def test_website_ips():
    """Test IP của các website phổ biến"""
    
    websites = [
        "https://hoctotvted.vn/",
        "google.com",
        "facebook.com", 
        "youtube.com",
        "github.com",
        "stackoverflow.com",
        "wikipedia.org",
        "amazon.com"
    ]
    
    print("=== WEBSITE IP ANALYSIS ===")
    print()
    
    for website in websites:
        print(f"Website: {website}")
        ip = domain_to_ip(website)
        if ip:
            print(f"IP: {ip}")
            
            # Thử lấy thông tin IP
            try:
                import requests
                response = requests.get(f'http://ipapi.co/{ip}/json/', timeout=5)
                if response.status_code == 200:
                    data = response.json()
                    print(f"ISP: {data.get('org', 'N/A')}")
                    print(f"Country: {data.get('country_name', 'N/A')}")
                    print(f"City: {data.get('city', 'N/A')}")
                else:
                    print("ISP: Khong the lay thong tin")
            except:
                print("ISP: Khong the lay thong tin")
        print("-" * 50)

if __name__ == "__main__":
    test_website_ips()
