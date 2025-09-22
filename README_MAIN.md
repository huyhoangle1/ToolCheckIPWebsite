# 🛠️ Tool Management System

Hệ thống quản lý các công cụ bảo mật và automation với giao diện đồ họa.

## 📁 Cấu trúc thư mục

```
tool/
├── main.py                          # Ứng dụng chính
├── README_MAIN.md                   # Tài liệu này
├── selenium_tools/                  # Công cụ Selenium
│   ├── selenium_login_tool.py       # Tool đăng nhập tự động
│   ├── config.py                    # Cấu hình
│   ├── example.py                   # Ví dụ sử dụng
│   ├── env_example.txt             # File cấu hình mẫu
│   └── requirements.txt             # Dependencies
├── security_tools/                  # Công cụ bảo mật
│   ├── security_scanner.py          # Scanner bảo mật cơ bản
│   ├── penetration_tools.py         # Penetration testing nâng cao
│   ├── web_exploit_toolkit.py       # Khai thác lỗ hổng
│   ├── requirements_security.txt    # Dependencies
│   └── README_security.md          # Tài liệu bảo mật
├── domain_tools/                    # Công cụ domain/IP
│   ├── domain_ip_tool.py           # Tool phân tích domain đầy đủ
│   └── quick_domain_ip.py          # Tool nhanh domain/IP
├── forms/                          # Giao diện đồ họa
│   ├── selenium_form.py            # Form Selenium Tools
│   ├── security_form.py            # Form Security Tools
│   └── domain_form.py              # Form Domain Tools
└── utils/                          # Tiện ích
    ├── requirements.txt            # Dependencies chung
    └── README.md                   # Tài liệu Selenium
```

## 🚀 Cài đặt và sử dụng

### 1. Cài đặt dependencies

```bash
# Cài đặt tất cả dependencies
python main.py
# Chọn "📦 Install Dependencies" trong menu

# Hoặc cài đặt thủ công
pip install -r selenium_tools/requirements.txt
pip install -r security_tools/requirements_security.txt
```

### 2. Chạy ứng dụng chính

```bash
python main.py
```

### 3. Chạy từng tool riêng lẻ

```bash
# Selenium Tools
python forms/selenium_form.py

# Security Tools  
python forms/security_form.py

# Domain Tools
python forms/domain_form.py
```

## 🔧 Các công cụ có sẵn

### 🔐 Selenium Tools
- **Auto Login Tool**: Tự động đăng nhập vào website
- **Config Management**: Quản lý cấu hình đăng nhập
- **Examples**: Các ví dụ sử dụng
- **Logs**: Xem logs chi tiết

### 🔒 Security Tools
- **Security Scanner**: Quét lỗ hổng bảo mật cơ bản
  - SQL Injection scanning
  - XSS vulnerability detection
  - Directory/file enumeration
  - Security headers check
  - SSL/TLS configuration
  - Login brute force

- **Penetration Tools**: Penetration testing nâng cao
  - Port scanning
  - Subdomain enumeration
  - Advanced SQL injection
  - Command injection
  - File inclusion (LFI/RFI)
  - Advanced XSS
  - CSRF testing
  - Session management testing

- **Exploit Toolkit**: Khai thác lỗ hổng
  - SQL injection data extraction
  - XSS cookie theft & keylogger
  - File upload webshell
  - Directory traversal exploitation
  - Advanced brute force

### 🌐 Domain Tools
- **Domain Analysis**: Phân tích domain và IP đầy đủ
  - Domain → IP resolution
  - IP → Domain (reverse DNS)
  - DNS records (A, AAAA, MX, NS, TXT, SOA...)
  - WHOIS information
  - IP geolocation
  - Port scanning
  - Subdomain enumeration

- **Quick Tools**: Công cụ nhanh
  - Domain → IP
  - IP → Domain
  - IP information
  - Batch processing

## 🎯 Tính năng chính

### ✨ Giao diện đồ họa
- **Main Application**: Cửa sổ chính quản lý tất cả tools
- **Form-based Tools**: Giao diện form cho từng nhóm công cụ
- **Real-time Results**: Hiển thị kết quả real-time
- **Progress Tracking**: Theo dõi tiến trình thực hiện

### 📊 Quản lý kết quả
- **JSON Export**: Lưu kết quả dưới dạng JSON
- **Log Management**: Quản lý và xem logs
- **Result Viewer**: Xem kết quả chi tiết
- **File Management**: Lưu/load kết quả

### ⚙️ Cấu hình linh hoạt
- **Environment Variables**: Cấu hình qua file .env
- **Custom Settings**: Tùy chỉnh tham số cho từng tool
- **Preset Configs**: Cấu hình mặc định sẵn có

## 🔒 Bảo mật

### ⚠️ Cảnh báo quan trọng
**CHỈ SỬ DỤNG CÁC CÔNG CỤ BẢO MẬT TRÊN WEBSITE CỦA BẠN HOẶC CÓ SỰ CHO PHÉP!**

Việc sử dụng các công cụ penetration testing trên website không có sự cho phép là bất hợp pháp và có thể dẫn đến hậu quả pháp lý nghiêm trọng.

### 🛡️ Best Practices
- Luôn test trên môi trường development/staging
- Backup dữ liệu trước khi test
- Báo cáo lỗ hổng một cách có trách nhiệm
- Tuân thủ các quy định pháp luật

## 📚 Tài liệu

### 📖 Hướng dẫn sử dụng
- **Selenium Tools**: `selenium_tools/README.md`
- **Security Tools**: `security_tools/README_security.md`
- **Domain Tools**: Xem trong ứng dụng

### 🔧 Cấu hình
- **Selenium**: `selenium_tools/.env`
- **Security**: Cấu hình trong form
- **Domain**: Cấu hình trong form

### 📊 Kết quả
- **Scan Results**: `*_results_*.json`
- **Logs**: `*.log`
- **Screenshots**: `screenshots/`

## 🚀 Quick Start

1. **Cài đặt**:
   ```bash
   python main.py
   # Chọn "📦 Install Dependencies"
   ```

2. **Chạy Selenium Tools**:
   ```bash
   # Trong main.py, chọn "🔐 Selenium Tools" → "🚀 Auto Login Tool"
   ```

3. **Chạy Security Scanner**:
   ```bash
   # Trong main.py, chọn "🔒 Security Tools" → "🔍 Security Scanner"
   ```

4. **Chạy Domain Analysis**:
   ```bash
   # Trong main.py, chọn "🌐 Domain Tools" → "🔍 Domain Analysis"
   ```

## 🐛 Troubleshooting

### Lỗi cài đặt dependencies
```bash
# Cài đặt từng package riêng lẻ
pip install selenium
pip install requests
pip install beautifulsoup4
pip install dnspython
pip install python-whois
```

### Lỗi WebDriver
- Tool sẽ tự động tải WebDriver
- Nếu lỗi, cài đặt thủ công Chrome/Firefox/Edge

### Lỗi permissions
- Chạy với quyền administrator nếu cần
- Kiểm tra firewall settings

## 📞 Hỗ trợ

- **Issues**: Tạo issue trên repository
- **Documentation**: Xem tài liệu trong từng thư mục
- **Examples**: Chạy các ví dụ có sẵn

## 📄 License

MIT License - Xem file LICENSE để biết thêm chi tiết.

## 🔄 Changelog

### Version 1.0.0
- ✅ Selenium Auto Login Tools
- ✅ Security Scanner & Penetration Tools
- ✅ Domain & IP Analysis Tools
- ✅ Graphical User Interface
- ✅ Result Management
- ✅ Configuration Management

---

**⚠️ Disclaimer**: Các công cụ này được tạo ra chỉ để mục đích giáo dục và kiểm tra bảo mật hợp pháp. Người sử dụng chịu trách nhiệm hoàn toàn về việc sử dụng các công cụ này.
