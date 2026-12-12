# Odoo 19 ERP Lab

Odoo 19.0 Community + PostgreSQL 15 chạy bằng Docker Compose, kèm 2 addon tự viết.

## Yêu cầu
- Docker Desktop (Windows dùng WSL 2)
- Git, VS Code

## Cách chạy
1. Clone repo:
   ```
   git clone https://github.com/<tên-m>/odoo-lab.git
   cd odoo-lab
   ```
2. Tạo file cấu hình từ mẫu rồi đổi mật khẩu:
   ```
   copy .env.example .env
   copy config\odoo.conf.example config\odoo.conf
   ```
   - `.env`: đổi `POSTGRES_PASSWORD`
   - `config/odoo.conf`: đổi `admin_passwd` (khác mật khẩu DB)
3. Chạy:
   ```
   docker compose up -d
   ```
4. Mở http://localhost:8069, tạo database `odoo_lab` (bỏ Demo data, Country: Vietnam).

## Addon
- `addons/lab_equipment`: quản lý thiết bị CNTT (category, equipment, ACL, view).
- `addons/lab_sale_extension`: thêm Internal Project Code vào sale.order.

Cài addon: bật Developer Mode → Apps → Update Apps List → tìm và Activate.

## Lưu ý
- `.env` và `config/odoo.conf` chứa mật khẩu, **không commit**.
- Không dùng `docker compose down -v` (xóa dữ liệu).

## Môi trường
Odoo 19.0 Community, PostgreSQL 15, Windows 11 + Docker Desktop (WSL 2).