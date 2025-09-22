"""
Advanced API Scanner
Tool dò sâu tất cả API trong hệ thống website
"""

import requests
import sys
import os
import json
import re
import time
import threading
from urllib.parse import urlparse, urljoin, parse_qs
from datetime import datetime
import itertools
from concurrent.futures import ThreadPoolExecutor, as_completed

# Fix Unicode encoding for Windows console
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
    sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

class AdvancedAPIScanner:
    """Tool dò sâu API endpoints"""
    
    def __init__(self):
        self.discovered_apis = set()
        self.base_url = ""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive'
        })
        self.thread_lock = threading.Lock()
    
    def scan_all_apis(self, url):
        """Dò tất cả API trong hệ thống"""
        self.base_url = self.normalize_url(url)
        print(f"[INFO] Advanced API scanning for: {self.base_url}")
        print("=" * 70)
        
        # 1. Deep directory scanning
        print(f"[1/10] Deep directory scanning...")
        dir_apis = self.deep_directory_scan()
        
        # 2. API version scanning
        print(f"[2/10] API version scanning...")
        version_apis = self.scan_api_versions()
        
        # 3. HTTP method scanning
        print(f"[3/10] HTTP method scanning...")
        method_apis = self.scan_http_methods()
        
        # 4. Parameter discovery
        print(f"[4/10] Parameter discovery...")
        param_apis = self.discover_parameters()
        
        # 5. File extension scanning
        print(f"[5/10] File extension scanning...")
        ext_apis = self.scan_file_extensions()
        
        # 6. Framework-specific scanning
        print(f"[6/10] Framework-specific scanning...")
        framework_apis = self.scan_frameworks()
        
        # 7. Authentication endpoints
        print(f"[7/10] Authentication endpoints...")
        auth_apis = self.scan_auth_endpoints()
        
        # 8. Admin/Management APIs
        print(f"[8/10] Admin/Management APIs...")
        admin_apis = self.scan_admin_apis()
        
        # 9. Database/Service APIs
        print(f"[9/10] Database/Service APIs...")
        service_apis = self.scan_service_apis()
        
        # 10. Custom wordlist scanning
        print(f"[10/10] Custom wordlist scanning...")
        custom_apis = self.scan_custom_wordlist()
        
        # Combine all results
        all_apis = set()
        all_apis.update(dir_apis)
        all_apis.update(version_apis)
        all_apis.update(method_apis)
        all_apis.update(param_apis)
        all_apis.update(ext_apis)
        all_apis.update(framework_apis)
        all_apis.update(auth_apis)
        all_apis.update(admin_apis)
        all_apis.update(service_apis)
        all_apis.update(custom_apis)
        
        # Test all discovered APIs
        print(f"\n[TEST] Testing {len(all_apis)} discovered APIs...")
        working_apis = self.test_apis_parallel(list(all_apis))
        
        self.discovered_apis = working_apis
        
        print(f"\n[RESULT] Found {len(working_apis)} working APIs:")
        for i, api in enumerate(sorted(working_apis), 1):
            print(f"  {i:3d}. {api}")
        
        return working_apis
    
    def normalize_url(self, url):
        """Chuẩn hóa URL"""
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        parsed = urlparse(url)
        return f"{parsed.scheme}://{parsed.netloc}"
    
    def deep_directory_scan(self):
        """Deep directory scanning"""
        apis = set()
        
        # Common API directories
        api_dirs = [
            'api', 'apis', 'rest', 'graphql', 'rpc', 'soap',
            'v1', 'v2', 'v3', 'v4', 'v5', 'latest', 'current',
            'admin', 'administrator', 'panel', 'dashboard',
            'dev', 'development', 'test', 'testing', 'staging',
            'beta', 'alpha', 'preview', 'demo', 'sandbox',
            'internal', 'private', 'secure', 'protected',
            'public', 'open', 'external', 'partner',
            'mobile', 'app', 'ios', 'android', 'web',
            'frontend', 'backend', 'server', 'service',
            'microservice', 'gateway', 'proxy', 'loadbalancer',
            'auth', 'authentication', 'authorization', 'login',
            'user', 'users', 'account', 'accounts', 'profile',
            'data', 'database', 'db', 'mysql', 'postgres',
            'redis', 'mongodb', 'elasticsearch', 'solr',
            'file', 'files', 'upload', 'download', 'media',
            'image', 'images', 'video', 'videos', 'audio',
            'document', 'documents', 'pdf', 'doc', 'xls',
            'config', 'configuration', 'settings', 'options',
            'log', 'logs', 'logging', 'monitor', 'monitoring',
            'health', 'status', 'ping', 'heartbeat', 'alive',
            'metrics', 'analytics', 'stats', 'statistics',
            'report', 'reports', 'export', 'import', 'sync',
            'webhook', 'callback', 'notification', 'alert',
            'email', 'sms', 'push', 'message', 'chat',
            'payment', 'billing', 'invoice', 'order', 'cart',
            'shop', 'store', 'product', 'products', 'catalog',
            'search', 'query', 'filter', 'sort', 'pagination',
            'cache', 'caching', 'session', 'cookie', 'token',
            'oauth', 'oauth2', 'saml', 'sso', 'jwt',
            'swagger', 'openapi', 'docs', 'documentation',
            'help', 'support', 'contact', 'about', 'info'
        ]
        
        # Nested directory combinations
        nested_dirs = [
            'api/v1', 'api/v2', 'api/v3', 'api/latest',
            'admin/api', 'admin/panel', 'admin/dashboard',
            'dev/api', 'test/api', 'staging/api',
            'mobile/api', 'app/api', 'web/api',
            'auth/api', 'user/api', 'data/api',
            'file/api', 'config/api', 'log/api',
            'health/api', 'status/api', 'metrics/api',
            'payment/api', 'webhook/api', 'oauth/api'
        ]
        
        all_dirs = api_dirs + nested_dirs
        
        # Scan with different HTTP methods
        methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS']
        
        def scan_directory(directory):
            dir_apis = set()
            for method in methods:
                try:
                    url = self.base_url + '/' + directory
                    response = self.session.request(method, url, timeout=3, allow_redirects=False)
                    
                    if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                        dir_apis.add(url)
                        print(f"  Found: {method} {url} ({response.status_code})")
                except:
                    pass
            return dir_apis
        
        # Use thread pool for parallel scanning
        with ThreadPoolExecutor(max_workers=20) as executor:
            futures = [executor.submit(scan_directory, directory) for directory in all_dirs]
            for future in as_completed(futures):
                apis.update(future.result())
        
        return apis
    
    def scan_api_versions(self):
        """Scan API versions"""
        apis = set()
        
        version_patterns = [
            'v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9', 'v10',
            '1.0', '1.1', '1.2', '2.0', '2.1', '2.2', '3.0', '3.1',
            'latest', 'current', 'stable', 'beta', 'alpha', 'dev', 'test'
        ]
        
        base_paths = ['api', 'rest', 'graphql', 'rpc', 'soap']
        
        for base_path in base_paths:
            for version in version_patterns:
                try:
                    url = self.base_url + f'/{base_path}/{version}'
                    response = self.session.get(url, timeout=3, allow_redirects=False)
                    
                    if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                        apis.add(url)
                        print(f"  Found: {url} ({response.status_code})")
                except:
                    pass
        
        return apis
    
    def scan_http_methods(self):
        """Scan different HTTP methods"""
        apis = set()
        
        common_paths = [
            'api', 'api/v1', 'api/v2', 'admin', 'admin/api',
            'auth', 'login', 'logout', 'user', 'users',
            'data', 'file', 'upload', 'download', 'config'
        ]
        
        methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS', 'TRACE']
        
        for path in common_paths:
            for method in methods:
                try:
                    url = self.base_url + '/' + path
                    response = self.session.request(method, url, timeout=3, allow_redirects=False)
                    
                    if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                        apis.add(f"{method} {url}")
                        print(f"  Found: {method} {url} ({response.status_code})")
                except:
                    pass
        
        return apis
    
    def discover_parameters(self):
        """Discover API parameters"""
        apis = set()
        
        # Common API parameters
        params = [
            'api', 'endpoint', 'url', 'callback', 'jsonp',
            'format', 'output', 'response', 'data', 'json',
            'xml', 'csv', 'pdf', 'excel', 'html', 'text',
            'action', 'method', 'cmd', 'command', 'exec',
            'query', 'search', 'filter', 'sort', 'order',
            'page', 'limit', 'offset', 'count', 'size',
            'id', 'key', 'token', 'auth', 'access', 'secret',
            'user', 'username', 'email', 'password', 'pass',
            'admin', 'root', 'super', 'master', 'owner',
            'debug', 'test', 'dev', 'staging', 'prod',
            'version', 'v', 'api_version', 'client_version',
            'timestamp', 'time', 'date', 'created', 'updated',
            'status', 'state', 'active', 'enabled', 'disabled',
            'type', 'category', 'tag', 'label', 'name',
            'value', 'content', 'body', 'payload', 'data'
        ]
        
        base_paths = ['api', 'admin', 'auth', 'user', 'data', 'file']
        
        for base_path in base_paths:
            for param in params:
                try:
                    url = self.base_url + f'/{base_path}?{param}=test'
                    response = self.session.get(url, timeout=3)
                    
                    if response.status_code in [200, 201, 202, 204, 400, 401, 403, 405, 500]:
                        # Check if response looks like API
                        content_type = response.headers.get('content-type', '').lower()
                        if 'json' in content_type or 'xml' in content_type or 'api' in response.text.lower():
                            apis.add(url)
                            print(f"  Found: {url}")
                except:
                    pass
        
        return apis
    
    def scan_file_extensions(self):
        """Scan file extensions"""
        apis = set()
        
        extensions = [
            '.json', '.xml', '.yaml', '.yml', '.csv', '.txt',
            '.php', '.asp', '.aspx', '.jsp', '.py', '.rb',
            '.js', '.ts', '.jsx', '.tsx', '.vue', '.svelte',
            '.html', '.htm', '.css', '.scss', '.sass',
            '.sql', '.db', '.sqlite', '.mdb', '.accdb',
            '.log', '.txt', '.md', '.rst', '.doc', '.pdf',
            '.zip', '.tar', '.gz', '.rar', '.7z',
            '.exe', '.msi', '.deb', '.rpm', '.dmg',
            '.jpg', '.jpeg', '.png', '.gif', '.svg', '.ico',
            '.mp4', '.avi', '.mov', '.wmv', '.flv',
            '.mp3', '.wav', '.flac', '.aac', '.ogg'
        ]
        
        base_paths = ['api', 'admin', 'data', 'file', 'upload', 'download']
        
        for base_path in base_paths:
            for ext in extensions:
                try:
                    url = self.base_url + f'/{base_path}{ext}'
                    response = self.session.get(url, timeout=3, allow_redirects=False)
                    
                    if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                        apis.add(url)
                        print(f"  Found: {url} ({response.status_code})")
                except:
                    pass
        
        return apis
    
    def scan_frameworks(self):
        """Scan framework-specific endpoints"""
        apis = set()
        
        # Laravel
        laravel_paths = [
            'api', 'api/v1', 'api/v2', 'admin', 'admin/api',
            'auth', 'login', 'logout', 'register', 'password',
            'user', 'users', 'profile', 'settings', 'config',
            'file', 'files', 'upload', 'download', 'media',
            'data', 'database', 'migration', 'seed', 'tinker',
            'queue', 'job', 'schedule', 'cache', 'session',
            'log', 'logs', 'debug', 'test', 'artisan'
        ]
        
        # Django
        django_paths = [
            'api', 'api/v1', 'api/v2', 'admin', 'admin/api',
            'auth', 'login', 'logout', 'register', 'password',
            'user', 'users', 'profile', 'settings', 'config',
            'file', 'files', 'upload', 'download', 'media',
            'data', 'database', 'migration', 'migrate', 'shell',
            'celery', 'task', 'beat', 'cache', 'session',
            'log', 'logs', 'debug', 'test', 'manage'
        ]
        
        # Express.js
        express_paths = [
            'api', 'api/v1', 'api/v2', 'admin', 'admin/api',
            'auth', 'login', 'logout', 'register', 'password',
            'user', 'users', 'profile', 'settings', 'config',
            'file', 'files', 'upload', 'download', 'media',
            'data', 'database', 'migration', 'seed', 'console',
            'queue', 'job', 'cron', 'cache', 'session',
            'log', 'logs', 'debug', 'test', 'npm'
        ]
        
        # Spring Boot
        spring_paths = [
            'api', 'api/v1', 'api/v2', 'admin', 'admin/api',
            'auth', 'login', 'logout', 'register', 'password',
            'user', 'users', 'profile', 'settings', 'config',
            'file', 'files', 'upload', 'download', 'media',
            'data', 'database', 'migration', 'flyway', 'liquibase',
            'queue', 'job', 'scheduler', 'cache', 'session',
            'log', 'logs', 'debug', 'test', 'actuator'
        ]
        
        all_framework_paths = laravel_paths + django_paths + express_paths + spring_paths
        
        for path in all_framework_paths:
            try:
                url = self.base_url + '/' + path
                response = self.session.get(url, timeout=3, allow_redirects=False)
                
                if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                    apis.add(url)
                    print(f"  Found: {url} ({response.status_code})")
            except:
                pass
        
        return apis
    
    def scan_auth_endpoints(self):
        """Scan authentication endpoints"""
        apis = set()
        
        auth_paths = [
            'auth', 'authentication', 'authorization', 'login', 'logout',
            'register', 'signup', 'signin', 'signout', 'password',
            'reset', 'forgot', 'change', 'update', 'verify',
            'confirm', 'activate', 'deactivate', 'suspend',
            'oauth', 'oauth2', 'saml', 'sso', 'jwt', 'token',
            'refresh', 'revoke', 'invalidate', 'session',
            'cookie', 'remember', 'forgot', 'recovery',
            '2fa', 'mfa', 'totp', 'sms', 'email', 'phone',
            'social', 'google', 'facebook', 'twitter', 'github',
            'linkedin', 'microsoft', 'apple', 'discord', 'slack'
        ]
        
        for path in auth_paths:
            try:
                url = self.base_url + '/' + path
                response = self.session.get(url, timeout=3, allow_redirects=False)
                
                if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                    apis.add(url)
                    print(f"  Found: {url} ({response.status_code})")
            except:
                pass
        
        return apis
    
    def scan_admin_apis(self):
        """Scan admin/management APIs"""
        apis = set()
        
        admin_paths = [
            'admin', 'administrator', 'panel', 'dashboard', 'control',
            'manage', 'management', 'console', 'backend', 'cms',
            'super', 'root', 'master', 'owner', 'boss', 'chief',
            'system', 'sys', 'config', 'configuration', 'settings',
            'options', 'preferences', 'profile', 'account', 'user',
            'users', 'member', 'members', 'staff', 'employee',
            'role', 'roles', 'permission', 'permissions', 'access',
            'security', 'audit', 'log', 'logs', 'monitor',
            'status', 'health', 'ping', 'alive', 'heartbeat',
            'metrics', 'analytics', 'stats', 'statistics', 'report',
            'backup', 'restore', 'export', 'import', 'sync',
            'update', 'upgrade', 'install', 'uninstall', 'deploy'
        ]
        
        for path in admin_paths:
            try:
                url = self.base_url + '/' + path
                response = self.session.get(url, timeout=3, allow_redirects=False)
                
                if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                    apis.add(url)
                    print(f"  Found: {url} ({response.status_code})")
            except:
                pass
        
        return apis
    
    def scan_service_apis(self):
        """Scan service APIs"""
        apis = set()
        
        service_paths = [
            'service', 'services', 'microservice', 'microservices',
            'gateway', 'proxy', 'loadbalancer', 'router', 'bridge',
            'database', 'db', 'mysql', 'postgres', 'redis', 'mongodb',
            'elasticsearch', 'solr', 'lucene', 'cassandra', 'couchdb',
            'file', 'files', 'storage', 's3', 'gcs', 'azure',
            'email', 'mail', 'smtp', 'imap', 'pop3', 'sendgrid',
            'sms', 'text', 'message', 'notification', 'alert',
            'push', 'fcm', 'apns', 'onesignal', 'pusher',
            'payment', 'billing', 'invoice', 'stripe', 'paypal',
            'webhook', 'callback', 'event', 'trigger', 'action',
            'queue', 'job', 'task', 'worker', 'cron', 'schedule',
            'cache', 'caching', 'memcached', 'varnish', 'cloudflare',
            'cdn', 'static', 'assets', 'media', 'image', 'video',
            'search', 'query', 'index', 'crawl', 'spider', 'bot',
            'api', 'rest', 'graphql', 'rpc', 'soap', 'grpc'
        ]
        
        for path in service_paths:
            try:
                url = self.base_url + '/' + path
                response = self.session.get(url, timeout=3, allow_redirects=False)
                
                if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                    apis.add(url)
                    print(f"  Found: {url} ({response.status_code})")
            except:
                pass
        
        return apis
    
    def scan_custom_wordlist(self):
        """Scan custom wordlist"""
        apis = set()
        
        # Custom wordlist based on common patterns
        custom_words = [
            'index', 'home', 'main', 'default', 'start', 'begin',
            'list', 'all', 'get', 'fetch', 'retrieve', 'load',
            'create', 'new', 'add', 'insert', 'save', 'store',
            'update', 'edit', 'modify', 'change', 'alter',
            'delete', 'remove', 'destroy', 'clear', 'reset',
            'search', 'find', 'lookup', 'query', 'filter',
            'sort', 'order', 'arrange', 'group', 'categorize',
            'count', 'total', 'sum', 'average', 'min', 'max',
            'export', 'import', 'download', 'upload', 'sync',
            'backup', 'restore', 'clone', 'copy', 'duplicate',
            'test', 'debug', 'log', 'trace', 'monitor',
            'status', 'health', 'ping', 'alive', 'ready',
            'config', 'settings', 'options', 'preferences',
            'help', 'docs', 'documentation', 'guide', 'manual',
            'version', 'info', 'about', 'contact', 'support'
        ]
        
        for word in custom_words:
            try:
                url = self.base_url + '/' + word
                response = self.session.get(url, timeout=3, allow_redirects=False)
                
                if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                    apis.add(url)
                    print(f"  Found: {url} ({response.status_code})")
            except:
                pass
        
        return apis
    
    def test_apis_parallel(self, apis):
        """Test APIs in parallel"""
        working_apis = set()
        
        def test_api(api):
            try:
                if api.startswith(('GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS', 'TRACE')):
                    method, url = api.split(' ', 1)
                    response = self.session.request(method, url, timeout=5, allow_redirects=False)
                else:
                    response = self.session.get(api, timeout=5, allow_redirects=False)
                
                if response.status_code in [200, 201, 202, 204, 301, 302, 401, 403, 405, 500]:
                    return api
            except:
                pass
            return None
        
        # Use thread pool for parallel testing
        with ThreadPoolExecutor(max_workers=50) as executor:
            futures = [executor.submit(test_api, api) for api in apis]
            for future in as_completed(futures):
                result = future.result()
                if result:
                    working_apis.add(result)
        
        return working_apis
    
    def save_results(self, apis):
        """Lưu kết quả"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"advanced_apis_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Base URL: {self.base_url}\n")
            f.write(f"Timestamp: {datetime.now().isoformat()}\n")
            f.write(f"Total APIs found: {len(apis)}\n\n")
            
            for i, api in enumerate(sorted(apis), 1):
                f.write(f"{i:4d}. {api}\n")
        
        print(f"\n[SAVE] Results saved to: {filename}")

def main():
    """Hàm main"""
    print("Advanced API Scanner")
    print("=" * 30)
    
    tool = AdvancedAPIScanner()
    
    while True:
        print("\nChon chuc nang:")
        print("1. Do sau tat ca API trong he thong")
        print("2. Thoat")
        
        try:
            choice = input("\nNhap lua chon (1-2): ").strip()
            
            if choice == '1':
                url = input("Nhap URL website: ").strip()
                if url:
                    apis = tool.scan_all_apis(url)
                    tool.save_results(apis)
            
            elif choice == '2':
                print("Tam biet!")
                break
            
            else:
                print("[ERROR] Lua chon khong hop le!")
        except KeyboardInterrupt:
            print("\n\nTam biet!")
            break
        except Exception as e:
            print(f"[ERROR] Loi: {e}")

if __name__ == "__main__":
    main()
