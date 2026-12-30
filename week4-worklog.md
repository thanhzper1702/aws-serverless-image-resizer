# BÁO CÁO TIẾN ĐỘ TUẦN 4 (WEEKLY WORKLOG - WEEK 4)

- *Đề tài:* On-Demand (On-the-Fly) Image Resize Service with S3 Caching (Serverless)
- *Giảng viên hướng dẫn:* ThS. Huỳnh Xuân Phụng
- *Sinh viên thực hiện:* Nguyễn Chí Thành — MSSV: 24110326
- *Môi trường triển khai:* AWS Academy Learner Lab | *Account ID:* 5748-3658-5943 | *Region:* us-east-1
- *GitHub Repository:* https://github.com/thanhzper1702/aws-serverless-image-resizer
- *Video Demo:* https://drive.google.com/file/d/1aiH8zHujIfDyywbdMwcjaILQhSrN8wLz/view?usp=sharing
- *Tổng thời gian thực hiện:* 8.5 giờ

## 1. NỘI DUNG CÔNG VIỆC ĐÃ THỰC HIỆN (TUẦN 4)

## Thống kê thời gian thực hiện

| *Ngày* | *Nội dung công việc* | *Số giờ* | *Commit đối chiếu* |
| ----- | ----- | ----- | ----- |
| *26/12* | Viết và chạy `scripts/test_e2e.py` trên CloudShell để kiểm thử E2E (`400`, `404`) và đo độ trễ Cache HIT vs. MISS trên 3 kích thước | 2.5 giờ | [`5e9971d`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/5e9971d) [`84fa97a`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/84fa97a) |
| *27/12* | Thống kê chi phí thực tế trên AWS Billing & Cost Explorer (01/12–26/12/2026) và đối chiếu ngân sách $50 Learner Lab | 1.5 giờ | [`d521021`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/d521021) |
| *28/12* | Viết `scripts/teardown.sh`, Chuẩn bị kịch bản demo, quay video trình bày kiến trúc, demo trực tiếp Chrome DevTools (`302`, `X-Cache: MISS/HIT`), CloudWatch & Cost Explorer | 3.5 giờ | [`b9e70e5`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/b9e70e5) |
| *29/12* | Chạy `scripts/teardown.sh` dọn dẹp sạch toàn bộ tài nguyên trên AWS (`us-east-1`), chụp ảnh minh chứng và hoàn thiện `week4-worklog.md` | 1.0 giờ | [`182180d`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/182180d) |
| *Tổng cộng* | | *8.5 giờ* | |

1. *Kiểm thử tổng thể End-to-End và đo lường độ trễ (`scripts/test_e2e.py`)*
   - Chạy kiểm thử tự động trực tiếp trên AWS CloudShell (`us-east-1`) nhằm loại bỏ độ trễ mạng quốc tế Việt Nam – Mỹ.
   - Kiểm tra 3 kịch bản xử lý lỗi (`400 Bad Request` ngoài whitelist, `404 Not Found` ảnh không tồn tại): đạt **3/3 PASS**.
   - Đo độ trễ trên 3 kích thước hợp lệ (`300x300`, `600x400`, `1024x768`), lặp 5 lượt HIT mỗi kích thước:
     - **Cache MISS trung bình:** `1717.2 ms`
     - **Cache HIT trung bình:** `51.0 ms` (`p95 = 67.7 ms`)
     - **Chênh lệch tốc độ:** Cơ chế S3 Caching giúp phản hồi nhanh hơn khoảng **33.7 lần**.

2. *Thống kê chi phí thực tế trên AWS Billing & Cost Explorer*
   - Giai đoạn `01/12 – 26/12/2026`: Tổng chi phí phát sinh là **$0.57**, chiếm khoảng **1.14%** ngân sách **$50** của AWS Academy Learner Lab.
   - Toàn bộ chi phí `$0.57` đến từ **Amazon CloudWatch** (Dashboard và Alarm tạo từ ngày 20/12). Cả 8 dịch vụ còn lại (S3, Lambda, API Gateway, CloudShell, KMS, CloudFormation, SNS, Tax) đều ở mức **$0.00** do nằm gọn trong hạn mức miễn phí.

3. *Quay video demo và kiểm chứng trực tiếp trên Chrome DevTools*
   - Thực hiện quay video demo hoàn chỉnh (~7 phút 05 giây), trình bày từ sơ đồ kiến trúc đến gọi API live.
   - Bắt trực tiếp trên tab **Network** (DevTools, bật `Preserve log` & `Disable cache`):
     - **`Status Code: 302 Found`**, **`X-Cache: MISS`** (~2.5s ở lượt đầu bao gồm resize + lưu S3) và chuyển sang **`X-Cache: HIT`** ở lượt gọi thứ hai.
     - **`Location`** trỏ thẳng tới bucket `img-resize-cache-24110326`, **`Cache-Control: public, max-age=86400`**.
     - Xác nhận cấu hình bảo mật và vòng đời từ S3 response: `x-amz-server-side-encryption: AES256` và `x-amz-expiration` theo rule `expire-cached-images-30-days`.
   - Giới thiệu lại **CloudWatch Dashboard** (`image-resizer-dashboard`), **Alarm** (`image-resizer-errors-alarm` ở trạng thái `OK`) và giải thích nguyên nhân alarm chỉ báo khi có lỗi server (`Errors >= 1`), không báo nhầm với lỗi người dùng `400`/`404`.

4. *Tự động hóa dọn dẹp tài nguyên (`scripts/teardown.sh`)*
   - Chạy script Bash xóa tuần tự toàn bộ tài nguyên đã triển khai ở `us-east-1`: CloudWatch Alarm & Dashboard, API Gateway (`4d30q0mpvg`), hàm Lambda (`image-resizer-function`), và làm rỗng + xóa 2 bucket S3 (`img-resize-cache-24110326`, `img-resize-origin-24110326`).

## 2. DANH MỤC MINH CHỨNG TUẦN 4 (**docs/evidence-week4/**)

| *STT* | *Tên file ảnh* | *Nội dung minh chứng* | *Commit* |
| ----- | ----- | ----- | ----- |
| 01 | [`01-e2e-latency-stats.png`](docs/evidence-week4/01-e2e-latency-stats.png) | Kết quả chạy `scripts/test_e2e.py` (3/3 PASS, MISS 1717.2 ms vs. HIT 51.0 ms) | [`5e9971d`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/5e9971d) |
| 02 | [`02-aws-cost-explorer.png`](docs/evidence-week4/02-aws-cost-explorer.png) | Báo cáo chi phí thực tế AWS Cost Explorer ($0.57 / $50) | [`d521021`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/d521021) |
| 03 | [`03-teardown-cleanup-proof.png`](docs/evidence-week4/03-teardown-cleanup-proof.png) | Kết quả chạy `./scripts/teardown.sh` xóa sạch tài nguyên AWS | [`182180d`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/182180d) |
## 3. TỔNG KẾT ĐỒ ÁN

1. Hoàn thiện toàn bộ kiến trúc Serverless On-Demand Image Resizer (API Gateway + Lambda Python/Pillow + S3 Origin/Cache).
2. Tích hợp đầy đủ kiểm soát lỗi (`400` ngoài whitelist, `404` không tồn tại), S3 Lifecycle 30 ngày, mã hóa `AES256`, giám sát CloudWatch Dashboard/Alarm và tự động hóa `deploy.sh` / `teardown.sh`.
3. Nộp đầy đủ báo cáo tiến độ 4 tuần, minh chứng, video demo và gói bài theo quy định.

## 4. NHẬT KÝ SỬ DỤNG AI HỖ TRỢ (AI LOG)

## AI Hỗ Trợ 1: Gỡ lỗi không thấy request `302` và đọc thông số Chrome DevTools

- *Công cụ:* Gemini
- *PROMPT:* "tại sao sau khi cache miss xong tôi tắt trình duyệt nhập đúng url vẫn load lâu, với sao mở devtool tab network không thấy request 302 và cần giải thích thông số nào"
- *AI TẠO RA:* Giải thích nguyên nhân do trình duyệt giữ cache/bộ lọc `Fetch/XHR`, hướng dẫn mở cửa sổ ẩn danh bật sẵn `F12` (`All`, `Preserve log`, `Disable cache`), và liệt kê 4 header trọng tâm cần trình bày (`Status Code: 302`, `X-Cache`, `Location`, `Cache-Control`).
- *SV ĐÃ SỬA:* Thao tác lại trên Chrome DevTools, bắt được đầy đủ request `302 Found` (`X-Cache: MISS` ~2.5s) và ghi hình vào video demo.

## AI Hỗ Trợ 2: Viết script kiểm thử E2E (`scripts/test_e2e.py`) và đo độ trễ trên CloudShell 

- *Công cụ:* Gemini
- *PROMPT:* "viết script python kiểm thử tự động E2E các case lỗi 400, 404 và đo độ trễ Cache HIT vs MISS trên 3 kích thước ảnh 300x300, 600x400, 1024x768 chạy trực tiếp trên AWS CloudShell"
- *AI TẠO RA:* Cung cấp mã nguồn `scripts/test_e2e.py` gọi trực tiếp API Gateway trong Region `us-east-1` (loại bỏ độ trễ mạng quốc tế), tự động kiểm tra mã lỗi HTTP `400`/`404`, lặp 5 lượt HIT mỗi kích thước và xuất thống kê trung bình, `p95` cùng hệ số tăng tốc.
- *SV ĐÃ SỬA:* Chỉnh lại endpoint API Gateway, chạy thực tế trên CloudShell (đạt 3/3 PASS, MISS trung bình `1717.2 ms` vs. HIT trung bình `51.0 ms`, nhanh hơn `33.7 lần`), chụp ảnh minh chứng.

## AI Hỗ Trợ 3: Phân tích chi phí AWS Cost Explorer và đối chiếu ngân sách 

- *Công cụ:* Gemini
- *PROMPT:* "giải thích số liệu chi phí thực tế trên AWS Cost Explorer giai đoạn 01/12-26/12/2026 và cách trình bày phần tối ưu chi phí trong báo cáo"
- *AI TẠO RA:* Phân tích nguyên nhân phát sinh chi phí `$0.57` (chiếm `1.14%` ngân sách `$50`) đến từ Amazon CloudWatch (Dashboard và Alarm tạo từ 20/12) trong khi 8 dịch vụ còn lại đều `$0.00` nhờ Free Tier; đồng thời gợi ý cách trình bày gọn trong báo cáo và video demo.
- *SV ĐÃ SỬA:* Đối chiếu lại đúng số liệu trên AWS Billing & Cost Explorer, chụp ảnh minh chứng.

## AI Hỗ Trợ 4: Xây dựng `scripts/teardown.sh` và hoàn thiện kịch bản demo 

- *Công cụ:* Gemini
- *PROMPT:* "viết script bash teardown.sh dọn dẹp toàn bộ tài nguyên AWS an toàn có bước xác nhận YES và hoàn thiện kịch bản quay video demo, giải thích điều kiện kích hoạt CloudWatch Alarm"
- *AI TẠO RA:* Tạo file `scripts/teardown.sh` xóa tuần tự CloudWatch Alarm/Dashboard, API Gateway (`4d30q0mpvg`), Lambda (`image-resizer-function`) và làm rỗng + xóa 2 bucket S3; đồng thời viết kịch bản đọc demo theo từng tab và giải thích Alarm chỉ báo khi `Errors >= 1` (lỗi server/timeout/RAM), không báo với `400`/`404`.
- *SV ĐÃ SỬA:* Kiểm tra lại tên tài nguyên trong script, quay video demo hoàn chỉnh (~7 phút 05 giây), upload lên Google Drive .

