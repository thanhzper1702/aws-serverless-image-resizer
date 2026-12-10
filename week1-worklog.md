# BÁO CÁO TIẾN ĐỘ TUẦN 1 (WEEKLY WORKLOG - WEEK 1)

- **Đề tài:** On-Demand (On-the-Fly) Image Resize Service with S3 Caching (Serverless)
- **Giảng viên hướng dẫn:** ThS. Huỳnh Xuân Phụng
- **Sinh viên thực hiện:** Nguyễn Chí Thành — MSSV: `24110326`
- **Môi trường triển khai:** AWS Academy Learner Lab | **Account ID:** `5748-3658-5943` | **Region:** `us-east-1`
- **GitHub Repository:** https://github.com/thanhzper1702/aws-serverless-image-resizer
- **Tổng thời gian thực hiện:** 9.0 giờ

---

## 1. NỘI DUNG CÔNG VIỆC ĐÃ THỰC HIỆN (TUẦN 1)

1. **Khởi tạo Repository & Chuẩn hóa quy ước kỹ thuật:**
   - Khởi tạo GitHub Repository (`thanhzper1702/aws-serverless-image-resizer`) và tổ chức cấu trúc thư mục tài liệu (`docs/evidence-week1/`).
   - Nghiên cứu giới hạn môi trường AWS Academy Learner Lab (`LabRole`, Region `us-east-1`, không sử dụng CloudFront theo đúng đề bài).
   - Chốt thiết kế API endpoint `GET /img/{size}/{key}` và áp dụng cơ chế **Size Whitelisting** (`100x100`, `300x300`, `600x400`, `1024x768`) nhằm ngăn chặn rủi ro tạo vô hạn biến thể ảnh gây tràn dung lượng lưu trữ và phát sinh chi phí Lambda.
2. **Thiết kế sơ đồ kiến trúc hệ thống (Architecture Diagram):**
   - Thiết kế luồng xử lý **Cache-Aside** phân tách rõ 2 kịch bản: **Cache Hit** (kiểm tra `HeadObject` trên S3 Cache $\rightarrow$ trả về `HTTP 302 Redirect`) và **Cache Miss** (đọc ảnh gốc từ S3 Origin $\rightarrow$ resize bằng Pillow $\rightarrow$ lưu vào S3 Cache $\rightarrow$ trả về `HTTP 302 Redirect`).
   - Vẽ và xuất sơ đồ kiến trúc chuẩn màu AWS trên Draw.io (`architecture-diagram.png`).
3. **Khởi tạo & Cấu hình hạ tầng lưu trữ nền tảng trên Amazon S3:**
   - Tạo 2 S3 Buckets tại Region `us-east-1`: `img-resize-origin-24110326` (chặn truy cập công khai - Private) và `img-resize-cache-24110326` (cho phép đọc công khai qua Bucket Policy `s3:GetObject` để trình duyệt tải ảnh trực tiếp sau khi redirect).
   - Gắn đầy đủ thẻ quản trị tài nguyên (**Tags**): `Project = ImageResizeServerless` và `Owner = 24110326`.
   - Kiểm tra quyền thực thi của `LabRole` (`arn:aws:iam::574836585943:role/LabRole`) đảm bảo đủ quyền truy xuất S3 và ghi log CloudWatch.
   - Upload bộ dữ liệu ảnh kiểm thử đa dạng lên Origin Bucket gồm ảnh JPEG kích thước nhỏ/trung bình (`anh1.jpg` 232 KB, `anh3.jpg` 50.3 KB), ảnh PNG (`anhpng.png` 238 KB) và ảnh dung lượng lớn (`anhlon.jpg` 4.1 MB) để phục vụ đo lường hiệu năng ở các tuần sau.

### Bảng phân bổ thời gian thực hiện
| Ngày | Nội dung công việc | Thời gian |
| :--- | :--- | :---: |
| 04/12/2026 | Nghiên cứu yêu cầu đề tài, giới hạn AWS Learner Lab, chốt quy ước API và Size Whitelist. | 2.5 giờ |
| 05/12/2026 | Thiết kế luồng Cache Hit / Cache Miss và vẽ sơ đồ kiến trúc trên Draw.io. | 2.5 giờ |
| 06/12/2026 | Tạo 2 S3 Buckets, cấu hình Bucket Policy, gắn Tags, kiểm tra `LabRole` và upload bộ ảnh mẫu. | 4.0 giờ |

---

## 2. LIÊN KẾT GITHUB CHỨNG MINH VÀ DANH MỤC MINH CHỨNG TUẦN 1

### 2.1. Các liên kết chính trên GitHub
- **Repository chính:** https://github.com/thanhzper1702/aws-serverless-image-resizer
- **Sơ đồ kiến trúc (Draw.io):** https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/architecture-diagram.png
- **Thư mục ảnh minh chứng Tuần 1:** https://github.com/thanhzper1702/aws-serverless-image-resizer/tree/main/docs/evidence-week1

### 2.2. Danh mục các ảnh minh chứng trên GitHub


| STT | Tên file ảnh | Mô tả nội dung kiểm thử | Đường dẫn xem trực tiếp trên GitHub |
| :---: | :--- | :--- | :--- |
| 01 | `architecture-diagram.png` | Sơ đồ kiến trúc tổng thể Serverless Image Resizer (API Gateway, Lambda, S3 Origin/Cache, CloudWatch) | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/architecture-diagram.png |
| 02 | `Screenshot 2026-12-06 202732.png` | Danh sách 2 S3 Buckets (`img-resize-origin-24110326` và `img-resize-cache-24110326`) trên AWS Console (`us-east-1`) | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week1/Screenshot%202026-12-06%20202732.png |
| 03 | `Screenshot 2026-12-06 202708.png` | Bộ dữ liệu 4 file ảnh mẫu (`anh1.jpg`, `anh3.jpg`, `anhlon.jpg` 4.1 MB, `anhpng.png`) trong Origin Bucket | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week1/Screenshot%202026-12-06%20202708.png |
| 04 | `Screenshot 2026-12-06 202838.png` | Kiểm tra quyền thực thi mặc định của `LabRole` (`arn:aws:iam::574836585943:role/LabRole`) | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week1/Screenshot%202026-12-06%20202838.png |

---

## 3. NHIỆM VỤ TUẦN TỚI (KẾ HOẠCH TUẦN 2)

1. **Đóng gói Lambda Layer (Thư viện Pillow):**
   - Xây dựng gói thư viện `Pillow` tương thích kiến trúc Linux x86_64 (Python 3.12) để upload làm Lambda Layer trên AWS.
2. **Lập trình hàm AWS Lambda (`image-resizer-function`):**
   - Viết mã nguồn Python xử lý tham số đầu vào (`size`, `key`), kiểm tra **Size Whitelist** (trả về lỗi `HTTP 400 Bad Request` nếu kích thước không hợp lệ).
   - Triển khai luồng kiểm tra S3 Cache (`head_object`), đọc ảnh từ S3 Origin (`get_object`), resize giữ đúng tỷ lệ khung hình, lưu ảnh đã xử lý lên S3 Cache (`put_object` kèm `ContentType` chuẩn) và trả về `HTTP 302 Redirect`.
3. **Cấu hình Amazon API Gateway:**
   - Khởi tạo HTTP API / REST API với tuyến đường `GET /img/{size}/{key}` tích hợp Lambda Proxy Integration và kiểm thử các kịch bản: Cache Miss, Cache Hit, sai kích thước (400), không tìm thấy ảnh gốc (404).

---

## 4. NHẬT KÝ SỬ DỤNG AI HỖ TRỢ (AI LOG)

### AI Hỗ Trợ 1: Cấu hình S3 Bucket Policy cho Cache Bucket trên AWS Learner Lab
- **Công cụ:** Gemini
- **PROMPT:** `"hãy viết code json S3 Bucket Policy cho phép public read đối tượng trong bucket img-resize-cache-24110326 nhưng giữ private cho origin bucket"`
- **AI TẠO RA:** Cung cấp mẫu cấu trúc JSON sử dụng Principal `"*"` với hành động `"s3:GetObject"` trên ARN `arn:aws:s3:::img-resize-cache-24110326/*` và hướng dẫn tắt mục *Block all public access* trước khi lưu policy.
- **SV ĐÃ SỬA:** Sinh viên đối chiếu tên bucket thực tế, tắt *Block all public access* riêng cho `img-resize-cache-24110326`, áp dụng policy và giữ nguyên trạng thái chặn truy cập công khai toàn phần cho `img-resize-origin-24110326`.

### AI Hỗ Trợ 2: Chuẩn hóa sơ đồ kiến trúc luồng Cache-Aside
- **Công cụ:** Gemini
- **PROMPT:** `"hãy nhận định và phân tích luồng hoạt động của hệ thống của tôi thiết kế đã đầy đủ chưa, có cần bổ sung thêm không"`
- **AI TẠO RA:** Nhận định cấu trúc đã đầy đủ, nhưng cần thiết kế lại cho dễ nhìn hơn bằng cách sử dụng các component dành riêng cho aws trên draw.io.
- **SV ĐÃ SỬA:** Tùy chỉnh lại sơ đồ một lần nữa cho dễ nhìn
