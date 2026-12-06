# AWS Serverless On-Demand Image Resize Service with S3 Caching

**Môn học:** Cloud Computing — Đại Học Sư phạm Kỹ thuật TP.HCM  
**Sinh viên thực hiện:** Nguyễn Chí Thành (MSSV: 24110326)  
**Môi trường triển khai:** AWS Academy Learner Lab

## 1. Tổng quan đề tài
Hệ thống cung cấp dịch vụ xử lý và thay đổi kích thước ảnh động theo yêu cầu (**On-the-Fly Image Resizing**) hoàn toàn theo kiến trúc **Serverless**, kết hợp cơ chế lưu đệm **Cache-Aside** trên Amazon S3 (không sử dụng CloudFront):
- **Endpoint dự kiến:** `GET /img/{size}/{key}`
- **Size Whitelisting:** Chỉ cho phép các kích thước hợp lệ (`100x100`, `300x300`, `600x400`, `1024x768`) nhằm ngăn chặn tấn công tạo vô hạn biến thể ảnh gây tràn dung lượng S3 và tăng chi phí Lambda.

## 2. Kiến trúc hệ thống
![Architecture Diagram](./architecture-diagram.png)

- **Amazon API Gateway:** Tiếp nhận HTTP request từ phía người dùng và kích hoạt hàm Lambda.
- **AWS Lambda (Python + Pillow):** Kiểm tra kích thước hợp lệ (Whitelist), kiểm tra sự tồn tại của ảnh trên S3 Cache (`HeadObject`), thực hiện resize ảnh động khi xảy ra Cache Miss và trả về mã chuyển hướng `HTTP 302 Redirect`.
- **Amazon S3 (`img-resize-origin-24110326`):** Kho lưu trữ ảnh gốc (chặn truy cập công khai).
- **Amazon S3 (`img-resize-cache-24110326`):** Kho lưu trữ ảnh đã resize phục vụ phân phối trực tiếp cho trình duyệt.
- **Amazon CloudWatch:** Giám sát log thực thi và hiệu năng hệ thống.

## 3. Minh chứng & Tiến độ thực hiện (4 Tuần)
- [x] **Tuần 1:** Thiết kế kiến trúc, vẽ sơ đồ hệ thống, khởi tạo hạ tầng S3 (Origin & Cache), cấu hình Bucket Policy, Tags quản trị và kiểm tra quyền IAM `LabRole`. *(Xem ảnh chụp minh chứng tại thư mục [`docs/evidence-week1`](./docs/evidence-week1) và nhật ký tại [`week1-worklog.md`](./week1-worklog.md)).*
- [ ] **Tuần 2:** Đóng gói Lambda Layer (Pillow), lập trình hàm Lambda xử lý resize + cache + whitelist, cấu hình API Gateway.
- [ ] **Tuần 3:** Thiết lập giám sát CloudWatch, tối ưu bộ nhớ RAM Lambda, S3 Lifecycle và tự động hóa triển khai (IaC).
- [ ] **Tuần 4:** Chạy thực nghiệm đo lường độ trễ (Cache Hit vs. Cache Miss), thống kê chi phí AWS, quay video demo và hoàn thiện báo cáo.
