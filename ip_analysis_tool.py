"""
IP Analysis Tool
Tool phân tích sự khác biệt giữa IP local và production
"""

import socket
import requests
import json
import sys
import os
from urllib.parse import urlparse
from datetime import datetime

# Fix Unicode encoding for Windows console
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

class IPAnalysisTool:
    """Tool phân tích IP differences"""
    
    def __init__(self):
        self.results = []
    
    def analyze_ip_differences(self, domain, expected_ip=None):
        """Phân tích sự khác biệt IP"""
        print(f"[INFO] Analyzing IP differences for: {domain}")
        print("=" * 60)
        
        # 1. DNS Resolution
        dns_ips = self.get_dns_resolution(domain)
        
        # 2. HTTP Request IPs
        http_ips = self.get_http_request_ips(domain)
        
        # 3. CDN/Proxy Detection
        cdn_info = self.detect_cdn_proxy(domain)
        
        # 4. Geographic Analysis
        geo_analysis = self.analyze_geographic_ips(dns_ips + http_ips)
        
        # 5. Compare with expected IP
        if expected_ip:
            comparison = self.compare_with_expected(expected_ip, dns_ips, http_ips)
        else:
            comparison = None
        
        # Tổng hợp kết quả
        analysis_result = {
            'domain': domain,
            'timestamp': datetime.now().isoformat(),
            'dns_resolution': dns_ips,
            'http_request_ips': http_ips,
            'cdn_proxy_info': cdn_info,
            'geographic_analysis': geo_analysis,
            'expected_comparison': comparison
        }
        
        self.results.append(analysis_result)
        self.print_analysis(analysis_result)
        
        return analysis_result
    
    def get_dns_resolution(self, domain):
        """Lấy tất cả IP từ DNS resolution"""
        print(f"[DNS] Resolving {domain}...")
        
        ips = []
        try:
            # A records
            ip = socket.gethostbyname(domain)
            ips.append({
                'type': 'A',
                'ip': ip,
                'source': 'DNS A Record'
            })
            print(f"  A Record: {ip}")
            
            # Try to get all A records (if available)
            try:
                import dns.resolver
                answers = dns.resolver.resolve(domain, 'A')
                all_ips = [str(answer) for answer in answers]
                if len(all_ips) > 1:
                    print(f"  Multiple A Records: {all_ips}")
                    for ip in all_ips:
                        if ip not in [i['ip'] for i in ips]:
                            ips.append({
                                'type': 'A',
                                'ip': ip,
                                'source': 'DNS A Record (Multiple)'
                            })
            except:
                pass
            
        except Exception as e:
            print(f"  [ERROR] DNS resolution failed: {e}")
        
        return ips
    
    def get_http_request_ips(self, domain):
        """Lấy IP từ HTTP requests"""
        print(f"[HTTP] Getting IPs from HTTP requests...")
        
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
                
                # Resolve final domain
                final_ip = socket.gethostbyname(final_domain)
                
                ips.append({
                    'type': 'HTTP',
                    'ip': final_ip,
                    'url': url,
                    'final_url': final_url,
                    'final_domain': final_domain,
                    'status_code': response.status_code,
                    'source': 'HTTP Request'
                })
                
                print(f"  {url} -> {final_url} -> {final_ip}")
                
            except Exception as e:
                print(f"  [ERROR] HTTP request failed for {url}: {e}")
        
        return ips
    
    def detect_cdn_proxy(self, domain):
        """Phát hiện CDN/Proxy"""
        print(f"[CDN] Detecting CDN/Proxy...")
        
        cdn_info = {
            'is_cdn': False,
            'cdn_provider': None,
            'proxy_detected': False,
            'headers': {}
        }
        
        try:
            response = requests.get(f"https://{domain}", timeout=10)
            headers = response.headers
            
            # Check for CDN headers
            cdn_headers = {
                'cf-ray': 'Cloudflare',
                'x-cache': 'Cloudflare/Other CDN',
                'x-served-by': 'Cloudflare',
                'x-amz-cf-id': 'AWS CloudFront',
                'x-cache-lookup': 'AWS CloudFront',
                'server': 'CDN Server',
                'x-powered-by': 'CDN/Proxy'
            }
            
            for header, provider in cdn_headers.items():
                if header in headers:
                    cdn_info['is_cdn'] = True
                    cdn_info['cdn_provider'] = provider
                    cdn_info['headers'][header] = headers[header]
                    print(f"  CDN Detected: {provider} ({header}: {headers[header]})")
            
            # Check for proxy indicators
            proxy_headers = ['x-forwarded-for', 'x-real-ip', 'x-forwarded-proto']
            for header in proxy_headers:
                if header in headers:
                    cdn_info['proxy_detected'] = True
                    cdn_info['headers'][header] = headers[header]
                    print(f"  Proxy Detected: {header}: {headers[header]}")
            
            if not cdn_info['is_cdn'] and not cdn_info['proxy_detected']:
                print("  No CDN/Proxy detected")
                
        except Exception as e:
            print(f"  [ERROR] CDN detection failed: {e}")
        
        return cdn_info
    
    def analyze_geographic_ips(self, ips):
        """Phân tích địa lý của các IP"""
        print(f"[GEO] Analyzing geographic locations...")
        
        geo_analysis = []
        
        for ip_info in ips:
            ip = ip_info['ip']
            try:
                response = requests.get(f'http://ipapi.co/{ip}/json/', timeout=10)
                if response.status_code == 200:
                    geo_data = response.json()
                    
                    geo_info = {
                        'ip': ip,
                        'country': geo_data.get('country_name', 'N/A'),
                        'city': geo_data.get('city', 'N/A'),
                        'region': geo_data.get('region', 'N/A'),
                        'isp': geo_data.get('org', 'N/A'),
                        'asn': geo_data.get('asn', 'N/A'),
                        'type': ip_info.get('type', 'Unknown'),
                        'source': ip_info.get('source', 'Unknown')
                    }
                    
                    geo_analysis.append(geo_info)
                    print(f"  {ip}: {geo_info['country']}, {geo_info['city']} ({geo_info['isp']})")
                    
            except Exception as e:
                print(f"  [ERROR] Geo analysis failed for {ip}: {e}")
        
        return geo_analysis
    
    def compare_with_expected(self, expected_ip, dns_ips, http_ips):
        """So sánh với IP mong đợi"""
        print(f"[COMPARE] Comparing with expected IP: {expected_ip}")
        
        all_ips = []
        all_ips.extend([ip['ip'] for ip in dns_ips])
        all_ips.extend([ip['ip'] for ip in http_ips])
        
        unique_ips = list(set(all_ips))
        
        comparison = {
            'expected_ip': expected_ip,
            'found_ips': unique_ips,
            'matches_expected': expected_ip in unique_ips,
            'ip_differences': [ip for ip in unique_ips if ip != expected_ip],
            'total_unique_ips': len(unique_ips)
        }
        
        if comparison['matches_expected']:
            print(f"  [MATCH] Expected IP {expected_ip} found in results!")
        else:
            print(f"  [DIFFERENT] Expected IP {expected_ip} not found!")
            print(f"  Found IPs: {unique_ips}")
        
        return comparison
    
    def print_analysis(self, analysis):
        """In kết quả phân tích"""
        print("\n" + "=" * 60)
        print("ANALYSIS SUMMARY")
        print("=" * 60)
        
        print(f"Domain: {analysis['domain']}")
        print(f"Timestamp: {analysis['timestamp']}")
        
        print(f"\nDNS Resolution:")
        for ip_info in analysis['dns_resolution']:
            print(f"  - {ip_info['ip']} ({ip_info['source']})")
        
        print(f"\nHTTP Request IPs:")
        for ip_info in analysis['http_request_ips']:
            print(f"  - {ip_info['ip']} ({ip_info['source']})")
        
        if analysis['cdn_proxy_info']['is_cdn']:
            print(f"\nCDN Detected: {analysis['cdn_proxy_info']['cdn_provider']}")
        
        if analysis['cdn_proxy_info']['proxy_detected']:
            print(f"\nProxy Detected: Yes")
        
        print(f"\nGeographic Analysis:")
        for geo in analysis['geographic_analysis']:
            print(f"  - {geo['ip']}: {geo['country']}, {geo['city']} ({geo['isp']})")
        
        if analysis['expected_comparison']:
            comp = analysis['expected_comparison']
            print(f"\nExpected IP Comparison:")
            print(f"  Expected: {comp['expected_ip']}")
            print(f"  Matches: {comp['matches_expected']}")
            if not comp['matches_expected']:
                print(f"  Differences: {comp['ip_differences']}")
    
    def explain_ip_differences(self):
        """Giải thích tại sao IP khác nhau"""
        print("\n" + "=" * 60)
        print("WHY IPs ARE DIFFERENT")
        print("=" * 60)
        
        explanations = [
            "1. LOCAL vs PRODUCTION:",
            "   - Local development: 127.0.0.1 hoặc local IP",
            "   - Production server: IP thực của server hosting",
            "",
            "2. CDN/PROXY SERVICES:",
            "   - Cloudflare, AWS CloudFront, etc.",
            "   - IP hiển thị là IP của CDN, không phải server gốc",
            "",
            "3. LOAD BALANCING:",
            "   - Nhiều server backend",
            "   - IP có thể thay đổi tùy theo request",
            "",
            "4. DNS ROUND ROBIN:",
            "   - Nhiều A records cho cùng domain",
            "   - DNS trả về IP khác nhau mỗi lần query",
            "",
            "5. GEOGRAPHIC ROUTING:",
            "   - CDN route traffic đến server gần nhất",
            "   - IP khác nhau tùy theo vị trí địa lý",
            "",
            "6. CACHING LAYERS:",
            "   - Reverse proxy, caching servers",
            "   - IP có thể là IP của cache server",
            "",
            "7. CONTAINER/CLOUD DEPLOYMENT:",
            "   - Docker, Kubernetes, cloud instances",
            "   - IP động, thay đổi khi restart/redeploy"
        ]
        
        for explanation in explanations:
            print(explanation)
    
    def save_results(self):
        """Lưu kết quả phân tích"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"ip_analysis_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        
        print(f"\n[SAVE] Results saved to: {filename}")

def main():
    """Hàm main"""
    print("IP Analysis Tool")
    print("=" * 30)
    
    tool = IPAnalysisTool()
    
    while True:
        print("\nChon chuc nang:")
        print("1. Phan tich IP differences")
        print("2. Giai thich tai sao IP khac nhau")
        print("3. Thoat")
        
        choice = input("\nNhap lua chon (1-3): ").strip()
        
        if choice == '1':
            domain = input("Nhap domain: ").strip()
            if domain:
                expected_ip = input("Nhap IP mong doi (optional): ").strip()
                if not expected_ip:
                    expected_ip = None
                
                tool.analyze_ip_differences(domain, expected_ip)
                tool.save_results()
        
        elif choice == '2':
            tool.explain_ip_differences()
        
        elif choice == '3':
            print("Tam biet!")
            break
        
        else:
            print("[ERROR] Lua chon khong hop le!")

if __name__ == "__main__":
    main()
