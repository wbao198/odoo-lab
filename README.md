# Huỳnh Quang Bảo 079207006037
# Odoo 19 ERP Lab

Odoo 19.0 Community + PostgreSQL 15 chạy bằng Docker Compose, kèm 3 addon tự viết.
Môi trường: Windows 11, Docker Desktop (WSL 2).

## Cách chạy
```
git clone https://github.com/wbao198/odoo-lab.git
cd odoo-lab
copy .env.example .env
copy config\odoo.conf.example config\odoo.conf
docker compose up -d
```
## Repo này quản lý những gì
```
| File / thư mục | Vai trò |
|---|---|
| `compose.yaml` | Định nghĩa 2 service: Odoo 19.0 và PostgreSQL 15, volume dữ liệu, cổng 8069 |
| `.env.example` | Mẫu biến môi trường (user, mật khẩu DB, cổng) |
| `config/odoo.conf.example` | Mẫu cấu hình Odoo (master password, addons_path) |
| `addons/lab_equipment` | Lab 5: quản lý thiết bị CNTT (model, view, ACL, dữ liệu mẫu, test) |
| `addons/lab_sale_extension` | Lab 6: thêm Internal Project Code vào báo giá (kế thừa `sale.order`) |
| `addons/lab_equipment_request` | Lab 7: workflow duyệt yêu cầu mua thiết bị (phân quyền, record rule, test) |
| `docs/screenshots/LAB1..LAB8` | Ảnh minh chứng của 8 lab |
| `.gitignore` | Chặn các file không được commit |
```
## Các tệp và thư mục KHÔNG đưa lên Git Repo (Cấu hình trong `.gitignore`)
* **`.env` và `config/odoo.conf`**: Chứa mật khẩu kết nối database PostgreSQL và Master Password quản trị thực tế.
* **`backups/` và các tệp dump (`.zip`, `.dump`, `.sql`)**: Dữ liệu sao lưu dung lượng lớn và chứa thông tin nghiệp vụ.
* **Docker Named Volumes (`db_data`, `odoo_data`)**: Dữ liệu cơ sở dữ liệu PostgreSQL và filestore tệp đính kèm chạy ở môi trường local.
* **Mã nguồn lõi (Core) của Odoo**: Không tải hay chỉnh sửa trực tiếp mã nguồn lõi của Odoo; chỉ quản lý phần mở rộng qua thư mục `addons/`.
* **Tệp rác biên dịch và cấu hình cá nhân**: Thư mục `__pycache__/`, các tệp `*.py[cod]`, `.DS_Store` (macOS) và cấu hình IDE cá nhân `.vscode/`.[cite: 7, 9, 19, 38]
## Tóm tắt các giai đoạn thực hiện (Lab 1 – Lab 8)
```
1. **Dựng hạ tầng Docker:** Cài đặt Docker Desktop (WSL 2), kéo image `odoo:19.0` & `postgres:15`, khởi chạy stack qua `docker compose up -d`.
2. **Cấu hình hệ thống & Phân quyền:** Tạo database `odoo_lab`, cài đặt các ứng dụng lõi (*CRM, Sales, Purchase, Inventory, Invoicing*), thiết lập công ty (*ABC Trading & Manufacturing*, tiền tệ `VND`) và phân quyền cho các vai trò nhân viên.
3. **Khai báo Master Data:** Nhập danh mục đối tác (`CUS001`, `SUP001`) và sản phẩm (`P001`, `P002`, `KIT-01`, `SV001`).
4. **Quy trình ERP liên thông:** Thực hành luồng **Purchase-to-Pay** (RFQ → PO → Receipt → Vendor Bill) và **Order-to-Cash** (CRM Opportunity → Quotation → SO → Delivery → Invoice).
5. **Custom Module `lab_equipment`:** Xây dựng ứng dụng quản lý thiết bị nội bộ (ORM models, computed field tính tổng tiền, SQL constraints, ACL phân quyền).
6. **Custom Module `lab_sale_extension`:** Kế thừa `sale.order` và view XML để bổ sung trường `Internal Project Code` (không sao chép khi nhân bản đơn).
7. **Kiểm thử (UAT & Automated Test):** Chạy kiểm thử thủ công và kiểm thử tự động `TransactionCase` trên database test độc lập (`odoo_lab_test`).
8. **Vận hành & Backup/Restore:** Sao lưu đồng bộ DB + Filestore định dạng `.zip`, khôi phục kiểm chứng sang database `odoo_lab_restore_test` và quản lý mã nguồn theo quy trình Branch / Pull Request.
```
