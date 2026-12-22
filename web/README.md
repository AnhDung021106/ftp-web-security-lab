

\# Web Security Testing



Thư mục này chứa các thành phần phục vụ triển khai và thực nghiệm kiểm thử bảo mật ứng dụng Web trong đề tài.



\## 1. Công cụ thực nghiệm



\- DVWA (Damn Vulnerable Web Application)

\- Docker

\- Ubuntu



\## 2. Cấu trúc thư mục



```text

web/

├── app/

│   └── dvwa/

│       └── README.md

├── scripts/

│   └── run-dvwa.sh

└── README.md

```



\## 3. Triển khai



Cài Docker trên Ubuntu và chạy từ thư mục gốc repository:



```bash

sudo bash web/scripts/run-dvwa.sh

```



\## 4. Kiểm tra



```bash

sudo docker ps

```



\## 5. Truy cập



```text

http://IP\_UBUNTU:60

```



\## 6. Tài liệu



Xem `app/dvwa/README.md` để biết danh sách các bài thực hành và hướng dẫn triển khai DVWA.



