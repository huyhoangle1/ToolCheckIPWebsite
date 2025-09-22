"""
API Discovery Tool
Tool dò tất cả API trong backend của website
"""

import requests
import sys
import os
import json
import re
from urllib.parse import urlparse, urljoin
from datetime import datetime
import threading
import time

# Fix Unicode encoding for Windows console
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

class APIDiscovery:
    """Tool dò API endpoints"""
    
    def __init__(self):
        self.discovered_apis = []
        self.base_url = ""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def discover_apis(self, url):
        """Dò tất cả API trong website"""
        self.base_url = self.normalize_url(url)
        print(f"[INFO] Discovering APIs for: {self.base_url}")
        print("=" * 60)
        
        # 1. Scan common API endpoints
        common_apis = self.scan_common_endpoints()
        
        # 2. Scan from robots.txt
        robots_apis = self.scan_robots_txt()
        
        # 3. Scan from sitemap.xml
        sitemap_apis = self.scan_sitemap()
        
        # 4. Scan from HTML source
        html_apis = self.scan_html_source()
        
        # 5. Scan from JavaScript files
        js_apis = self.scan_javascript_files()
        
        # 6. Scan from response headers
        header_apis = self.scan_response_headers()
        
        # 7. Directory brute force
        brute_apis = self.brute_force_directories()
        
        # 8. Parameter fuzzing
        param_apis = self.parameter_fuzzing()
        
        # Combine all results
        all_apis = []
        all_apis.extend(common_apis)
        all_apis.extend(robots_apis)
        all_apis.extend(sitemap_apis)
        all_apis.extend(html_apis)
        all_apis.extend(js_apis)
        all_apis.extend(header_apis)
        all_apis.extend(brute_apis)
        all_apis.extend(param_apis)
        
        # Remove duplicates
        unique_apis = list(set(all_apis))
        
        # Test APIs
        working_apis = self.test_apis(unique_apis)
        
        self.discovered_apis = working_apis
        
        print(f"\n[RESULT] Found {len(working_apis)} working APIs:")
        for i, api in enumerate(working_apis, 1):
            print(f"  {i}. {api}")
        
        return working_apis
    
    def normalize_url(self, url):
        """Chuẩn hóa URL"""
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        parsed = urlparse(url)
        return f"{parsed.scheme}://{parsed.netloc}"
    
    def scan_common_endpoints(self):
        """Scan các API endpoints phổ biến"""
        print(f"[COMMON] Scanning common API endpoints...")
        apis = []
        
        common_paths = [
            # REST API
            '/api', '/api/v1', '/api/v2', '/api/v3',
            '/api/users', '/api/auth', '/api/login', '/api/logout',
            '/api/data', '/api/upload', '/api/download',
            '/api/admin', '/api/config', '/api/status',
            
            # GraphQL
            '/graphql', '/graphql/v1', '/graphql/v2',
            
            # WebSocket
            '/ws', '/websocket', '/socket.io',
            
            # Admin APIs
            '/admin/api', '/admin/panel', '/admin/dashboard',
            '/administrator', '/wp-admin', '/phpmyadmin',
            
            # Development APIs
            '/dev', '/test', '/staging', '/beta',
            '/debug', '/info', '/health', '/ping',
            
            # File APIs
            '/files', '/uploads', '/downloads', '/static',
            '/assets', '/images', '/media',
            
            # Database APIs
            '/db', '/database', '/mysql', '/postgres',
            '/redis', '/mongodb',
            
            # Service APIs
            '/service', '/services', '/microservice',
            '/gateway', '/proxy', '/loadbalancer',
            
            # Mobile APIs
            '/mobile', '/app', '/ios', '/android',
            
            # Third-party APIs
            '/oauth', '/oauth2', '/sso', '/saml',
            '/payment', '/stripe', '/paypal',
            '/email', '/sms', '/notification'
        ]
        
        for path in common_paths:
            try:
                url = self.base_url + path
                response = self.session.get(url, timeout=5, allow_redirects=False)
                
                if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                    apis.append(url)
                    print(f"  Found: {url} ({response.status_code})")
                
            except Exception as e:
                pass
        
        return apis
    
    def scan_robots_txt(self):
        """Scan robots.txt để tìm API"""
        print(f"[ROBOTS] Scanning robots.txt...")
        apis = []
        
        try:
            url = self.base_url + '/robots.txt'
            response = self.session.get(url, timeout=5)
            
            if response.status_code == 200:
                content = response.text
                lines = content.split('\n')
                
                for line in lines:
                    line = line.strip()
                    if line.startswith('Disallow:') or line.startswith('Allow:'):
                        path = line.split(':', 1)[1].strip()
                        if path and not path.startswith('*'):
                            api_url = self.base_url + path
                            apis.append(api_url)
                            print(f"  Found in robots.txt: {api_url}")
        
        except Exception as e:
            print(f"  [ERROR] robots.txt scan failed: {e}")
        
        return apis
    
    def scan_sitemap(self):
        """Scan sitemap.xml để tìm API"""
        print(f"[SITEMAP] Scanning sitemap.xml...")
        apis = []
        
        sitemap_urls = [
            '/sitemap.xml',
            '/sitemap_index.xml',
            '/sitemaps.xml',
            '/sitemap/sitemap.xml'
        ]
        
        for sitemap_path in sitemap_urls:
            try:
                url = self.base_url + sitemap_path
                response = self.session.get(url, timeout=5)
                
                if response.status_code == 200:
                    content = response.text
                    
                    # Extract URLs from sitemap
                    url_pattern = r'<loc>(.*?)</loc>'
                    found_urls = re.findall(url_pattern, content)
                    
                    for found_url in found_urls:
                        if '/api' in found_url or '/admin' in found_url:
                            apis.append(found_url)
                            print(f"  Found in sitemap: {found_url}")
            except Exception as e:
                pass
        
        return apis
    
    def scan_html_source(self):
        """Scan HTML source để tìm API"""
        print(f"[HTML] Scanning HTML source...")
        apis = []
        
        try:
            response = self.session.get(self.base_url, timeout=10)
            if response.status_code == 200:
                content = response.text
                
                # Find API URLs in HTML
                patterns = [
                    r'["\']([^"\']*\/api\/[^"\']*)["\']',
                    r'["\']([^"\']*\/admin\/[^"\']*)["\']',
                    r'["\']([^"\']*\/graphql[^"\']*)["\']',
                    r'["\']([^"\']*\/ws[^"\']*)["\']',
                    r'["\']([^"\']*\/websocket[^"\']*)["\']'
                ]
                
                for pattern in patterns:
                    matches = re.findall(pattern, content, re.IGNORECASE)
                    for match in matches:
                        if match.startswith('/'):
                            api_url = self.base_url + match
                        elif match.startswith('http'):
                            api_url = match
                        else:
                            api_url = urljoin(self.base_url, match)
                        
                        apis.append(api_url)
                        print(f"  Found in HTML: {api_url}")
        
        except Exception as e:
            print(f"  [ERROR] HTML scan failed: {e}")
        
        return apis
    
    def scan_javascript_files(self):
        """Scan JavaScript files để tìm API"""
        print(f"[JS] Scanning JavaScript files...")
        apis = []
        
        try:
            response = self.session.get(self.base_url, timeout=10)
            if response.status_code == 200:
                content = response.text
                
                # Find JS files
                js_pattern = r'<script[^>]*src=["\']([^"\']*\.js[^"\']*)["\']'
                js_files = re.findall(js_pattern, content, re.IGNORECASE)
                
                for js_file in js_files:
                    if js_file.startswith('/'):
                        js_url = self.base_url + js_file
                    else:
                        js_url = urljoin(self.base_url, js_file)
                    
                    try:
                        js_response = self.session.get(js_url, timeout=5)
                        if js_response.status_code == 200:
                            js_content = js_response.text
                            
                            # Find API URLs in JS
                            api_patterns = [
                                r'["\']([^"\']*\/api\/[^"\']*)["\']',
                                r'["\']([^"\']*\/admin\/[^"\']*)["\']',
                                r'["\']([^"\']*\/graphql[^"\']*)["\']',
                                r'fetch\(["\']([^"\']*)["\']',
                                r'axios\.[a-z]+\(["\']([^"\']*)["\']',
                                r'\.get\(["\']([^"\']*)["\']',
                                r'\.post\(["\']([^"\']*)["\']'
                            ]
                            
                            for pattern in api_patterns:
                                matches = re.findall(pattern, js_content, re.IGNORECASE)
                                for match in matches:
                                    if match.startswith('/'):
                                        api_url = self.base_url + match
                                    elif match.startswith('http'):
                                        api_url = match
                                    else:
                                        api_url = urljoin(self.base_url, match)
                                    
                                    apis.append(api_url)
                                    print(f"  Found in JS: {api_url}")
                    
                    except Exception as e:
                        pass
        
        except Exception as e:
            print(f"  [ERROR] JS scan failed: {e}")
        
        return apis
    
    def scan_response_headers(self):
        """Scan response headers để tìm API"""
        print(f"[HEADERS] Scanning response headers...")
        apis = []
        
        try:
            response = self.session.get(self.base_url, timeout=10)
            
            # Check for API-related headers
            api_headers = [
                'x-api-version', 'x-api-key', 'x-api-endpoint',
                'x-graphql-endpoint', 'x-websocket-url',
                'x-admin-url', 'x-service-url'
            ]
            
            for header in api_headers:
                if header in response.headers:
                    value = response.headers[header]
                    if value.startswith('/'):
                        api_url = self.base_url + value
                    elif value.startswith('http'):
                        api_url = value
                    else:
                        api_url = urljoin(self.base_url, value)
                    
                    apis.append(api_url)
                    print(f"  Found in headers: {api_url}")
        
        except Exception as e:
            print(f"  [ERROR] Headers scan failed: {e}")
        
        return apis
    
    def brute_force_directories(self):
        """Brute force directories để tìm API"""
        print(f"[BRUTE] Brute forcing directories...")
        apis = []
        
        common_dirs = [
            'api', 'admin', 'graphql', 'ws', 'websocket',
            'rest', 'v1', 'v2', 'v3', 'dev', 'test',
            'staging', 'beta', 'debug', 'info', 'health',
            'ping', 'status', 'config', 'settings',
            'users', 'auth', 'login', 'logout', 'register',
            'data', 'upload', 'download', 'files', 'media',
            'assets', 'static', 'images', 'css', 'js',
            'db', 'database', 'mysql', 'postgres', 'redis',
            'service', 'services', 'microservice', 'gateway',
            'proxy', 'loadbalancer', 'mobile', 'app',
            'ios', 'android', 'oauth', 'oauth2', 'sso',
            'saml', 'payment', 'stripe', 'paypal',
            'email', 'sms', 'notification'
        ]
        
        for directory in common_dirs:
            try:
                url = self.base_url + '/' + directory
                response = self.session.get(url, timeout=3, allow_redirects=False)
                
                if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                    apis.append(url)
                    print(f"  Found directory: {url} ({response.status_code})")
                
            except Exception as e:
                pass
        
        return apis
    
    def parameter_fuzzing(self):
        """Parameter fuzzing để tìm API"""
        print(f"[FUZZ] Parameter fuzzing...")
        apis = []
        
        common_params = [
            'api', 'endpoint', 'url', 'callback', 'jsonp',
            'format', 'output', 'response', 'data',
            'action', 'method', 'cmd', 'command',
            'query', 'search', 'filter', 'sort',
            'page', 'limit', 'offset', 'count',
            'id', 'key', 'token', 'auth', 'access'
        ]
        
        for param in common_params:
            try:
                url = self.base_url + f'?{param}=test'
                response = self.session.get(url, timeout=3)
                
                if response.status_code in [200, 201, 202, 204, 400, 401, 403, 405, 500]:
                    # Check if response looks like API
                    content_type = response.headers.get('content-type', '').lower()
                    if 'json' in content_type or 'xml' in content_type:
                        apis.append(url)
                        print(f"  Found API param: {url}")
                
            except Exception as e:
                pass
        
        return apis
    
    def test_apis(self, apis):
        """Test APIs để xác định API hoạt động"""
        print(f"[TEST] Testing {len(apis)} discovered APIs...")
        working_apis = []
        
        def test_api(api):
            try:
                response = self.session.get(api, timeout=5, allow_redirects=False)
                
                if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                    working_apis.append(api)
                    print(f"  Working: {api} ({response.status_code})")
                
            except Exception as e:
                pass
        
        # Test APIs in parallel
        threads = []
        for api in apis:
            thread = threading.Thread(target=test_api, args=(api,))
            threads.append(thread)
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        return working_apis
    
    def save_results(self, apis):
        """Lưu kết quả"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"discovered_apis_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Base URL: {self.base_url}\n")
            f.write(f"Timestamp: {datetime.now().isoformat()}\n")
            f.write(f"Total APIs found: {len(apis)}\n\n")
            
            for i, api in enumerate(apis, 1):
                f.write(f"{i}. {api}\n")
        
        print(f"\n[SAVE] Results saved to: {filename}")

def main():
    """Hàm main"""
    print("API Discovery Tool")
    print("=" * 30)
    
    tool = APIDiscovery()
    
    while True:
        print("\nChon chuc nang:")
        print("1. Do tat ca API trong website")
        print("2. Thoat")
        
        choice = input("\nNhap lua chon (1-2): ").strip()
        
        if choice == '1':
            url = input("Nhap URL website: ").strip()
            if url:
                apis = tool.discover_apis(url)
                tool.save_results(apis)
        
        elif choice == '2':
            print("Tam biet!")
            break
        
        else:
            print("[ERROR] Lua chon khong hop le!")

if __name__ == "__main__":
    main()
