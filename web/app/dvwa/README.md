

\# DVWA - Web Application Security Testing



\## 1. Giới thiệu



DVWA (Damn Vulnerable Web Application) là ứng dụng Web được thiết kế có chủ đích chứa các lỗ hổng bảo mật nhằm phục vụ học tập và kiểm thử bảo mật ứng dụng Web.



Trong đề tài FTP và Web an toàn, DVWA được sử dụng làm môi trường thực nghiệm kiểm thử bảo mật Web.



\## 2. Môi trường thực nghiệm



\- Operating System: Ubuntu

\- Container Platform: Docker

\- Application: DVWA

\- Docker Image: vulnerables/web-dvwa

\- Container Name: anhdung

\- Host Port: 60

\- Container Port: 80



\## 3. Danh sách các bài thực hành



1\. Brute Force

2\. Command Injection

3\. CSRF

4\. File Inclusion

5\. File Upload

6\. Insecure CAPTCHA

7\. SQL Injection

8\. SQL Injection (Blind)

9\. Weak Session IDs

10\. XSS (DOM)

11\. XSS (Reflected)

12\. XSS (Stored)

13\. CSP Bypass

14\. JavaScript



\## 4. Triển khai



Cài đặt Docker trên Ubuntu:



```bash

sudo apt update

sudo apt install docker.io -y

sudo systemctl enable --now docker

```



Từ thư mục gốc repository, chạy:



```bash

sudo bash web/scripts/run-dvwa.sh

```



\## 5. Truy cập



```text

http://IP\_UBUNTU:60

```



Thay IP\_UBUNTU bằng địa chỉ IP thực tế của máy chạy Docker.



\## 6. Mục đích thực nghiệm



Sử dụng các module DVWA để nghiên cứu và thực hành kiểm thử các dạng lỗ hổng bảo mật ứng dụng Web.



\## 7. Lưu ý bảo mật



DVWA là ứng dụng cố ý chứa lỗ hổng. Chỉ triển khai trong môi trường lab riêng biệt, không công khai ra Internet.



