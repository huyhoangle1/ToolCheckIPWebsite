"""
API Lister Tool
Tool liệt kê tất cả API có thể có trong website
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

class APIList:
    """Tool liệt kê API endpoints"""
    
    def __init__(self):
        self.all_apis = set()
        self.base_url = ""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def list_all_apis(self, url):
        """Liệt kê tất cả API có thể có"""
        self.base_url = self.normalize_url(url)
        print(f"[INFO] Listing all possible APIs for: {self.base_url}")
        print("=" * 70)
        
        # 1. Common API directories
        print(f"[1/8] Common API directories...")
        common_apis = self.get_common_directories()
        
        # 2. API versions
        print(f"[2/8] API versions...")
        version_apis = self.get_api_versions()
        
        # 3. HTTP methods
        print(f"[3/8] HTTP methods...")
        method_apis = self.get_http_methods()
        
        # 4. Parameters
        print(f"[4/8] Parameters...")
        param_apis = self.get_parameters()
        
        # 5. File extensions
        print(f"[5/8] File extensions...")
        ext_apis = self.get_file_extensions()
        
        # 6. Framework-specific
        print(f"[6/8] Framework-specific...")
        framework_apis = self.get_framework_apis()
        
        # 7. Authentication
        print(f"[7/8] Authentication...")
        auth_apis = self.get_auth_apis()
        
        # 8. Admin/Management
        print(f"[8/8] Admin/Management...")
        admin_apis = self.get_admin_apis()
        
        # Combine all results
        all_apis = set()
        all_apis.update(common_apis)
        all_apis.update(version_apis)
        all_apis.update(method_apis)
        all_apis.update(param_apis)
        all_apis.update(ext_apis)
        all_apis.update(framework_apis)
        all_apis.update(auth_apis)
        all_apis.update(admin_apis)
        
        self.all_apis = all_apis
        
        print(f"\n[RESULT] Found {len(all_apis)} possible APIs:")
        for i, api in enumerate(sorted(all_apis), 1):
            print(f"  {i:4d}. {api}")
        
        return all_apis
    
    def normalize_url(self, url):
        """Chuẩn hóa URL"""
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        parsed = urlparse(url)
        return f"{parsed.scheme}://{parsed.netloc}"
    
    def get_common_directories(self):
        """Lấy common API directories"""
        apis = set()
        
        common_dirs = [
            # Basic API
            'api', 'apis', 'rest', 'graphql', 'rpc', 'soap',
            'v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9', 'v10',
            'latest', 'current', 'stable', 'beta', 'alpha', 'dev', 'test',
            
            # Admin
            'admin', 'administrator', 'panel', 'dashboard', 'control',
            'manage', 'management', 'console', 'backend', 'cms',
            'super', 'root', 'master', 'owner', 'boss', 'chief',
            
            # System
            'system', 'sys', 'config', 'configuration', 'settings',
            'options', 'preferences', 'profile', 'account', 'user',
            'users', 'member', 'members', 'staff', 'employee',
            
            # Security
            'auth', 'authentication', 'authorization', 'login', 'logout',
            'register', 'signup', 'signin', 'signout', 'password',
            'reset', 'forgot', 'change', 'update', 'verify',
            'confirm', 'activate', 'deactivate', 'suspend',
            'oauth', 'oauth2', 'saml', 'sso', 'jwt', 'token',
            'refresh', 'revoke', 'invalidate', 'session',
            'cookie', 'remember', 'forgot', 'recovery',
            '2fa', 'mfa', 'totp', 'sms', 'email', 'phone',
            'social', 'google', 'facebook', 'twitter', 'github',
            'linkedin', 'microsoft', 'apple', 'discord', 'slack',
            
            # Data
            'data', 'database', 'db', 'mysql', 'postgres', 'redis',
            'mongodb', 'elasticsearch', 'solr', 'lucene', 'cassandra',
            'couchdb', 'sqlite', 'mariadb', 'oracle', 'sqlserver',
            
            # Files
            'file', 'files', 'storage', 's3', 'gcs', 'azure',
            'upload', 'download', 'media', 'image', 'images',
            'video', 'videos', 'audio', 'document', 'documents',
            'pdf', 'doc', 'xls', 'zip', 'tar', 'gz', 'rar', '7z',
            
            # Services
            'service', 'services', 'microservice', 'microservices',
            'gateway', 'proxy', 'loadbalancer', 'router', 'bridge',
            'email', 'mail', 'smtp', 'imap', 'pop3', 'sendgrid',
            'sms', 'text', 'message', 'notification', 'alert',
            'push', 'fcm', 'apns', 'onesignal', 'pusher',
            'payment', 'billing', 'invoice', 'stripe', 'paypal',
            'webhook', 'callback', 'event', 'trigger', 'action',
            
            # Queue & Jobs
            'queue', 'job', 'task', 'worker', 'cron', 'schedule',
            'celery', 'rabbitmq', 'kafka', 'sqs', 'beanstalkd',
            
            # Cache
            'cache', 'caching', 'memcached', 'varnish', 'cloudflare',
            'cdn', 'static', 'assets', 'media', 'image', 'video',
            
            # Search
            'search', 'query', 'index', 'crawl', 'spider', 'bot',
            'elasticsearch', 'solr', 'lucene', 'sphinx',
            
            # Monitoring
            'monitor', 'monitoring', 'log', 'logs', 'logging',
            'audit', 'debug', 'trace', 'health', 'status',
            'ping', 'alive', 'heartbeat', 'metrics', 'analytics',
            'stats', 'statistics', 'report', 'reports',
            
            # Development
            'dev', 'development', 'test', 'testing', 'staging',
            'beta', 'alpha', 'preview', 'demo', 'sandbox',
            'debug', 'info', 'help', 'docs', 'documentation',
            'guide', 'manual', 'tutorial', 'example', 'sample',
            
            # Mobile & App
            'mobile', 'app', 'ios', 'android', 'web', 'desktop',
            'frontend', 'backend', 'server', 'client',
            
            # Business
            'shop', 'store', 'product', 'products', 'catalog',
            'cart', 'checkout', 'order', 'orders', 'customer',
            'customers', 'client', 'clients', 'partner', 'partners',
            
            # Content
            'content', 'post', 'posts', 'article', 'articles',
            'blog', 'news', 'page', 'pages', 'category', 'categories',
            'tag', 'tags', 'comment', 'comments', 'review', 'reviews',
            
            # Communication
            'chat', 'message', 'messages', 'conversation', 'conversations',
            'forum', 'forums', 'discussion', 'discussions', 'thread',
            'threads', 'topic', 'topics', 'post', 'posts',
            
            # Geographic
            'location', 'locations', 'address', 'addresses', 'geo',
            'geography', 'country', 'countries', 'state', 'states',
            'city', 'cities', 'region', 'regions', 'zone', 'zones',
            
            # Time
            'time', 'date', 'dates', 'calendar', 'schedule', 'schedules',
            'event', 'events', 'meeting', 'meetings', 'appointment',
            'appointments', 'booking', 'bookings', 'reservation', 'reservations'
        ]
        
        for directory in common_dirs:
            apis.add(f"{self.base_url}/{directory}")
        
        return apis
    
    def get_api_versions(self):
        """Lấy API versions"""
        apis = set()
        
        versions = [
            'v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9', 'v10',
            '1.0', '1.1', '1.2', '2.0', '2.1', '2.2', '3.0', '3.1',
            'latest', 'current', 'stable', 'beta', 'alpha', 'dev', 'test'
        ]
        
        base_paths = ['api', 'rest', 'graphql', 'rpc', 'soap']
        
        for base_path in base_paths:
            for version in versions:
                apis.add(f"{self.base_url}/{base_path}/{version}")
        
        return apis
    
    def get_http_methods(self):
        """Lấy HTTP methods"""
        apis = set()
        
        methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS', 'TRACE']
        common_paths = [
            'api', 'api/v1', 'api/v2', 'admin', 'admin/api',
            'auth', 'login', 'logout', 'user', 'users',
            'data', 'file', 'upload', 'download', 'config'
        ]
        
        for path in common_paths:
            for method in methods:
                apis.add(f"{method} {self.base_url}/{path}")
        
        return apis
    
    def get_parameters(self):
        """Lấy parameters"""
        apis = set()
        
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
                apis.add(f"{self.base_url}/{base_path}?{param}=value")
        
        return apis
    
    def get_file_extensions(self):
        """Lấy file extensions"""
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
                apis.add(f"{self.base_url}/{base_path}{ext}")
        
        return apis
    
    def get_framework_apis(self):
        """Lấy framework-specific APIs"""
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
            apis.add(f"{self.base_url}/{path}")
        
        return apis
    
    def get_auth_apis(self):
        """Lấy authentication APIs"""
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
            apis.add(f"{self.base_url}/{path}")
        
        return apis
    
    def get_admin_apis(self):
        """Lấy admin/management APIs"""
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
            apis.add(f"{self.base_url}/{path}")
        
        return apis
    
    def save_results(self, apis):
        """Lưu kết quả"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"api_list_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Base URL: {self.base_url}\n")
            f.write(f"Timestamp: {datetime.now().isoformat()}\n")
            f.write(f"Total APIs listed: {len(apis)}\n\n")
            
            for i, api in enumerate(sorted(apis), 1):
                f.write(f"{i:4d}. {api}\n")
        
        print(f"\n[SAVE] Results saved to: {filename}")

def main():
    """Hàm main"""
    print("API Lister Tool")
    print("=" * 30)
    
    tool = APIList()
    
    while True:
        print("\nChon chuc nang:")
        print("1. Liet ke tat ca API co the co")
        print("2. Thoat")
        
        try:
            choice = input("\nNhap lua chon (1-2): ").strip()
            
            if choice == '1':
                url = input("Nhap URL website: ").strip()
                if url:
                    apis = tool.list_all_apis(url)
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
