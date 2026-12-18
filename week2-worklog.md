# BÁO CÁO TIẾN ĐỘ TUẦN 2 (WEEKLY WORKLOG - WEEK 2)

- **Đề tài:** On-Demand (On-the-Fly) Image Resize Service with S3 Caching (Serverless)
- **Giảng viên hướng dẫn:** ThS. Huỳnh Xuân Phụng
- **Sinh viên thực hiện:** Nguyễn Chí Thành — MSSV: `24110326`
- **Môi trường triển khai:** AWS Academy Learner Lab | **Account ID:** `5748-3658-5943` | **Region:** `us-east-1`
- **GitHub Repository:** https://github.com/thanhzper1702/aws-serverless-image-resizer
- **API Endpoint triển khai:** `https://4d30q0mpvg.execute-api.us-east-1.amazonaws.com/default/img/{size}/{key}`
- **Tổng thời gian thực hiện:** 9.5 giờ 

---

## 1. NỘI DUNG CÔNG VIỆC ĐÃ THỰC HIỆN (TUẦN 2)

1. **Đóng gói thư viện xử lý ảnh Pillow thành AWS Lambda Layer:**
   - Sử dụng AWS CloudShell biên dịch và đóng gói thư viện `Pillow` tương thích kiến trúc Linux `x86_64` cho môi trường `Python 3.12`.
   - Xuất bản thành công Layer `pillow-py312-layer:1` (`arn:aws:lambda:us-east-1:574836585943:layer:pillow-py312-layer:1`).
2. **Xây dựng và triển khai hàm AWS Lambda (`image-resizer-function`):**
   - Khởi tạo hàm Lambda runtime `Python 3.12`, kiến trúc `x86_64`, gán quyền thực thi `LabRole`, gắn `pillow-py312-layer:1`, cấu hình bộ nhớ `512 MB`, thời gian chờ `15 giây` và thiết lập biến môi trường (`ORIGIN_BUCKET`, `CACHE_BUCKET`).
   - Lập trình đầy đủ logic xử lý cho **4 kịch bản nghiệp vụ**:
     - **Kích thước ngoài Whitelist (`400 Bad Request`):** Chặn các kích thước không nằm trong danh sách cho phép (`100x100`, `300x300`, `600x400`, `1024x768`).
     - **Ảnh gốc không tồn tại (`404 Not Found`):** Bắt ngoại lệ `NoSuchKey` khi truy xuất `img-resize-origin-24110326` và trả về thông báo lỗi chuẩn JSON.
     - **Cache Miss (`302 Redirect`, `X-Cache: MISS`):** Đọc ảnh gốc từ Origin Bucket, thu nhỏ giữ nguyên tỷ lệ khung hình bằng thuật toán `LANCZOS`, lưu ảnh kết quả vào `img-resize-cache-24110326/{size}/{key}` với `ContentType` tương ứng và chuyển hướng trình duyệt.
     - **Cache Hit (`302 Redirect`, `X-Cache: HIT`):** Kiểm tra sự tồn tại bằng `s3.head_object` trên Cache Bucket và chuyển hướng trực tiếp mà không cần tải lại ảnh gốc hay chạy lại Pillow.
3. **Cấu hình Amazon API Gateway (HTTP API) & Kiểm thử End-to-End:**
   - Tạo API `image-resizer-function-API` (`4d30q0mpvg`), định nghĩa tuyến đường `GET /img/{size}/{key}` tích hợp Lambda Proxy Integration (Payload format 2.0).
   - Kiểm thử thực tế qua `curl` cho cả 4 kịch bản (`400`, `404`, `302 X-Cache: MISS`, `302 X-Cache: HIT`) và xác nhận thư mục/ảnh đã resize (`300x300/anhlon.jpg`) được tạo tự động trong S3 Cache Bucket.

### Bảng phân bổ thời gian thực hiện
| Ngày | Nội dung công việc | Thời gian |
| :--- | :--- | :---: |
| 13/12/2026 | Đóng gói thư viện Pillow trên CloudShell và xuất bản Lambda Layer `pillow-py312-layer:1`. | 2.5 giờ |
| 13/12/2026 | Khởi tạo hàm Lambda `image-resizer-function`, cấu hình biến môi trường, lập trình xử lý 4 kịch bản (`400`, `404`, `Cache Miss`, `Cache Hit`) và đẩy mã nguồn lên GitHub. | 4.0 giờ |
| 15/12/2026 | Cấu hình API Gateway route `GET /img/{size}/{key}`, chạy kiểm thử 4 kịch bản, lưu minh chứng lên GitHub và hoàn thiện báo cáo Tuần 2. | 3.0 giờ |

---

## 2. LIÊN KẾT GITHUB CHỨNG MINH VÀ DANH MỤC MINH CHỨNG TUẦN 2

### 2.1. Các liên kết chính trên GitHub
- **Mã nguồn hàm Lambda:** https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/src/lambda_function.py
- **Thư mục ảnh minh chứng Tuần 2:** https://github.com/thanhzper1702/aws-serverless-image-resizer/tree/main/docs/evidence-week2

### 2.2. Danh mục 9 ảnh minh chứng trên GitHub

| STT | Tên file ảnh | Mô tả nội dung kiểm thử | Đường dẫn xem trực tiếp trên GitHub |
| :---: | :--- | :--- | :--- |
| 01 | `pillow-py312-layer.png` | Xuất bản và kiểm tra Lambda Layer `pillow-py312-layer:1` tương thích Python 3.12 (`x86_64`) | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week2/pillow-py312-layer.png |
| 02 | `lambda-image-resizer-function.png` | Cấu hình hàm `image-resizer-function` gắn `pillow-py312-layer:1` và Trigger API Gateway tại `us-east-1` | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week2/lambda-image-resizer-function.png |
| 03 | `environment-variables.png` | Cấu hình biến môi trường `ORIGIN_BUCKET` và `CACHE_BUCKET` trong AWS Lambda | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week2/environment-variables.png |
| 04 | `api-gateway.png` | Cấu hình tuyến đường `GET /img/{size}/{key}` gắn với Lambda integration trên API Gateway | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week2/api-gateway.png |
| 05 | `400-Bad-Request.png` | Kết quả kiểm thử kịch bản 1: kích thước ngoài whitelist (`999x999`) trả về `HTTP 400 Bad Request` | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week2/400-Bad-Request.png |
| 06 | `404-Not-Found.png` | Kết quả kiểm thử kịch bản 2: ảnh gốc không tồn tại trả về `HTTP 404 Not Found` | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week2/404-Not-Found.png |
| 07 | `302 X-Cache-MISS.png` | Kết quả kiểm thử kịch bản 3: gọi lần đầu (`HTTP 302`, `x-cache: MISS`, resize và lưu vào S3 Cache) | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week2/302%20X-Cache-MISS.png |
| 08 | `302 X-Cache-HIT.png` | Kết quả kiểm thử kịch bản 4: gọi lại lần 2 (`HTTP 302`, `x-cache: HIT`, chuyển hướng thẳng tới S3 Cache) | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week2/302%20X-Cache-HIT.png |
| 09 | `auto-create-folder-and-picture-after-MISS.png` | Thư mục và file ảnh đã resize được tự động tạo trong `img-resize-cache-24110326` sau lần gọi Cache Miss | https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week2/auto-create-folder-and-picture-after-MISS.png |

---

## 3. NHIỆM VỤ TUẦN TỚI (KẾ HOẠCH TUẦN 3)

1. **Thiết lập giám sát & cảnh báo trên Amazon CloudWatch:**
   - Xây dựng CloudWatch Dashboard theo dõi các chỉ số cốt lõi: `Invocations`, `Duration` (so sánh thời gian xử lý Cache Miss vs. Cache Hit), `Errors` và `Throttles`.
   - Cấu hình CloudWatch Alarm cảnh báo khi tỷ lệ lỗi Lambda vượt ngưỡng cho phép.
2. **Tối ưu cấu hình hiệu năng & S3 Lifecycle:**
   - Thực nghiệm điều chỉnh thông số RAM của Lambda (`256 MB`, `512 MB`, `1024 MB`) với ảnh gốc dung lượng lớn (`4.1 MB`) để tìm cấu hình tối ưu giữa tốc độ và chi phí.
   - Thiết lập quy tắc **S3 Lifecycle** trên `img-resize-cache-24110326` tự động xóa các ảnh cache ít truy cập sau 30 ngày nhằm tiết kiệm dung lượng lưu trữ.
3. **Chuẩn hóa kịch bản triển khai tự động (Deployment Script / IaC):**
   - Viết script triển khai tự động hóa việc đóng gói, cập nhật mã nguồn Lambda và kiểm thử hồi quy.

---

## 4. NHẬT KÝ SỬ DỤNG AI HỖ TRỢ (AI LOG)

### AI Hỗ Trợ 1: Đóng gói thư viện Pillow tương thích kiến trúc AWS Lambda Python 3.12
- **Công cụ:** Gemini
- **PROMPT:** `"cách đóng gói thư viện Pillow thành AWS Lambda Layer chuẩn"`
- **AI TẠO RA:** Cung cấp chuỗi lệnh `pip install` kèm cờ `--platform manylinux2014_x86_64 --only-binary=:all: --python-version 3.12` đóng gói vào thư mục `python/` và lệnh `aws lambda publish-layer-version`.
- **SV ĐÃ SỬA:** thực thi trực tiếp trên AWS CloudShell , kiểm tra ARN Layer trả về và gắn thủ công vào hàm `image-resizer-function` trên AWS Console.

### AI Hỗ Trợ 2: Xây dựng logic xử lý 4 kịch bản và chuẩn hóa HTTP 302 Redirect trong Lambda
- **Công cụ:** Gemini
- **PROMPT:** `"hãy tạo code Python cho AWS Lambda tiếp nhận yêu cầu xử lý ảnh từ api, xử lý đầy đủ 4 kịch bản đã đề cập"`
- **AI TẠO RA:** Đề xuất cấu trúc hàm `lambda_handler` sử dụng `boto3` (`head_object`, `get_object`, `put_object`), hàm `Image.thumbnail` với bộ lọc `LANCZOS` và trả về header `Location` cùng custom header `X-Cache`.
- **SV ĐÃ SỬA:** bổ sung thêm xử lý giải mã URL (`urllib.parse.unquote_plus`), tự động nhận diện định dạng ảnh đầu vào (`JPEG`/`PNG`) để gán đúng `ContentType` khi lưu lên S3 Cache, và triển khai kiểm thử thực tế toàn bộ 4 kịch bản.
### AI Hỗ Trợ 3: Cấu hình Architecture và Execution Role trên giao diện AWS Lambda mới
- **Công cụ:** Gemini
- **PROMPT:** `" giao diện tạo hàm AWS Lambda mới không thấy mục Architecture và Change default execution role nằm ở đâu để chọn x86_64 và LabRole?"`
- **AI TẠO RA:** Giải thích giao diện mới đã gộp 2 tùy chọn này vào mục *Additional settings -> General*, trong đó tắt công tắc `ARM64 architecture` tương đương giữ nguyên `x86_64`, và bật `Custom execution role` để chọn `Use an existing role -> LabRole`.
- **SV ĐÃ SỬA:** đối chiếu trực tiếp trên AWS Console tại `us-east-1`, giữ tắt `ARM64 architecture`, chọn đúng `LabRole` và khởi tạo thành công hàm `image-resizer-function`.

### AI Hỗ Trợ 4: Xác định đúng API Gateway Stage URL và viết lệnh kiểm thử 4 kịch bản bằng curl
- **Công cụ:** Gemini
- **PROMPT:** `"viết lệnh để kiểm thử đủ 4 kịch bản 400, 404, Cache Miss và Cache Hit."`
- **AI TẠO RA:** Cung cấp 4 lệnh `curl -i` trỏ vào đầy đủ đường dẫn có tiền tố `/default` (`https://4d30q0mpvg.execute-api.us-east-1.amazonaws.com/default/img/{size}/{key}`) để hiển thị cả HTTP Status Code và header `x-cache`.
- **SV ĐÃ SỬA:**kiểm tra và thực thi trực tiếp cả 4 lệnh trên AWS CloudShell
