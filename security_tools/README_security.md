# Security Testing Tools

Bộ công cụ kiểm tra bảo mật và penetration testing cho website.

## ⚠️ CẢNH BÁO

**CHỈ SỬ DỤNG TRÊN WEBSITE CỦA BẠN HOẶC CÓ SỰ CHO PHÉP!**

Việc sử dụng các công cụ này trên website không có sự cho phép là bất hợp pháp và có thể dẫn đến hậu quả pháp lý nghiêm trọng.

## 🛠️ Các công cụ

### 1. Security Scanner (`security_scanner.py`)
Tool quét bảo mật cơ bản:
- SQL Injection scanning
- XSS vulnerability detection
- Directory/file enumeration
- Security headers check
- HTTP methods testing
- SSL/TLS configuration
- Login brute force

### 2. Advanced Penetration Tools (`penetration_tools.py`)
Tool penetration testing nâng cao:
- Port scanning
- Subdomain enumeration
- Advanced SQL injection (time-based, boolean-based)
- Command injection
- File inclusion (LFI/RFI)
- Advanced XSS with filter bypass
- CSRF testing
- Session management testing

### 3. Web Exploit Toolkit (`web_exploit_toolkit.py`)
Tool khai thác lỗ hổng:
- SQL injection data extraction
- XSS cookie theft & keylogger
- File upload webshell
- Directory traversal exploitation
- Advanced brute force

## 📦 Cài đặt

```bash
pip install -r requirements_security.txt
```

## 🚀 Sử dụng

### Security Scanner
```bash
python security_scanner.py
```

### Advanced Penetration Tools
```bash
python penetration_tools.py
```

### Web Exploit Toolkit
```bash
python web_exploit_toolkit.py http://target.com
```

### Với tham số
```bash
python web_exploit_toolkit.py http://target.com -d 0.5 -t 15 --threads 20
```

## 📊 Kết quả

Các tool sẽ tạo file JSON chứa kết quả scan:
- `scan_results_YYYYMMDD_HHMMSS.json`
- `penetration_test_YYYYMMDD_HHMMSS.json`
- `exploitation_results_YYYYMMDD_HHMMSS.json`

## 🔍 Các loại lỗ hổng được phát hiện

### Critical (🔴)
- SQL Injection data extraction
- XSS cookie theft
- File upload webshell
- Valid credentials found
- Command injection

### High (🟠)
- SQL Injection
- XSS vulnerabilities
- Directory traversal
- File inclusion
- Missing security headers

### Medium (🟡)
- CSRF vulnerabilities
- Insecure session cookies
- HTTP TRACE method
- Missing HTTPS redirect

### Low (🟢)
- Information disclosure
- Open ports
- Subdomains found

## ⚙️ Cấu hình

### Security Scanner
```python
scanner = SecurityScanner(
    target_url="http://target.com",
    delay=1,        # Delay giữa các request (giây)
    timeout=10,     # Timeout cho mỗi request (giây)
    threads=5       # Số thread song song
)
```

### Advanced Penetration Tools
```python
tools = AdvancedPenetrationTools(
    target_url="http://target.com",
    delay=0.5,      # Delay giữa các request (giây)
    timeout=10      # Timeout cho mỗi request (giây)
)
```

### Web Exploit Toolkit
```python
toolkit = WebExploitToolkit(
    target_url="http://target.com",
    delay=1,        # Delay giữa các request (giây)
    timeout=10,     # Timeout cho mỗi request (giây)
    threads=10      # Số thread song song
)
```

## 🎯 Sử dụng trong code

### Security Scanner
```python
from security_scanner import SecurityScanner

scanner = SecurityScanner("http://target.com")
results = scanner.run_full_scan()
```

### Advanced Penetration Tools
```python
from penetration_tools import AdvancedPenetrationTools

tools = AdvancedPenetrationTools("http://target.com")
results = tools.run_advanced_scan()
```

### Web Exploit Toolkit
```python
from web_exploit_toolkit import WebExploitToolkit

toolkit = WebExploitToolkit("http://target.com")
results = toolkit.run_exploitation()
```

## 📋 Checklist sử dụng

- [ ] Đã có sự cho phép của chủ sở hữu website
- [ ] Đang test trên môi trường development/staging
- [ ] Đã backup dữ liệu quan trọng
- [ ] Hiểu rõ các rủi ro pháp lý
- [ ] Có kế hoạch báo cáo lỗ hổng

## 🔒 Bảo mật

- Không lưu trữ thông tin nhạy cảm
- Xóa file kết quả sau khi sử dụng
- Không chia sẻ kết quả với người không có quyền
- Tuân thủ các quy định pháp luật

## 📚 Tài liệu tham khảo

- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [CVE Database](https://cve.mitre.org/)

## ⚖️ Disclaimer

Các công cụ này được tạo ra chỉ để mục đích giáo dục và kiểm tra bảo mật hợp pháp. Người sử dụng chịu trách nhiệm hoàn toàn về việc sử dụng các công cụ này. Tác giả không chịu trách nhiệm về bất kỳ thiệt hại nào do việc sử dụng sai mục đích.

## 📞 Liên hệ

Nếu phát hiện lỗ hổng bảo mật trong các công cụ này, vui lòng báo cáo qua email hoặc tạo issue trên repository.
