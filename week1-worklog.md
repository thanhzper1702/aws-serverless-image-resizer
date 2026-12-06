# Nhật Ký Công Việc Tuần 1 (Weekly Worklog - Week 1)

- **Đề tài:** On-Demand (On-the-Fly) Image Resize Service with S3 Caching (Serverless)
- **Sinh viên thực hiện:** Nguyễn Chí Thành — MSSV: `24110326`
- **Account ID (AWS Learner Lab):** `5748-3658-5943` | **Region:** `us-east-1`
- **Tổng thời gian thực hiện:** 9.0 giờ (Đạt yêu cầu tối thiểu 8 giờ/tuần)

| Ngày | Nội dung công việc | Kết quả / Minh chứng | Thời gian |
| :--- | :--- | :--- | :---: |
| 04/12/2026 | Tìm hiểu yêu cầu đề tài, giới hạn môi trường AWS Learner Lab (`LabRole`, Region `us-east-1`, không dùng CloudFront). | Chốt quy ước API `GET /img/{size}/{key}` và danh sách Size Whitelist (`100x100`, `300x300`, `600x400`, `1024x768`). | 2.5 giờ |
| 05/12/2026 | Thiết kế luồng hoạt động Cache Hit / Cache Miss và vẽ sơ đồ kiến trúc chi tiết trên Draw.io. | Xuất file sơ đồ kiến trúc `architecture-diagram.png`. | 2.5 giờ |
| 06/12/2026 | Khởi tạo hạ tầng nền tảng trên AWS Learner Lab: tạo 2 S3 Buckets (`img-resize-origin-24110326` private và `img-resize-cache-24110326` public-read), cấu hình Bucket Policy, gắn Tag (`Project`, `Owner`), kiểm tra `LabRole` và upload bộ dữ liệu ảnh mẫu (JPG, PNG, file lớn 4.1 MB). | Đã lưu ảnh chụp màn hình minh chứng tại `docs/evidence-week1/`. | 4.0 giờ |

### Ghi chú sử dụng công cụ AI hỗ trợ
- Sử dụng AI (Gemini) đề phân tích đề tài, tìm hiểu về các công nghệ sử dụng, tham khảo cấu trúc cú pháp JSON của S3 Bucket Policy, tham khảo sơ đồ kiến trúc, định dạng tài liệu markdown cho dễ nhìn.
