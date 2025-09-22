"""
CRUD API Lister Tool
Tool liệt kê các hàm CRUD và GET API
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

class CRUDAPIList:
    """Tool liệt kê CRUD và GET APIs"""
    
    def __init__(self):
        self.all_apis = set()
        self.base_url = ""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def list_crud_apis(self, url):
        """Liệt kê các hàm CRUD và GET API"""
        self.base_url = self.normalize_url(url)
        print(f"[INFO] Listing CRUD and GET APIs for: {self.base_url}")
        print("=" * 70)
        
        # 1. CRUD Operations
        print(f"[1/4] CRUD Operations...")
        crud_apis = self.get_crud_operations()
        
        # 2. GET Operations
        print(f"[2/4] GET Operations...")
        get_apis = self.get_get_operations()
        
        # 3. Common Resources
        print(f"[3/4] Common Resources...")
        resource_apis = self.get_common_resources()
        
        # 4. API Endpoints
        print(f"[4/4] API Endpoints...")
        endpoint_apis = self.get_api_endpoints()
        
        # Combine all results
        all_apis = set()
        all_apis.update(crud_apis)
        all_apis.update(get_apis)
        all_apis.update(resource_apis)
        all_apis.update(endpoint_apis)
        
        self.all_apis = all_apis
        
        print(f"\n[RESULT] Found {len(all_apis)} CRUD and GET APIs:")
        for i, api in enumerate(sorted(all_apis), 1):
            print(f"  {i:4d}. {api}")
        
        return all_apis
    
    def normalize_url(self, url):
        """Chuẩn hóa URL"""
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        parsed = urlparse(url)
        return f"{parsed.scheme}://{parsed.netloc}"
    
    def get_crud_operations(self):
        """Lấy CRUD operations"""
        apis = set()
        
        # Common resources
        resources = [
            'user', 'users', 'customer', 'customers', 'client', 'clients',
            'product', 'products', 'item', 'items', 'order', 'orders',
            'post', 'posts', 'article', 'articles', 'blog', 'blogs',
            'comment', 'comments', 'review', 'reviews', 'rating', 'ratings',
            'category', 'categories', 'tag', 'tags', 'label', 'labels',
            'file', 'files', 'document', 'documents', 'image', 'images',
            'video', 'videos', 'audio', 'audios', 'media', 'medias',
            'data', 'datas', 'content', 'contents', 'page', 'pages',
            'config', 'configs', 'setting', 'settings', 'option', 'options',
            'profile', 'profiles', 'account', 'accounts', 'session', 'sessions',
            'token', 'tokens', 'key', 'keys', 'secret', 'secrets',
            'log', 'logs', 'audit', 'audits', 'history', 'histories',
            'report', 'reports', 'stat', 'stats', 'metric', 'metrics',
            'notification', 'notifications', 'message', 'messages',
            'email', 'emails', 'sms', 'smss', 'push', 'pushes',
            'webhook', 'webhooks', 'callback', 'callbacks', 'event', 'events',
            'job', 'jobs', 'task', 'tasks', 'queue', 'queues',
            'payment', 'payments', 'billing', 'billings', 'invoice', 'invoices',
            'subscription', 'subscriptions', 'plan', 'plans', 'package', 'packages',
            'location', 'locations', 'address', 'addresses', 'geo', 'geos',
            'search', 'searches', 'query', 'queries', 'filter', 'filters',
            'export', 'exports', 'import', 'imports', 'backup', 'backups',
            'migration', 'migrations', 'seed', 'seeds', 'test', 'tests'
        ]
        
        # CRUD operations
        operations = [
            ('GET', 'list', 'all'),
            ('GET', 'show', 'detail'),
            ('GET', 'view', 'display'),
            ('GET', 'find', 'search'),
            ('GET', 'filter', 'query'),
            ('POST', 'create', 'new'),
            ('POST', 'store', 'save'),
            ('POST', 'add', 'insert'),
            ('PUT', 'update', 'edit'),
            ('PUT', 'modify', 'change'),
            ('PATCH', 'patch', 'partial'),
            ('DELETE', 'delete', 'remove'),
            ('DELETE', 'destroy', 'destroy'),
            ('DELETE', 'clear', 'reset')
        ]
        
        # Generate CRUD APIs
        for resource in resources:
            for method, action, alias in operations:
                # Basic CRUD
                apis.add(f"{method} {self.base_url}/api/{resource}")
                apis.add(f"{method} {self.base_url}/api/{resource}s")
                
                # With actions
                apis.add(f"{method} {self.base_url}/api/{resource}/{action}")
                apis.add(f"{method} {self.base_url}/api/{resource}s/{action}")
                
                # With ID
                apis.add(f"{method} {self.base_url}/api/{resource}/{{id}}")
                apis.add(f"{method} {self.base_url}/api/{resource}s/{{id}}")
                apis.add(f"{method} {self.base_url}/api/{resource}/{{id}}/{action}")
                apis.add(f"{method} {self.base_url}/api/{resource}s/{{id}}/{action}")
                
                # RESTful patterns
                apis.add(f"{method} {self.base_url}/{resource}")
                apis.add(f"{method} {self.base_url}/{resource}s")
                apis.add(f"{method} {self.base_url}/{resource}/{{id}}")
                apis.add(f"{method} {self.base_url}/{resource}s/{{id}}")
        
        return apis
    
    def get_get_operations(self):
        """Lấy GET operations"""
        apis = set()
        
        # Common GET endpoints
        get_endpoints = [
            'api', 'api/v1', 'api/v2', 'api/v3',
            'admin', 'admin/api', 'admin/dashboard',
            'auth', 'login', 'logout', 'register',
            'user', 'users', 'profile', 'settings',
            'data', 'database', 'db', 'mysql',
            'file', 'files', 'upload', 'download',
            'config', 'configuration', 'settings',
            'log', 'logs', 'audit', 'monitor',
            'status', 'health', 'ping', 'alive',
            'metrics', 'analytics', 'stats', 'report',
            'search', 'query', 'filter', 'sort',
            'export', 'import', 'backup', 'restore',
            'test', 'debug', 'info', 'help',
            'docs', 'documentation', 'swagger',
            'openapi', 'schema', 'spec'
        ]
        
        for endpoint in get_endpoints:
            apis.add(f"GET {self.base_url}/{endpoint}")
        
        # GET with parameters
        params = [
            'id', 'key', 'token', 'auth', 'access',
            'user', 'username', 'email', 'password',
            'page', 'limit', 'offset', 'count', 'size',
            'sort', 'order', 'filter', 'search', 'query',
            'format', 'output', 'response', 'data',
            'version', 'v', 'api_version', 'client_version',
            'timestamp', 'time', 'date', 'created', 'updated',
            'status', 'state', 'active', 'enabled', 'disabled',
            'type', 'category', 'tag', 'label', 'name'
        ]
        
        for endpoint in get_endpoints:
            for param in params:
                apis.add(f"GET {self.base_url}/{endpoint}?{param}=value")
        
        return apis
    
    def get_common_resources(self):
        """Lấy common resources"""
        apis = set()
        
        # Common resource patterns
        resources = [
            'user', 'users', 'customer', 'customers', 'client', 'clients',
            'product', 'products', 'item', 'items', 'order', 'orders',
            'post', 'posts', 'article', 'articles', 'blog', 'blogs',
            'comment', 'comments', 'review', 'reviews', 'rating', 'ratings',
            'category', 'categories', 'tag', 'tags', 'label', 'labels',
            'file', 'files', 'document', 'documents', 'image', 'images',
            'video', 'videos', 'audio', 'audios', 'media', 'medias',
            'data', 'datas', 'content', 'contents', 'page', 'pages',
            'config', 'configs', 'setting', 'settings', 'option', 'options',
            'profile', 'profiles', 'account', 'accounts', 'session', 'sessions',
            'token', 'tokens', 'key', 'keys', 'secret', 'secrets',
            'log', 'logs', 'audit', 'audits', 'history', 'histories',
            'report', 'reports', 'stat', 'stats', 'metric', 'metrics',
            'notification', 'notifications', 'message', 'messages',
            'email', 'emails', 'sms', 'smss', 'push', 'pushes',
            'webhook', 'webhooks', 'callback', 'callbacks', 'event', 'events',
            'job', 'jobs', 'task', 'tasks', 'queue', 'queues',
            'payment', 'payments', 'billing', 'billings', 'invoice', 'invoices',
            'subscription', 'subscriptions', 'plan', 'plans', 'package', 'packages',
            'location', 'locations', 'address', 'addresses', 'geo', 'geos',
            'search', 'searches', 'query', 'queries', 'filter', 'filters',
            'export', 'exports', 'import', 'imports', 'backup', 'backups',
            'migration', 'migrations', 'seed', 'seeds', 'test', 'tests'
        ]
        
        # HTTP methods for resources
        methods = ['GET', 'POST', 'PUT', 'PATCH', 'DELETE']
        
        for resource in resources:
            for method in methods:
                # Basic resource
                apis.add(f"{method} {self.base_url}/api/{resource}")
                apis.add(f"{method} {self.base_url}/api/{resource}s")
                
                # With ID
                apis.add(f"{method} {self.base_url}/api/{resource}/{{id}}")
                apis.add(f"{method} {self.base_url}/api/{resource}s/{{id}}")
                
                # RESTful
                apis.add(f"{method} {self.base_url}/{resource}")
                apis.add(f"{method} {self.base_url}/{resource}s")
                apis.add(f"{method} {self.base_url}/{resource}/{{id}}")
                apis.add(f"{method} {self.base_url}/{resource}s/{{id}}")
        
        return apis
    
    def get_api_endpoints(self):
        """Lấy API endpoints"""
        apis = set()
        
        # Common API endpoints
        endpoints = [
            'api', 'api/v1', 'api/v2', 'api/v3', 'api/latest',
            'rest', 'rest/v1', 'rest/v2', 'rest/v3',
            'graphql', 'graphql/v1', 'graphql/v2',
            'rpc', 'rpc/v1', 'rpc/v2',
            'soap', 'soap/v1', 'soap/v2',
            'admin', 'admin/api', 'admin/panel', 'admin/dashboard',
            'auth', 'authentication', 'authorization',
            'login', 'logout', 'register', 'signup', 'signin',
            'password', 'reset', 'forgot', 'change', 'update',
            'verify', 'confirm', 'activate', 'deactivate',
            'oauth', 'oauth2', 'saml', 'sso', 'jwt', 'token',
            'refresh', 'revoke', 'invalidate', 'session',
            'user', 'users', 'profile', 'profiles', 'account', 'accounts',
            'data', 'database', 'db', 'mysql', 'postgres', 'redis',
            'mongodb', 'elasticsearch', 'solr', 'cassandra',
            'file', 'files', 'upload', 'download', 'media', 'assets',
            'image', 'images', 'video', 'videos', 'audio', 'audios',
            'document', 'documents', 'pdf', 'doc', 'xls', 'zip',
            'config', 'configuration', 'settings', 'options', 'preferences',
            'log', 'logs', 'logging', 'audit', 'audits', 'monitor',
            'status', 'health', 'ping', 'alive', 'heartbeat',
            'metrics', 'analytics', 'stats', 'statistics', 'report', 'reports',
            'search', 'query', 'filter', 'sort', 'order', 'pagination',
            'export', 'import', 'backup', 'restore', 'sync', 'clone',
            'test', 'debug', 'info', 'help', 'docs', 'documentation',
            'swagger', 'openapi', 'schema', 'spec', 'guide', 'manual',
            'webhook', 'callback', 'event', 'trigger', 'action',
            'queue', 'job', 'task', 'worker', 'cron', 'schedule',
            'cache', 'caching', 'memcached', 'varnish', 'cloudflare',
            'cdn', 'static', 'assets', 'media', 'image', 'video',
            'payment', 'billing', 'invoice', 'stripe', 'paypal',
            'email', 'mail', 'smtp', 'imap', 'pop3', 'sendgrid',
            'sms', 'text', 'message', 'notification', 'alert',
            'push', 'fcm', 'apns', 'onesignal', 'pusher',
            'mobile', 'app', 'ios', 'android', 'web', 'desktop',
            'frontend', 'backend', 'server', 'client', 'gateway',
            'proxy', 'loadbalancer', 'router', 'bridge',
            'service', 'services', 'microservice', 'microservices',
            'internal', 'private', 'secure', 'protected',
            'public', 'open', 'external', 'partner',
            'dev', 'development', 'test', 'testing', 'staging',
            'beta', 'alpha', 'preview', 'demo', 'sandbox'
        ]
        
        # HTTP methods
        methods = ['GET', 'POST', 'PUT', 'PATCH', 'DELETE', 'HEAD', 'OPTIONS']
        
        for endpoint in endpoints:
            for method in methods:
                apis.add(f"{method} {self.base_url}/{endpoint}")
        
        return apis
    
    def save_results(self, apis):
        """Lưu kết quả"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"crud_api_list_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Base URL: {self.base_url}\n")
            f.write(f"Timestamp: {datetime.now().isoformat()}\n")
            f.write(f"Total CRUD and GET APIs listed: {len(apis)}\n\n")
            
            for i, api in enumerate(sorted(apis), 1):
                f.write(f"{i:4d}. {api}\n")
        
        print(f"\n[SAVE] Results saved to: {filename}")

def main():
    """Hàm main"""
    print("CRUD API Lister Tool")
    print("=" * 30)
    
    tool = CRUDAPIList()
    
    while True:
        print("\nChon chuc nang:")
        print("1. Liet ke CRUD va GET APIs")
        print("2. Thoat")
        
        try:
            choice = input("\nNhap lua chon (1-2): ").strip()
            
            if choice == '1':
                url = input("Nhap URL website: ").strip()
                if url:
                    apis = tool.list_crud_apis(url)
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
