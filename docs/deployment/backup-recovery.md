# Quy Trình Sao Lưu & Khôi Phục Dữ Liệu (`docs/deployment/backup-recovery.md`)

> **Nguyên tắc vàng của giáo trình:** *"Backup chưa từng khôi phục thử thì coi như chưa có backup."*

## Kế hoạch thiết lập & diễn tập ở Tuần 11 (`W11-T03`)
1. **Chiến lược sao lưu tự động:**
   - Chạy cronjob lúc `02:00` sáng hằng ngày: xuất bản sao lưu nén định dạng custom (`pg_dump -Fc`) của PostgreSQL.
   - Chính sách lưu giữ (Retention): Xóa tự động bản cũ quá 14 ngày trên VPS và đồng bộ bản sao lưu ra storage ngoài VPS.
2. **Biên bản diễn tập Khôi phục (Disaster Recovery Drill — Bắt buộc thực hiện ở Tuần 11):**
   - [ ] Bước 1: Tạo bản sao lưu thực tế bằng `backup.sh`.
   - [ ] Bước 2: Giả lập sự cố xóa dữ liệu thử nghiệm.
   - [ ] Bước 3: Thực hiện `pg_restore --clean` và đo thời gian khôi phục thực tế (mục tiêu RTO ≤ 1 giờ).
   - [ ] Bước 4: Kiểm chứng toàn vẹn dữ liệu trên ứng dụng và ghi biên bản kết quả vào file này.
